# Getting started

## Setup
Python, JSON, dictionaries/sets, basic dependency concepts.

**Recommended tools:** Python 3.11+, jsonschema, pytest; optional CycloneDX CLI. No paid software.

Install [Python](https://www.python.org/downloads/) (3.11 recommended). From repository root run `python -m venv .venv`; activate with `.venv\\Scripts\\Activate.ps1` (Windows PowerShell) or `source .venv/bin/activate` (macOS/Linux). Install chosen dependencies in this environment and record actual versions in requirements.txt.
No paid AI or cloud account is required.

Create your own delivery repository or local copy. Record master commit, tool versions and scope. Do not commit weights, raw restricted data or secrets.

## First session (60–90 minutes excluding downloads/setup)
1. Read [brief](PROJECT_BRIEF.md) and [deliverables](DELIVERABLES.md).
2. Follow [download guide](../data/DOWNLOAD_GUIDE.md) in order. Make data/raw and data/processed if missing. Complete source manifest.
3. Inspect actual fields: bomFormat, specVersion, components[].bom-ref/name/version/purl/licenses, dependencies[].ref/dependsOn; some fields may be missing. Preserve unknown licence and identity ambiguity.
4. **Checkpoint:** Open bom_v1.json, read bomFormat and specVersion, count components and inspect one licence entry. Do not assume every component declares a licence.
5. Save a short evidence note with observed source counts and resolved issues; don't start implementation until required files open.

## Recommended sequence
1. Inspect BOM schema version and component/dependency presence. Record count and IDs; use purl where present, otherwise documented identity (not name alone where ambiguous).
2. Obtain matching v1.3 JSON schema from CycloneDX specification repository and implement schema/structural validation. Record warnings for missing keys and inconsistent dependency references.
3. Create v2 from v1 via controlled mutation plan, preserving original. Implement comparison of added/removed components, version changes, declared licences and dependency edges; keep unknown distinct from absent.
4. Run 10 fixtures plus clean control, including duplicate/unknown IDs and malformed JSON. Record correct decisions and exact before/after component counts.
5. Produce human-readable release diff and decision recommendation; note SBOM is declared metadata, not proof of installed software or security.

Use [practical walkthrough](PRACTICAL_WALKTHROUGH.md) and keep expected case outcomes separate from model input.
