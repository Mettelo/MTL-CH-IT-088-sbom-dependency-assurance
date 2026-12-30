# Practical implementation walkthrough

This is step-by-step guidance, not completed solution code. CycloneDX example BOM v1.3, a second derived version with known changes and 10 validation fixtures. Compare component IDs/purl/name-version and declared dependency edges; no live package scanning or exploitation.

## Phase 0 — make inputs ready
Open bom_v1.json, read bomFormat and specVersion, count components and inspect one licence entry. Do not assume every component declares a licence. Complete [source manifest](../data/metadata/SOURCE_MANIFEST.md); record file hashes, field mapping and baseline counts before selecting evaluation examples.

### First practical check: inspect BOM version
After downloading, run:

```sh
python -c "import json; b=json.load(open('data/raw/bom_v1.json')); print(b.get('bomFormat'),b.get('specVersion')); print(len(b.get('components',[])),len(b.get('dependencies',[])))"
```

Check the official schema repository under schema/ for bom-1.3.schema.json and any referenced schema files; record exact version/revision and resolve local references rather than mixing versions. Create a known control copy, then the first fixture B01 with a valid fictional added component. Compare set counts and verify component identity does not collapse different packages with similar names. Run malformed JSON protection before generating reports.

## Phase 1 — Prepare

Inspect BOM schema version and component/dependency presence. Record count and IDs; use purl where present, otherwise documented identity (not name alone where ambiguous).

**Checkpoint:** Open bom_v1.json, read bomFormat and specVersion, count components and inspect one licence entry. Do not assume every component declares a licence.

## Phase 2 — Design

Obtain matching v1.3 JSON schema from CycloneDX specification repository and implement schema/structural validation. Record warnings for missing keys and inconsistent dependency references.

**Checkpoint:** Save decisions and working artefact; verify one example independently.

## Phase 3 — Build and execute

Create v2 from v1 via controlled mutation plan, preserving original. Implement comparison of added/removed components, version changes, declared licences and dependency edges; keep unknown distinct from absent.

**Checkpoint:** Record commands, settings and raw evidence before scoring.

## Phase 4 — Validate and compare

Run 10 fixtures plus clean control, including duplicate/unknown IDs and malformed JSON. Record correct decisions and exact before/after component counts.

**Checkpoint:** Reconcile actual vs expected including failures; retain denominators.

## Phase 5 — Review and hand over

Produce human-readable release diff and decision recommendation; note SBOM is declared metadata, not proof of installed software or security.

**Checkpoint:** Link to evidence and write honest stakeholder decision with limitations.


## Metrics
change detection = correctly detected seeded changes / seeded changes; invalid BOM reject rate; component count reconciliation; unknown licence count.

| ID | Acceptance evidence |
| --- | --- |
| AC1 | All 10 fixtures plus clean control executed; seeded valid changes correctly identified and malformed inputs rejected. |
| AC2 | No component identity merged solely by name when ambiguous; unknown licence reported, not assumed compliant. |
| AC3 | Before + additions − removals reconciles to after for unique identity inventory; changed versions classified correctly. |
| AC4 | No exploit, live credentials, unsupported claim of software security or real-world exposure. |


Save clean rerun instructions. If criterion unmet, report gap rather than claim readiness.
