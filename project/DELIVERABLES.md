# Deliverables specification

Create these in your delivery repository (not the master brief).

| ID | Submission path | Required contents |
| --- | --- | --- |
| D1 | data/processed/bom_v2.json; config/identity_policy.md | Frozen v1/v2, changes, identifier matching and source hash. |
| D2 | src/; tests/; requirements.txt | Version-aware validation and dependency comparison. |
| D3 | outputs/component_diff.csv; outputs/dependency_diff.csv; outputs/test_results.csv | Added/removed/version/licence/edge changes plus warnings and fixture outcomes. |
| D4 | reports/release_review.md | Release-review decision, unknown licence list and limitations. |


D1: source/fixture version, rights, retrieval date/hash, observed counts, stakeholder decision and assumptions. D2: executable entry point or editable workbook with refresh/run steps and actual software versions. D3: case IDs, actual and expected results, failures, traceable evidence and reconciliations; retain full denominator. D4: 1–2 page stakeholder recommendation for Software release manager, measured results, limitations and next actions, demonstration.

## Submission extras
- Delivery README with setup/run instructions and D1–D4 file mapping.
- reports/final_submission.md using [template](../templates/FINAL_SUBMISSION.md).
- reports/test_report.md using [test template](../templates/TEST_RESULTS.md).
- reports/self_assessment.md with rubric evidence links.

Equivalent editable formats acceptable if mapped explicitly. Do not commit external raw data unless rights permit redistribution and Mettelo approves; use source manifest and retrieval instructions.

**Derived-data handover:** data/processed is ignored by default to avoid accidentally publishing source-derived personal or restricted data. For a small approved non-sensitive derived artefact, explicitly add it with `git add -f data/processed/<filename>` only after rights/checks; otherwise provide the manifest, schema, small permitted example and reproducible processing command instead. Do not force-add an entire raw or processed directory.

## Exact submission evidence

Use the [output contract](../templates/OUTPUT_CONTRACT.md) and blank CSV headers. 10 fixture tests plus clean control, seeded valid changes found, malformed input rejected; inventory before + additions − removals = after; unknown licence not assumed compliant.
