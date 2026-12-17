# Verification Documentation: OULD CONSTRUCT Queries

**Date:** 2026-04-01  
**Context:** Publication of the OULD ontology (without Python implementation)

---

## 1. Subject

The OULD CONSTRUCT queries infer implicit triples (inverses and entity links). This verification documentation refers exclusively to:

- **SPARQL files:** `SPARQL/construct/01_hierarchical.rq`, `02_activity_inverse.rq`, `03_update_entity_link.rq`, `04_successor.rq`, `05_predecessor.rq`
- **Minimal ABoxes:** `ABOX/construct_verification/01_input_hierarchical.ttl` … `05_input_predecessor.ttl`  
- **Expected results:** `ABOX/construct_verification/expected/NN_expected_*.ttl`

A Python reference implementation is **not** part of this publication.

**CMA order:** Canonical order is `SPARQL/construct/README.md` (`OULD_CMA_STEMS`). `02_activity_inverse` derives `prov:wasGeneratedBy`. Runner: `_runner/validate.py`. Full CMA: [`../../_shared/materialize_cma_publication.py`](../../_shared/materialize_cma_publication.py). See [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md) §5.

---

## 2. Individual Verification per Query

| No. | Query File | Inference | Input | Expected |
|-----|------------|-----------|-------|----------|
| 01 | `01_hierarchical.rq` | ould:hasChild, ould:hasParent | `01_input_hierarchical.ttl` | `01_expected_hierarchical.ttl` |
| 02 | `02_activity_inverse.rq` | prov:wasGeneratedBy | `02_input_activity_inverse.ttl` | `02_expected_activity_inverse.ttl` |
| 02 | `02_activity_inverse.rq` | prov:generated from prov:wasGeneratedBy | `02_input_activity_inverse__from_inverse.ttl` | `02_expected_activity_inverse__from_inverse.ttl` |
| 03 | `03_update_entity_link.rq` | ould:hasUpdatableEntity | `03_input_update_entity_link.ttl` | `03_expected_update_entity_link.ttl` |
| 04 | `04_successor.rq` | ould:hasSuccessor | `04_input_successor.ttl` | `04_expected_successor.ttl` |
| 05 | `05_predecessor.rq` | ould:hasPredecessor | `05_input_predecessor.ttl` | `05_expected_predecessor.ttl` |

---

## 3. Procedure

1. Load graph from the respective input TTL.
2. Execute CONSTRUCT query from the respective .rq file.
3. Compare result graph with the respective expected TTL (criterion: graph isomorphism).
4. For the complete sequence: execute the five queries in CMA order on the growing graph.

---

## 4. Reproduction

Any SPARQL 1.1 engine can execute the queries (e.g., Apache Jena ARQ, rdflib, Blazegraph).

**CONSTRUCT verification:**
```powershell
python _runner/validate.py
```
(uses only rdflib + .rq, no OULD Python module)

**Complete validation:** `_runner/validate.py` (CONSTRUCT + SHACL + failcases).

The paths refer to the OULD publication package:

- `SPARQL/construct/`
- `ABOX/construct_verification/`

---

## 5. Publication

The following artifacts are part of the OULD publication:

- TBox, SHACL shapes
- ABox examples (series, construct_verification)
- CONSTRUCT queries (01, 02, 03, 04, 05)
- This verification documentation
