# Data dictionary — initial contract

**Grain and source:** Official CC0 CycloneDX example JSON plus supplied mutation scenarios.

**Expected fields:** bomFormat, specVersion, components[].bom-ref/name/version/purl/licenses, dependencies[].ref/dependsOn; some fields may be missing. Preserve unknown licence and identity ambiguity.

## Field-level reference

bomFormat/specVersion/version: CycloneDX/version/document revision; components[].bom-ref: unique ref; purl: package URL, exclude version for match only if stable coordinates; name/version/licenses: declared metadata; dependencies[].ref/dependsOn: existing component refs; B01–B10 expected outcomes: test oracle.

Confirm the actual source columns and types. Complete this table for every required and derived field before implementation.

| Observed field | Meaning / unit | Source type | Working type | Null / unknown rule | Key / join role | Non-sensitive example |
|---|---|---|---|---|---|---|
| | | | | | | |

Profile counts, unique keys, missingness, unexpected types and exclusions. Distinguish source baseline exceptions from injected defects. Test oracle fields are never model inputs. See [metric definitions](../project/ACCEPTANCE_CRITERIA.md).
