## Section 7: Role of OULD in the cMod Ecosystem

### Positioning

OULD provides the update chronology of the cMod ecosystem. Each `ould:Update` carries its registration time with `time:inXSDDateTime`. Building times on an update use `ocp:hasActualTime` or `ocp:hasEstimatedTime`. File snapshots use `prov:generatedAtTime` on linked data objects. OULD is not the carrier of file chronology for the ecosystem.

### Layers of the cMod ecosystem

Four ontology modules work as layers in one ecosystem. Each layer answers a different modelling question. The layers do not mean that only three ontologies exist.

| Layer focus | Module | Contribution |
|-------------|--------|----------------|
| When in general | OCP | Chronological processes, lifecycles, temporal parthood |
| When in construction | OCCP | Construction phases (PhaseA through PhaseM), instants, cycles |
| Who or what evolves | **OULD** | Versionable entities, update chains, linked data |
| Where | AMO | Spatial areas, anchors, scopes of validity |

### Relationships to other ontologies

**OULD → OCP/OCCP**: `ould:hasChronologyEntry` links `UpdatableEntity` individuals to OCP/OCCP temporal entities. `ould:Update` is a `time:Instant`. Building chronology on an update uses `ocp:hasActualTime` or `ocp:hasEstimatedTime`. Update registration time on `ould:Update` uses `time:inXSDDateTime`. For `ould:LinkedData`, use `prov:generatedAtTime` when you need a concrete snapshot time for the linked object.

**OULD → AMO**: `amo:Anchor` is a subclass of `ould:UpdatableEntity`. Anchors inherit update chain semantics. `ould:LinkedData` is used in AMO for spatial data objects.

**OULD → OCCP (suite integration)**: Update chains can be queried together with construction phases when both are present in one dataset.

### OULD CONSTRUCT in the CMA pipeline

The five PUBLICATION `.rq` files (order `OULD_CMA_STEMS`) are executed via `_runner/validate.py` and in the full CMA chain **after** the OCP batch and OCCP block ([`../../_shared/materialize_cma_publication.py`](../../_shared/materialize_cma_publication.py)). `02_activity_inverse` derives `prov:wasGeneratedBy`. Details: [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md) §5–§6.

### Role alongside suite examples

The suite documentation describes how to use the complete cMod suite. It also describes how to build a Chronological Model ABox (CMA) from OCP, OCCP, OULD and AMO. The suite documentation is available at [cMod](https://w3id.org/cmod/).

### Summary

| Aspect | OULD contribution |
|--------|-------------------|
| **cMod** | Update chronology on `ould:Update`. Hash chain and linked data management. Versioning stays with Git |
| **OCP** | Building chronology properties on updates. Bridge via `hasChronologyEntry` |
| **OCCP** | Queries that combine updates with construction phases when both are in the graph |
| **AMO** | `amo:Anchor` as subclass of `ould:UpdatableEntity`. Linked data for spatial files |

OULD links data management and process modelling in the cMod ecosystem so information changes stay traceable.
