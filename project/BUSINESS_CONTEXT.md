# Business context

## Business problem
Release teams cannot reliably identify component, dependency and licence changes between software versions. They need a repeatable inventory comparison, not a vulnerability exploit or patch ranking.

**Scenario:** A simulated software delivery team. **Decision owner:** Software release manager. Fictional professional assignment, not a live commission.

## Decision
Can the team use an automated SBOM diff as release-review evidence?

## Scope
CycloneDX example BOM v1.3, a second derived version with known changes and 10 validation fixtures. Compare component IDs/purl/name-version and declared dependency edges; no live package scanning or exploitation.

## Current and future state
Current manual or inconsistent processes are a fictional baseline to investigate, not a claim of real company performance. The target is a reproducible bounded workflow with auditable source inputs, controls, measured results and a recommendation the decision owner can inspect. No live client access or real deployment. Record assumptions, stakeholder needs, data rights and limitations; do not overclaim business impact.
