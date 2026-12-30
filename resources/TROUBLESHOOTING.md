# Self-service troubleshooting

| Problem | What to do |
|---|---|
| Download fails | Use the exact alternative route in [download guide](../data/DOWNLOAD_GUIDE.md); check error HTML, extension and disk space. Try curl command and save error if both fail. |
| Starter data missing | Clone repository or Code → Download ZIP; open data/samples and Download raw file. |
| CSV/JSON will not open | Check actual file format, headers, encoding; JSONL one object per line, SQLite needs database reader. Never treat error HTML as data. |
| Package error | Activate Python environment; python -V, python -m pip install chosen dependency; record versions. |
| Model slow/unavailable | Check local Ollama and model list; try small compatible model and document change; do not fabricate inference or send private data externally. |
| Incorrect result | Retain failed case; check identifiers, units, schema, denominator and expected output; rerun one case. |
| Below target | Report actual results and recommend defer/revise if release bar fails. |
| Submission unclear | Follow [deliverables](../project/DELIVERABLES.md) and map evidence paths. |

Support request: include challenge ID, stage, exact URL/path, error text, software version, troubleshooting tried and a minimal non-sensitive example. Never post credentials or confidential data.
