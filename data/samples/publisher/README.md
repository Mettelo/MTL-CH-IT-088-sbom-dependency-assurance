# Publisher inputs
- [CycloneDX example BOM](https://github.com/CycloneDX/bom-examples/blob/master/VEX/bom.json), unmodified blob 4bac9003840810cf72ca95d3cd4c674b3134b86c; [CC0 1.0 licence](LICENSE-BOM.txt), three components, no dependencies.
- [CycloneDX 1.3 schema](https://github.com/CycloneDX/specification/blob/master/schema/bom-1.3.schema.json) (internal ID 1.3a) and [SPDX schema](https://github.com/CycloneDX/specification/blob/master/schema/spdx.schema.json) unmodified blobs 63a35b7eca84ff0eeb6320ac9d53505fb513e09f, 566c4a32518c60778e55a56ccf71bf781320b279; [Apache 2.0 licence](schema/LICENSE.txt). Use together; resolve spdx.schema.json locally, not via remote lookup.

Copy BOM via `python scripts/check_inputs.py --prepare`; retain original. Create separate synthetic baseline with known edge for B06/B07.
