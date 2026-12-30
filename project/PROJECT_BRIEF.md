# Project brief

## Business problem
Release teams cannot reliably identify component, dependency and licence changes between software versions. They need a repeatable inventory comparison, not a vulnerability exploit or patch ranking.

**Scenario:** A simulated software delivery team. **Decision owner:** Software release manager. Fictional professional assignment, not a live commission.

## Decision
Can the team use an automated SBOM diff as release-review evidence?

## Scope
CycloneDX example BOM v1.3, a second derived version with known changes and 10 validation fixtures. Compare component IDs/purl/name-version and declared dependency edges; no live package scanning or exploitation.

**Delivery window:** 5–7 days (8–14 hours)

## Work packages
1. Inspect BOM schema version and component/dependency presence. Record count and IDs; use purl where present, otherwise documented identity (not name alone where ambiguous).
2. Obtain matching v1.3 JSON schema from CycloneDX specification repository and implement schema/structural validation. Record warnings for missing keys and inconsistent dependency references.
3. Create v2 from v1 via controlled mutation plan, preserving original. Implement comparison of added/removed components, version changes, declared licences and dependency edges; keep unknown distinct from absent.
4. Run 10 fixtures plus clean control, including duplicate/unknown IDs and malformed JSON. Record correct decisions and exact before/after component counts.
5. Produce human-readable release diff and decision recommendation; note SBOM is declared metadata, not proof of installed software or security.

## Outputs
| ID | Submission path | Required contents |
| --- | --- | --- |
| D1 | data/processed/bom_v2.json; config/identity_policy.md | Frozen v1/v2, changes, identifier matching and source hash. |
| D2 | src/; tests/; requirements.txt | Version-aware validation and dependency comparison. |
| D3 | outputs/component_diff.csv; outputs/dependency_diff.csv; outputs/test_results.csv | Added/removed/version/licence/edge changes plus warnings and fixture outcomes. |
| D4 | reports/release_review.md | Release-review decision, unknown licence list and limitations. |


Out of scope: production deployment, unrelated analysis, paid services, real confidential or personal data, unsupported claims. See [acceptance](ACCEPTANCE_CRITERIA.md). A negative result is valid if honestly evidenced and release is deferred where required.
