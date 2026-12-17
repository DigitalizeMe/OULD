# Nachweisdokumentation: OULD CONSTRUCT-Queries

**Stand:** 2026-12-13  
**Kontext:** Veröffentlichung der OULD-Ontologie (ohne Python-Implementierung)

---

## 1. Gegenstand

Die OULD-CONSTRUCT-Queries inferieren implizite Tripel (Inverse und Entity-Links). Diese Nachweisdokumentation bezieht sich ausschließlich auf:

- **SPARQL-Dateien:** `SPARQL/construct/01_hierarchical.rq`, `02_activity_inverse.rq`, `03_update_entity_link.rq`, `04_successor.rq`, `05_predecessor.rq`
- **Minimale ABoxen:** `ABOX/construct_verification/01_input_hierarchical.ttl` … `05_input_predecessor.ttl`  
- **Erwartete Ergebnisse:** `ABOX/construct_verification/expected/NN_expected_*.ttl`

Eine Referenzimplementierung in Python ist **kein** Bestandteil dieser Veröffentlichung.

**CMA-Reihenfolge:** Kanonisch `SPARQL/construct/README.md` (`OULD_CMA_STEMS`). `02_activity_inverse` leitet `prov:wasGeneratedBy` ab. Ausführung: `_runner/validate.py`. Gesamt-CMA: [`../../_shared/materialize_cma_publication.py`](../../_shared/materialize_cma_publication.py). Siehe [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md) §5.

---

## 2. Einzelnachweis pro Query

| Nr | Query-Datei | Inferenz | Input | Expected |
|----|-------------|---------|-------|----------|
| 01 | `01_hierarchical.rq` | ould:hasChild, ould:hasParent | `01_input_hierarchical.ttl` | `01_expected_hierarchical.ttl` |
| 02 | `02_activity_inverse.rq` | prov:wasGeneratedBy | `02_input_activity_inverse.ttl` | `02_expected_activity_inverse.ttl` |
| 02 | `02_activity_inverse.rq` | prov:generated aus prov:wasGeneratedBy | `02_input_activity_inverse__from_inverse.ttl` | `02_expected_activity_inverse__from_inverse.ttl` |
| 03 | `03_update_entity_link.rq` | ould:hasUpdatableEntity | `03_input_update_entity_link.ttl` | `03_expected_update_entity_link.ttl` |
| 04 | `04_successor.rq` | ould:hasSuccessor | `04_input_successor.ttl` | `04_expected_successor.ttl` |
| 05 | `05_predecessor.rq` | ould:hasPredecessor | `05_input_predecessor.ttl` | `05_expected_predecessor.ttl` |






---

## 3. Vorgehensweise

1. Graph aus der jeweiligen Input-TTL laden.
2. CONSTRUCT-Query aus der jeweiligen .rq-Datei ausführen.
3. Ergebnis-Graph mit der jeweiligen Expected-TTL vergleichen (Kriterium: Graph-Isomorphie).
4. Bei vollständiger Sequenz: die fünf Queries in der CMA-Reihenfolge auf dem wachsenden Graph ausführen.

---

## 4. Reproduktion

Jede SPARQL-1.1-Engine kann die Queries ausführen (z. B. Apache Jena ARQ, rdflib, Blazegraph).

**CONSTRUCT-Nachweis:**
```powershell
python _runner/validate.py
```
(verwendet nur rdflib + .rq, kein OULD-Python-Modul)

**Vollständige Validierung:** `_runner/validate.py` (CONSTRUCT + SHACL + Fehlerfall). Die Pfade beziehen sich auf das OULD-Veröffentlichungspaket:

- `SPARQL/construct/`
- `ABOX/construct_verification/`

---

## 5. Veröffentlichung

Folgende Artefakte gehören zur OULD-Veröffentlichung:

- TBox, SHACL-Shapes
- ABox-Beispiele (series, construct_verification)
- CONSTRUCT-Queries (01–05)
- Diese Nachweisdokumentation
