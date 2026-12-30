# Data acquisition

**Start with [Download and access guide](DOWNLOAD_GUIDE.md)** for file-specific steps, alternative routes and checks.

Official CC0 CycloneDX example JSON plus supplied mutation scenarios.

- [CycloneDX VEX example BOM](https://raw.githubusercontent.com/CycloneDX/bom-examples/master/VEX/bom.json) — [alternative](https://github.com/CycloneDX/bom-examples/blob/master/VEX/bom.json); filename data/raw/bom_v1.json.

- [bom_mutations.csv](samples/bom_mutations.csv)
- [fixture_rules.md](samples/fixture_rules.md)

**Required fields:** bomFormat, specVersion, components[].bom-ref/name/version/purl/licenses, dependencies[].ref/dependsOn; some fields may be missing. Preserve unknown licence and identity ambiguity.

Keep originals under raw/ and working results under processed/. See [dictionary](DATA_DICTIONARY.md), [source register](SOURCE_REGISTER.md) and [manifest](metadata/SOURCE_MANIFEST.md). Use supplied fixture labels only for evaluation. No real client information. External files not bundled unless listed.

## Default licensed local source

**Recommended offline route:** [bundled official BOM](samples/publisher/bom_v1.json) and [offline version-specific schemas and licences](samples/publisher/README.md). Run --prepare. Example has three components and no dependency array; create a separate synthetic baseline edge for B06/B07 without modifying original.

