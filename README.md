# OULD – Ontology for Updates and Linked Data

**Part of the [cMod – Chronological Model Ontology Suite](https://github.com/DigitalizeMe/cMod)** (suite IRI: `https://w3id.org/cmod/`)

Publication package for the OULD ontology. OULD models updates, activities, and linked data with temporal lifecycles from OCP/OCCP. It integrates PROV-O, OWL-Time, and DCTerms and is interoperable with OCP and OCCP.

**Ontology IRI**: `https://w3id.org/cmod/ould` (term namespace: `https://w3id.org/cmod/ould#`)

## Contents

| Folder | Contents |
|--------|----------|
| **TBOX/** | `OULD_TBOX.ttl` |
| **SHACL/** | `OULD_SHACL-Shapes.ttl` |
| **SPARQL/** | CONSTRUCT (01, 02, 03, 04, 05; order in `SPARQL/construct/README.md`), series queries (S01–S12) |
| **ABOX/** | Series (S01–S12), `construct_verification/`, failcases, `expected_results/` |
| **Documentation/** | German (`Documentation/DE/`) and English (`Documentation/EN/`) |

The ABox series S01–S12 is stored as deltas under [`ABOX/series/deltas/`](ABOX/series/deltas/) (`<stage>.delta.ttl`, and `<stage>.remove.ttl` where triples drop). Each delta follows the **OCP ABox series layout** (see [`OCP_S02_FirstPhase.delta.ttl`](https://github.com/DigitalizeMe/OCP/blob/main/ABOX/series/deltas/OCP_S02_FirstPhase.delta.ttl)): `@prefix` at the top, then the current step with `Goal` / `Demonstrates` / `Related` and **new** triples. S12 remains as the full file `OULD_OCCP_S12_Inverses_DataLocation.ttl`. Composition, `--check` and `--materialize` are described in [`ABOX/series/README.md`](ABOX/series/README.md). **Narrative staging:** **S05** only estimated review ends and the OCCP timeline (no `ould:LinkedData`, no `UpdateReplacementActivity`); **S06** introduces linked data including `prov:generatedAtTime` and `ould:hasAffectedLinkedData` on LD-introducing activities; **S07** replacement of the last Update of a chain (`replacesUpdate` on floor), further LD versions as a linear continuation, **one** final `ould:hasOfflineData` for the slab_left drawing v3. Chains stay linear. OULD has no branches or merges, Git versions alternative states. **Formal** SHACL validation, the CONSTRUCT run, and the SPARQL reference check use **S12**; S01–S11 support stepwise reading. Maintain the series as deltas in `ABOX/series/deltas/`.

**S12** (`OULD_OCCP_S12_Inverses_DataLocation.ttl`) is the last stage of the series and its reference graph. Each stage takes over the graph of its predecessor and adds new triples. In S03, S09, S11 and S12 new triples also replace single triples of the predecessor (see the `.remove.ttl` files in `ABOX/series/deltas/`). It stays valid and keeps the warnings listed in `ABOX/expected_validation.csv`. It does not become warning-free. Integrity in OULD is the hash chain (`ould:hasHash`, `ould:hasPreviousHash`, `ould:hasNewHash`). Versioning stays with Git (DEC-2026-56).

## CMA / CONSTRUCT (short)

- **OULD block:** [`_runner/validate.py`](https://github.com/DigitalizeMe/cMod/blob/main/_runner/validate.py) in [DigitalizeMe/cMod](https://github.com/DigitalizeMe/cMod) runs the five `.rq` files in `OULD_CMA_STEMS` order. `02_activity_inverse` derives `prov:wasGeneratedBy`.
- **Full CMA:** [`_shared/materialize_cma_publication.py`](https://github.com/DigitalizeMe/cMod/blob/main/_shared/materialize_cma_publication.py) (OCP → OCCP → OULD → AMO). Normative: [`_shared/CMA_CONSTRUCT_reference.md`](https://github.com/DigitalizeMe/cMod/blob/main/_shared/CMA_CONSTRUCT_reference.md) sections 5–6.

## Dependencies

- PROV-O
- OWL-Time
- DCTerms

## Quick start

### Prerequisites

- Python 3.11+
- `pip install -r requirements.txt` (rdflib, pyshacl, PyYAML; pins in `_runner/requirements_lock.txt`)

### Standalone (this repository)

From this package root (the OULD repository root). GitHub ZIP extracts named `OULD-main` are accepted.

```text
pip install -r requirements.txt
python run_ould_offline.py
```

The bundled `_runner/validate.py` runs this package. Sibling TBox, SHACL and CONSTRUCT copies live under `_shared/deps/` when the other modules are absent.

### Full suite

The unified runner needs all five module folders as siblings (`OCP`, `OCCP`, `OULD`, `AMO`, `cMod`). A clone of only [DigitalizeMe/cMod](https://github.com/DigitalizeMe/cMod) is not sufficient for `validate.py`.

From the suite root (the parent of those five folders):

```text
pip install -r _runner/requirements_lock.txt
python _runner/validate.py --only OULD,OULD_construct,OULD_order,OULD_queries
```

The unified runner checks this package in the suites `OULD` (SHACL on series and failcases per `ABOX/expected_validation.csv`), `OULD_construct` (CONSTRUCT verification in `ABOX/construct_verification/`, 6 cases) and `OULD_queries` (SPARQL series against `ABOX/expected_results/*.json`). Reference graph for the queries is S12 plus CONSTRUCT 01 through 05. Exit 0 means all results match. Results are written to `validation_out/` (`report.md`, `results.csv`, `queries.csv`, `construct_verification.csv`). With `--only OULD,OULD_construct,OULD_order,OULD_queries` only this package is checked.

Runner provided **as is**; use at your own risk.

## Reports

- `validation_out/report.md` of the unified runner (generated per run)
- [`VALIDATION.md`](VALIDATION.md) – release certificate

## Time literals

The update timestamp `time:inXSDDateTime`, `ould:entryTime` and the PROV times (`prov:generatedAtTime`, `prov:startedAtTime`, `prov:endedAtTime`) are `xsd:dateTime` with explicit time zone, written in UTC with a trailing `Z`. A value without zone is a violation (`osh:TimeFormatShape` for `time:inXSDDateTime`; `ould:EntryAndActivityTimeFormatShape` for `ould:entryTime`, `prov:startedAtTime` and `prov:endedAtTime`). cMod uses `time:inXSDDateTime` instead of `time:inXSDDateTimeStamp`. The technical reasons and test results are described in the [OCP README](https://github.com/DigitalizeMe/OCP/blob/main/README.md), section "Time literals".

## Validation (SHACL)

**Reference implementation:** pyshacl. GraphDB SHACL may diverge on `sh:sparql` constraints. OULD shapes use the term namespace (`ould:…Shape`); see `Documentation/EN/Section_5_SHACL-Shapes.md`.

### GraphDB — competency queries (manual)

1. Load OULD (+ sibling OCP/OCCP) TBoxes and proof ABox S12.
2. Apply CONSTRUCT `SPARQL/construct/` (order in `SPARQL/construct/README.md`).
3. Run `SPARQL/series/*.rq`; compare to `ABOX/expected_results/*.json`.

## License

CC-BY-4.0 – see [LICENSE](LICENSE).
