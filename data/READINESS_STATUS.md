# Data-readiness review — 30 December 2026

**Status:** Default data/fixture readiness checks passed on a clean local copy.

```text
OK data/raw/bom_v1.json records: 1
OK data/samples/publisher/schema/bom-1.3.schema.json records: 1
OK data/samples/publisher/schema/spdx.schema.json records: 1
OK data/samples/bom_mutations.csv records: 10
OK data/samples/fixture_rules.md records: 1
Input checks: 5 of 5 passed; format/fields/count only.
```

Additional test: CycloneDX 1.3 example validated against bundled Draft 7 schema and offline SPDX reference; three components, no dependencies.

The default source is bundled or Mettelo-authored. No separate external dataset download is required. Follow the [download guide](DOWNLOAD_GUIDE.md) and rerun the input check on your machine.

This verifies source format, expected fields and counts only, not the participant's implementation, model performance, production fitness or all software installs. Record your own hashes and scope in the source manifest.
