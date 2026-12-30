"""Validate input layout, not participant conclusions. Python 3.11+, stdlib only."""
import argparse,csv,hashlib,io,json,pathlib,shutil,sqlite3,sys,urllib.request
R=pathlib.Path(__file__).resolve().parents[1]
M=json.loads((R/"data/INPUT_MANIFEST.json").read_text())
def validate(p,kind,minrows,fields):
    if not p.is_file() or not p.stat().st_size: raise ValueError("missing/empty")
    if kind=="sqlite":
        with sqlite3.connect(p.resolve().as_uri()+"?mode=ro",uri=True) as c:
            keys={x[0] for x in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            n=c.execute("SELECT COUNT(*) FROM Invoice").fetchone()[0]
    elif kind in ("csv","wbcsv"):
        with p.open(encoding="utf-8-sig",newline="") as f:
            if kind=="wbcsv":
                for line in f:
                    if "Country Code" in line and "2019" in line:
                        f2=io.StringIO(line+f.read()); break
                else: raise ValueError("indicator CSV header missing")
                r=csv.DictReader(f2)
                fields=["Country Code","2019","2020","2021","2022","2023"]
                rows=[x for x in r if x.get("Country Code") in {"GBR","NGA","KEN","GHA"}]
                if {x["Country Code"] for x in rows}!={"GBR","NGA","KEN","GHA"} or len(rows)!=4: raise ValueError("four unique country rows required")
                n=len(rows)*5
            else:
                r=csv.DictReader(f); rows=list(r); n=len(rows)
                if any(None in x for x in rows): raise ValueError("malformed CSV row")
            keys=set(r.fieldnames or [])
    elif kind in ("json","jsonl","wb"):
        with p.open(encoding="utf-8-sig") as f:
            v=[json.loads(x) for x in f if x.strip()] if kind=="jsonl" else json.load(f)
        if kind=="wb":
            if not isinstance(v,list) or len(v)<2 or not isinstance(v[1],list): raise ValueError("not World Bank response")
            v=v[1]
            actual={(x.get("countryiso3code"),str(x.get("date"))) for x in v}
            target={(c,str(y)) for c in ("GBR","NGA","KEN","GHA") for y in range(2019,2024)}
            if actual!=target or len(v)!=20: raise ValueError("20 unique country-year cells required")
        if isinstance(v,list):
            if not v or not all(isinstance(x,dict) for x in v): raise ValueError("nonempty record list required")
            keys=set.intersection(*(set(x) for x in v)); n=len(v)
        elif isinstance(v,dict): keys=set(v); n=1
        else: raise ValueError("unexpected JSON structure")
    else:
        p.read_text(encoding="utf-8-sig"); keys=set(); n=1
    if set(fields)-keys: raise ValueError("missing fields: "+", ".join(sorted(set(fields)-keys)))
    if n<minrows: raise ValueError(f"expected at least {minrows} records, found {n}")
    return n
def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--prepare",action="store_true",help="copy/build missing bundled publisher files; never overwrite")
    cli.add_argument("--download",action="store_true",help="explicitly download missing fixed official source URLs; never overwrite")
    args=cli.parse_args()
    if args.prepare and M.get("sql"):
        target=R/"data/raw/Chinook_Sqlite.sqlite"
        if not target.exists():
            src=R/M["sql"]; b=src.read_bytes()
            sha=hashlib.sha1(("blob %d\0"%len(b)).encode()+b).hexdigest()
            if sha!=M["sql_sha"]: raise SystemExit("Publisher SQL checksum mismatch; stop.")
            target.parent.mkdir(parents=True,exist_ok=True)
            tmp=target.with_suffix(".tmp")
            if tmp.exists(): raise SystemExit("Temporary database exists; inspect before retry.")
            try:
                with sqlite3.connect(tmp) as c: c.executescript(src.read_text(encoding="utf-8-sig"))
                validate(tmp,"sqlite",1,["Invoice","InvoiceLine"])
                tmp.replace(target)
            finally:
                if tmp.exists(): tmp.unlink()
    bad=0
    for e in M["inputs"]:
        name,kind,minrows,fields,url,bundle,alt=(e+[None]*7)[:7]
        p=R/name
        try:
            if not p.exists() and alt and (R/alt).exists(): p=R/alt; kind="wbcsv"
            if not p.exists() and bundle and args.prepare:
                p.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(R/bundle,p)
            if not p.exists() and url and args.download:
                p.parent.mkdir(parents=True,exist_ok=True); t=p.with_suffix(p.suffix+".part")
                if t.exists(): raise ValueError("prior partial file exists; inspect before retry")
                try:
                    req=urllib.request.Request(url,headers={"User-Agent":"Mettelo-readiness/1.0"})
                    with urllib.request.urlopen(req,timeout=60) as f: data=f.read(20_000_001)
                    if len(data)>20_000_000: raise ValueError("download exceeds 20 MB; use scoped publisher route")
                    t.write_bytes(data); validate(t,kind,minrows,fields); t.replace(p)
                finally:
                    if t.exists(): t.unlink()
            n=validate(p,kind,minrows,fields)
            print("OK",p.relative_to(R),"records:",n,"bytes:",p.stat().st_size,"sha256:",hashlib.sha256(p.read_bytes()).hexdigest())
        except Exception as exc: bad+=1; print("BLOCKED",name,":",exc)
    print("Input checks:",len(M["inputs"])-bad,"of",len(M["inputs"]),"passed; format/fields/count only.")
    if bad: print("Use data/DOWNLOAD_GUIDE.md for the exact alternative. Do not fabricate or silently substitute data.")
    return int(bool(bad))
if __name__=="__main__": sys.exit(main())
