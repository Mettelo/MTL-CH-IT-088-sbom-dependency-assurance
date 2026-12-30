# Start here — participant checklist

## 1. Input setup
Clone the repository or use Code → Download ZIP and extract. Open terminal in folder containing README.md. All default data available locally in this repository after clone/ZIP or local preparation. No external data download needed.

| Required file | Format | Minimum input count/check |
| --- | --- | --- |
| data/raw/bom_v1.json | json | 1 |
| data/samples/publisher/schema/bom-1.3.schema.json | json | 1 |
| data/samples/publisher/schema/spdx.schema.json | json | 1 |
| data/samples/bom_mutations.csv | csv | 10 |
| data/samples/fixture_rules.md | text | 1 |


Optional Python 3.11+ standard-library helper: `python scripts/check_inputs.py --prepare`. No packages required for this input check. It opens inputs, checks required fields/counts and prints SHA-256; never overwrites. Non-coding participants can inspect files manually. A failed input check is a blocker; follow [download guide](../data/DOWNLOAD_GUIDE.md). Complete source manifest, including licence and actual counts. **Recommended offline route:** [bundled official BOM](samples/publisher/bom_v1.json) and [offline version-specific schemas and licences](samples/publisher/README.md). Run --prepare. Example has three components and no dependency array; create a separate synthetic baseline edge for B06/B07 without modifying original.


## 2. Work sequence
Use bundled official version 1.3 BOM (3 components, no dependencies) and offline schema. Preserve source; create a separate labelled synthetic baseline with one valid edge between distinct existing bom-refs before B06/B07. Create independent mutations. Compare stable identity, declared licence and edges; malformed/ambiguous/invalid references reject or review.

## 3. Deliver evidence
[Detailed deliverables](DELIVERABLES.md), [exact output contract](../templates/OUTPUT_CONTRACT.md), [acceptance criteria](ACCEPTANCE_CRITERIA.md). Submit editable work and actual test results, not just screenshots or empty templates. Record errors, never invent results.

## 4. Completion gate
10 fixture tests plus clean control, seeded valid changes found, malformed input rejected; inventory before + additions − removals = after; unknown licence not assumed compliant.

[Assessment rubric](ASSESSMENT_RUBRIC.md). Honest below-pilot outcomes may complete the evaluation; unresolved input, mandatory safety and reproducibility failures cannot count as passes.
