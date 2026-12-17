## Appendices

### Glossary

Alphabetical list of central terms from the OULD ontology.

- **ould:Container**: Class for grouping entities (e.g., Site); contains UpdatableEntities via `ould:contains`. A container version is a Git commit of the file tree, not an OULD term (DEC-2026-56).
- **ould:LinkedData**: Class for linked files (IFC, PDF, GeoJSON); with `ould:hasOnlineData` / `ould:hasOfflineData`.
- **Hash chain**: `ould:hasHash` on the UpdatableEntity; `ould:hasPreviousHash` and `ould:hasNewHash` on the UpdateActivity. `ould:HashChainGapWarning` reports a mismatch with the predecessor activity. Versioning stays with Git (DEC-2026-56).
- **ould:Update**: Point in time of a change event; subclass of `time:Instant` and `prov:Entity`; requires timestamp and generating activity.
- **ould:UpdateActivity**: Activity that generates updates; carries deltas (hash, IFC ID).
- **ould:UpdateChain**: Chain of updates per UpdatableEntity; `ould:hasUpdateChainElement` links updates.
- **ould:UpdateReplacementActivity**: Specialization of UpdateActivity. Replaces exactly the last Update of a chain via `ould:replacesUpdate`. The successor rule is a violation in SHACL.
- **ould:UpdatableEntity**: Versionable entity; has UpdateChain, optionally LinkedData and ChronologyEntry.
- **ould:hasChronologyEntry**: Bridge to OCP/OCCP; links UpdatableEntity with Phase/Instant.
- **ould:hasPredecessor / ould:hasSuccessor**: Sequential ordering of updates (inferred by CONSTRUCT).
- **ould:hasUpdateChainElement**: Links UpdateChain with its updates (explicit or inferred).

### Prefixes
- ould: `https://w3id.org/cmod/ould#`
- ocp ontology: `https://w3id.org/cmod/ocp` (terms: `https://w3id.org/cmod/ocp#`)
- occp: `https://w3id.org/cmod/occp#`
- time: `http://www.w3.org/2006/time#`
- prov: `http://www.w3.org/ns/prov#`
- dct: `http://purl.org/dc/terms/`
- xsd: `http://www.w3.org/2001/XMLSchema#`

### Sources & Files
- TBox: `TBOX/OULD_TBOX.ttl`
- SHACL: `SHACL/OULD_SHACL-Shapes.ttl`
- ABox examples: `ABOX/series/`
- CONSTRUCT queries: `SPARQL/construct/` (01_hierarchical.rq, 02_activity_inverse.rq, 03_update_entity_link.rq, 04_successor.rq, 05_predecessor.rq)
- CONSTRUCT verification: `ABOX/construct_verification/`, `Documentation/EN/CONSTRUCT_Verification.md`

### CONSTRUCT Enrichment
The CONSTRUCT queries infer implicit triples (inverses and entity links). Execute them in the order 01, 02, 03, 04, 05. Details and individual verifications: see `CONSTRUCT_Verification.md`.

### References

- **PROV-O / Provenance**
  - Lebo, T., Sahoo, S. & McGuinness, D. (2013). *PROV-O: The PROV Ontology*. W3C Recommendation.

- **OWL-Time / Time Modeling**
  - Cox, S. & Little, C. (2022). *Time Ontology in OWL*. W3C Recommendation.

- **OCP/OCCP / cMod Ecosystem**
  - OCCP package documentation ([https://github.com/DigitalizeMe/OCCP/tree/main/Documentation/](https://github.com/DigitalizeMe/OCCP/tree/main/Documentation/)).

- **In the Publication Package**
  - `TBOX/OULD_TBOX.ttl` – TBox definition of the OULD ontology.
  - `SHACL/OULD_SHACL-Shapes.ttl` – SHACL validation rules for OULD.
  - `ABOX/series/` – OULD example ABoxes (S01–S12).
  - `ABOX/expected_results/` – SPARQL reference results (rdflib).
  - `ABOX/VALIDATION_RESULT.md` – Validation summary (CONSTRUCT + SHACL).
  - `_runner/` – PUBLICATION runner, suite `OULD_queries` checks the series queries.

### ABox series overview (S01–S12)

S01–S11 illustrate the narrative step by step. **S12** is the last stage of the series. **SHACL** validation, **CONSTRUCT** enrichment and the **SPARQL** reference suite use S12. Each stage takes over the graph of its predecessor and adds new triples. In S03, S09, S11 and S12 new triples also replace single triples of the predecessor.

| Series | ABox File | Focus |
|--------|-----------|-------|
| S01 | deltas/OULD_OCCP_S01_Init.delta.ttl | UpdatableEntity, Update, UpdateChain, hasChronologyEntry |
| S02 | deltas/OULD_OCCP_S02_AddBuilding.delta.ttl | hasChild, hasParent, no Updates |
| S03 | deltas/OULD_OCCP_S03_AddStorey.delta.ttl | Chain heads, chain lengths, no OCCP phases |
| S04 | deltas/OULD_OCCP_S04_AddBuildingSubcomponent.delta.ttl | Hierarchy paths, phase coverage |
| S05 | deltas/OULD_OCCP_S05_EstimatedEnds.delta.ttl | Phase B review, hasEstimatedEnd/hasEstimatedTime, submission instants (no LD, no replacement) |
| S06 | deltas/OULD_OCCP_S06_LinkedData.delta.ttl | LinkedData, hasLinkedData, LD-introducing updates, prov:generatedAtTime, hasAffectedLinkedData |
| S07 | deltas/OULD_OCCP_S07_UpdateReplacement.delta.ttl | UpdateReplacementActivity, replacesUpdate at chain end (floor), linear continuation of slab_left with v3, final offline path (single hasOfflineData on v3) |
| S08 | deltas/OULD_OCCP_S08_SiteContainer.delta.ttl | Container, uncontained Entities |
| S09 | deltas/OULD_OCCP_S09_SiteChronology.delta.ttl | Chronology entries on containers |
| S10 | deltas/OULD_OCCP_S10_BatchUpdate_OnlineLinkedData.delta.ttl | hasOnlineData, batch updates |
| S11 | deltas/OULD_OCCP_S11_IFCIDChange.delta.ttl | IFC ID and hash deltas |
| S12 | OULD_OCCP_S12_Inverses_DataLocation.ttl | Inverse properties, last stage (full file) |

S12 is the final state of the series and serves as reference for SHACL validation and CONSTRUCT enrichment.

### Index

- **Classes** (Section 2): `ould:UpdatableEntity`, `ould:Update`, `ould:UpdateChain`, `ould:UpdateActivity`, `ould:UpdateReplacementActivity`, `ould:Container`, `ould:LinkedData`.
- **Object Properties** (Section 3): `ould:hasUpdateChain`, `ould:hasUpdateChainElement`, `ould:hasPredecessor`, `ould:hasSuccessor`, `ould:hasChronologyEntry`, `ould:hasLinkedData`, `ould:replacesUpdate`, `ould:contains`.
- **Datatype Properties** (Section 4): `ould:hasPreviousHash`, `ould:hasNewHash`, `ould:hasPreviousIFCModelID`, `ould:hasNewIFCModelID`, `ould:hasOnlineData`, `ould:hasOfflineData`.
- **SHACL Shapes** (Section 5): `UpdateEventShape`, `UpdateActivityShape`, `UpdateReplacementActivityShape`, `UpdateChainShape`, `UpdatableEntityShape`, `ContainerShape`, `LinkedDataShape`, `HashChainGapWarning`. 22 shapes (13 violation, 9 warning).

### Notes

- Validation: `python _runner/validate.py` (CONSTRUCT + SHACL).
- Interop: Connection to OCP/OCCP via `ould:hasChronologyEntry`.
