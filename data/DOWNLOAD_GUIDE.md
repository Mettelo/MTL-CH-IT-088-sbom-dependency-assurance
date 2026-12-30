# Download and access guide

Start here before implementation. Source links are publisher-listed or constructed from official documented API queries. Not every binary/API endpoint has been end-to-end downloaded by Mettelo; open and check actual inputs before commencing.

## Recommended acquisition and readiness

[Latest data-readiness review](READINESS_STATUS.md) — verified checks and outstanding external transfer status.

**Recommended offline route:** [bundled official BOM](samples/publisher/bom_v1.json) and [offline version-specific schemas and licences](samples/publisher/README.md). Run --prepare. Example has three components and no dependency array; create a separate synthetic baseline edge for B06/B07 without modifying original.

All default data available locally in this repository after clone/ZIP or local preparation. No external data download needed. Run `python scripts/check_inputs.py --prepare` from repository root. The optional helper checks format, field names, minimum record counts and hashes without overwriting. --download attempts only the listed official endpoints and does not certify availability. --prepare copies/builds local publisher inputs. See [participant checklist](../project/PARTICIPANT_CHECKLIST.md). When actual source cannot open, stop and use documented publisher alternatives.

## Required inputs
Official CC0 CycloneDX example JSON plus supplied mutation scenarios.

### Included starter files (no third-party data download needed for these)
- [bom_mutations.csv](samples/bom_mutations.csv)
- [fixture_rules.md](samples/fixture_rules.md)

Click a file → Download raw file or clone/download ZIP of repository. Keep originals read-only; expected results are evaluation oracles, never model inputs. The fictional fixtures are not actual company data.

### CycloneDX VEX example BOM

[Direct download or API](https://raw.githubusercontent.com/CycloneDX/bom-examples/master/VEX/bom.json) · [Alternative official route](https://github.com/CycloneDX/bom-examples/blob/master/VEX/bom.json)

GitHub → Raw or Download raw file. Confirm bomFormat CycloneDX, specVersion 1.3. Use same version schema; if source changes, pin a verified revision and document.

Save to `data/raw/bom_v1.json`. Browser text response: save actual file, not a web page. In repository root run:

```sh
curl -L --fail --retry 3 "https://raw.githubusercontent.com/CycloneDX/bom-examples/master/VEX/bom.json" -o "data/raw/bom_v1.json"
```

On Windows use `curl.exe`. Rights: CC0 1.0 in example repo; cite source.


## Where to go and what to do
1. Create `data/raw/` and `data/processed/` locally if missing. Download each required file using the exact route above; do not download an entire national dataset or repository unnecessarily. If an official ZIP is offered, extract it locally before opening files.
2. Check content: CSV → spreadsheet or Python csv reader; JSON → JSON parser, JSONL → one JSON object per line; SQLite → DB Browser or Python sqlite3, confirm schema. If file contains HTML or login/error screen, retry the alternative publisher route. For GitHub text files select Download raw file.
3. If the direct URL fails use the indicated publisher route with the same release, date, fields and scope; never silently substitute unrelated or differently dated data. Verify byte size, actual extension and first five records (or fixture entries).
4. Record source URL, acquisition date, exact source edition, filename, bytes, SHA-256, rights, observed counts and baseline anomalies in [source manifest](metadata/SOURCE_MANIFEST.md). Windows: `Get-FileHash path -Algorithm SHA256`; macOS/Linux: `shasum -a 256 path`.
5. **First successful checkpoint:** Open bom_v1.json, read bomFormat and specVersion, count components and inspect one licence entry. Do not assume every component declares a licence.

**Fields to inspect:** bomFormat, specVersion, components[].bom-ref/name/version/purl/licenses, dependencies[].ref/dependsOn; some fields may be missing. Preserve unknown licence and identity ambiguity.

If all official routes fail, stop and report exact source/filename, URL, error, date and attempts to Mettelo. Do not invent data or claim success. See [troubleshooting](../resources/TROUBLESHOOTING.md).

## Reuse and attribution
- CycloneDX VEX example BOM: CC0 1.0 in example repo; cite source.
Do not publish full external raw datasets or model weights without verified licence and approval. Keep synthetic data clearly identified. Model/tool licensing is separate from data rights. See [source register](SOURCE_REGISTER.md).
