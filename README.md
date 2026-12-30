# Software Bill of Materials and Dependency Change Assurance

**MTL-CH-IT-088 · Mettelo Industry Challenge · IT / software assurance / DevOps · Intermediate · 5–7 days (8–14 hours) · Independent or optional peer review**

## Business problem
Release teams cannot reliably identify component, dependency and licence changes between software versions. They need a repeatable inventory comparison, not a vulnerability exploit or patch ranking.

**Scenario:** A simulated software delivery team. **Decision owner:** Software release manager. Fictional professional assignment, not a live commission.

## Decision
Can the team use an automated SBOM diff as release-review evidence?

## Scope
CycloneDX example BOM v1.3, a second derived version with known changes and 10 validation fixtures. Compare component IDs/purl/name-version and declared dependency edges; no live package scanning or exploitation.

## Start here
- **[Participant checklist — follow in order](project/PARTICIPANT_CHECKLIST.md)**: input validation, work sequence, evidence contract and success gate. Default licensed dataset now bundled; no separate external data download required.
- [Data download and access guide](data/DOWNLOAD_GUIDE.md) — exact files, direct and alternative routes, local paths, rights and data readiness checks.
- [Getting started](project/GETTING_STARTED.md) — prerequisites, setup and first checkpoint.

**Data:** Official CC0 CycloneDX example JSON plus supplied mutation scenarios.

- [CycloneDX VEX example BOM](https://raw.githubusercontent.com/CycloneDX/bom-examples/master/VEX/bom.json) — [alternative](https://github.com/CycloneDX/bom-examples/blob/master/VEX/bom.json); save as `data/raw/bom_v1.json`.
- [bom_mutations.csv](data/samples/bom_mutations.csv)
- [fixture_rules.md](data/samples/fixture_rules.md)

**Prerequisites:** Python, JSON, dictionaries/sets, basic dependency concepts.

**Tools:** Python 3.11+, jsonschema, pytest; optional CycloneDX CLI. No paid software.

**First checkpoint:** Open bom_v1.json, read bomFormat and specVersion, count components and inspect one licence entry. Do not assume every component declares a licence.

## What to do
1. Inspect BOM schema version and component/dependency presence. Record count and IDs; use purl where present, otherwise documented identity (not name alone where ambiguous).
2. Obtain matching v1.3 JSON schema from CycloneDX specification repository and implement schema/structural validation. Record warnings for missing keys and inconsistent dependency references.
3. Create v2 from v1 via controlled mutation plan, preserving original. Implement comparison of added/removed components, version changes, declared licences and dependency edges; keep unknown distinct from absent.
4. Run 10 fixtures plus clean control, including duplicate/unknown IDs and malformed JSON. Record correct decisions and exact before/after component counts.
5. Produce human-readable release diff and decision recommendation; note SBOM is declared metadata, not proof of installed software or security.

Follow [practical walkthrough](project/PRACTICAL_WALKTHROUGH.md) and [requirements](project/REQUIREMENTS.md).

## Deliverables
| ID | Submission path | Required contents |
| --- | --- | --- |
| D1 | data/processed/bom_v2.json; config/identity_policy.md | Frozen v1/v2, changes, identifier matching and source hash. |
| D2 | src/; tests/; requirements.txt | Version-aware validation and dependency comparison. |
| D3 | outputs/component_diff.csv; outputs/dependency_diff.csv; outputs/test_results.csv | Added/removed/version/licence/edge changes plus warnings and fixture outcomes. |
| D4 | reports/release_review.md | Release-review decision, unknown licence list and limitations. |

See [detailed handover requirements](project/DELIVERABLES.md) and [exact output fields and blank schemas](templates/OUTPUT_CONTRACT.md). An editable application, code or workbook and actual test evidence are required; screenshots alone do not qualify.

## Success criteria
| ID | Acceptance evidence |
| --- | --- |
| AC1 | All 10 fixtures plus clean control executed; seeded valid changes correctly identified and malformed inputs rejected. |
| AC2 | No component identity merged solely by name when ambiguous; unknown licence reported, not assumed compliant. |
| AC3 | Before + additions − removals reconciles to after for unique identity inventory; changed versions classified correctly. |
| AC4 | No exploit, live credentials, unsupported claim of software security or real-world exposure. |


**Metrics:** change detection = correctly detected seeded changes / seeded changes; invalid BOM reject rate; component count reconciliation; unknown licence count.

Targets are assessment/pilot criteria, not achieved outcomes. A transparent below-target evaluation can satisfy the challenge if evidence is complete and release is not recommended. See [acceptance criteria](project/ACCEPTANCE_CRITERIA.md) and [rubric](project/ASSESSMENT_RUBRIC.md).

## Suggested schedule
Session 1: download and inspect; sessions 2–3: implement minimum workflow; sessions 4–5: test/reconcile; final session: recommendation, demo and self-assessment.

## Resources
- [Examples licence](https://github.com/CycloneDX/bom-examples/blob/master/LICENSE)
- [CycloneDX specification](https://cyclonedx.org/specification/overview/)
- [CycloneDX schema repository](https://github.com/CycloneDX/specification)

## Submission
Use your own delivery repository; preserve this master. Follow [submission template](templates/FINAL_SUBMISSION.md) and [troubleshooting](resources/TROUBLESHOOTING.md). No paid service is required. This is a brief and starter pack, not a completed solution.
