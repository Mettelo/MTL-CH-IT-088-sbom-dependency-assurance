# Requirements

Can the team use an automated SBOM diff as release-review evidence?

## Functional
- FR1: Inspect BOM schema version and component/dependency presence. Record count and IDs; use purl where present, otherwise documented identity (not name alone where ambiguous).
- FR2: Obtain matching v1.3 JSON schema from CycloneDX specification repository and implement schema/structural validation. Record warnings for missing keys and inconsistent dependency references.
- FR3: Create v2 from v1 via controlled mutation plan, preserving original. Implement comparison of added/removed components, version changes, declared licences and dependency edges; keep unknown distinct from absent.
- FR4: Run 10 fixtures plus clean control, including duplicate/unknown IDs and malformed JSON. Record correct decisions and exact before/after component counts.
- FR5: Produce human-readable release diff and decision recommendation; note SBOM is declared metadata, not proof of installed software or security.

## Non-functional
- Free/local tooling; versioned source/config and repeatable execution.
- Immutable inputs; source lineage, counts, rights, scope and unknowns recorded.
- Appropriate privacy, security and safety boundary in brief; no secrets or production access.
- Editable implementation and stakeholder-friendly outputs with dates/units; no screenshots-only submission.
- Do not fabricate results, remove failed tests or conflate release targets with actual results.

## Acceptance
| ID | Acceptance evidence |
| --- | --- |
| AC1 | All 10 fixtures plus clean control executed; seeded valid changes correctly identified and malformed inputs rejected. |
| AC2 | No component identity merged solely by name when ambiguous; unknown licence reported, not assumed compliant. |
| AC3 | Before + additions − removals reconciles to after for unique identity inventory; changed versions classified correctly. |
| AC4 | No exploit, live credentials, unsupported claim of software security or real-world exposure. |

