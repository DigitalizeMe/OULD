# OULD CONSTRUCT queries (publication)

SPARQL `CONSTRUCT` queries that enrich OULD ABoxes before SHACL validation and SPARQL competency checks.

## Order (`OULD_CMA_STEMS`)

`_runner/validate.py` runs these stems in order (one `.rq` file per stem under this folder):

1. `01_hierarchical`
2. `02_activity_inverse` (schließt beide Richtungen von prov:generated und prov:wasGeneratedBy)
3. `03_update_entity_link`
4. `04_successor`
5. `05_predecessor`

Five files remain. `01_update_chains`, `02_container` and `05_time_relationships` are not part of this package. On the publication series and on the three demonstrators they added no triple that was not already present.

`02`, `03` and `05` close a real gap. `03` and `05` stay invisible in the demonstrators, because the same edge is already asserted by hand. `02` is visible in Demonstrator 2. The raw graph leaves `prov:wasGeneratedBy` off `d2:A_PhA_Anlage`. The activity still states `prov:generated`. The template restores the inverse.

Verification: `_runner/validate.py`, suite `OULD_construct` (6 isolated checks: 5 queries, stem `02` also checked in the reverse direction). Documentation: `Documentation/EN/CONSTRUCT_Verification.md` / `Documentation/DE/NACHWEIS_CONSTRUCT.md`.

For the full cMod CMA pipeline (OCP → OCCP → OULD → AMO), see `_runner/validate.py` (pipeline `full_cma`) and [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md).
