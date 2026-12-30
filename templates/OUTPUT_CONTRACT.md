# Exact submission output contract

Minimum required output fields and grain. CSV UTF-8 headers, JSONL one JSON object per line; rates 0–1 unless labelled percent; missing values blank/null with reason. These templates are not answers. Populate actual results. Other D1–D4 files in [deliverables](../project/DELIVERABLES.md) remain required.

| Output path | Required keys/columns | Grain |
| --- | --- | --- |
| outputs/component_diff.csv | case_id,identity,old_ref,new_ref,old_version,new_version,old_licence,new_licence,change_type,review_reason | all detected component changes |
| outputs/dependency_diff.csv | case_id,from_ref,to_ref,change_type,review_reason | edge changes and reference warnings |
| outputs/test_results.csv | case_id,expected,actual,pass,before_count,added_count,removed_count,after_count,reconciliation,validation_status,reason | 11 cases; N/A if parse invalid |


## Review
10 fixture tests plus clean control, seeded valid changes found, malformed input rejected; inventory before + additions − removals = after; unknown licence not assumed compliant.

Report scope, data and licence, methodology, measured results, failed checks, limitations and evidence-backed recommendation. Record actual tool version and rerun command. For source-restricted derived files provide reproducible build plus small approved evidence rather than republishing.
