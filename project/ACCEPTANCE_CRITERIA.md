# Acceptance criteria

| ID | Acceptance evidence |
| --- | --- |
| AC1 | All 10 fixtures plus clean control executed; seeded valid changes correctly identified and malformed inputs rejected. |
| AC2 | No component identity merged solely by name when ambiguous; unknown licence reported, not assumed compliant. |
| AC3 | Before + additions − removals reconciles to after for unique identity inventory; changed versions classified correctly. |
| AC4 | No exploit, live credentials, unsupported claim of software security or real-world exposure. |


## Metric contract
change detection = correctly detected seeded changes / seeded changes; invalid BOM reject rate; component count reconciliation; unknown licence count.

## Procedure
1. Freeze scope and expected results before scoring. Do not feed reference answers to model/validator.
2. Execute every required case, record failure/time-out and keep full denominator.
3. Independently inspect at least five applicable source/fixture checks. For a workbook trace evidence to original input.
4. Save actual vs expected, pass/fail, evidence path and reason using [test template](../templates/TEST_RESULTS.md).
5. Clean rerun representative cases; report actual command, date and outcome. No fabricated pass.

A below-threshold model can be an honest completed evaluation; do not recommend release if target fails. Mandatory safety/source/reproducibility failures are incomplete until resolved.

## Participant completion gate

10 fixture tests plus clean control, seeded valid changes found, malformed input rejected; inventory before + additions − removals = after; unknown licence not assumed compliant.

Validate the [output contract](../templates/OUTPUT_CONTRACT.md). Pilot targets are decision rules, not achieved results. Retain full failure denominators.
