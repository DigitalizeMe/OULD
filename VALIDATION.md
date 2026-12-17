# OULD — validation certificate

**Certificate date:** 2026-12-15

## Command

From the suite root that contains the packages OCP, OCCP, OULD, AMO and cMod:

```text
python _runner/validate.py
```

**Observed exit code of the full run:** 0. Ergebnis-Digest `b8be3545257a2ff6e23b6d63e436fb684602d606bb2504e4902f268e72d78e85`.

Run date 2026-12-15T20:50:10+00:00. Duration 2603.9 s. Jobs 3. The full run used no `--only` and also covers AMO, OCP, OCCP, CMA and the alignment term check. The OULD suites in that run are OK. CONSTRUCT verification has 6 cases. Five of them are the five query files. The sixth case is `02_input_activity_inverse__from_inverse.ttl`. The order suite has 5 files and 5 steps. SHACL is 37/37. SPARQL series on S12 is 12/12. The certificate records python _runner/validate.py. That run printed this digest.

## Environment

| Field | Value |
|-------|-------|
| Python | 3.12.3 |
| rdflib | 7.6.0 |
| pyshacl | 0.40.2 |
| owlrl | 7.6.2 |
| Lock file | `_runner/requirements_lock.txt` |

## Results (OULD checks; the full run used no `--only`)

| Check | Expected | Observed in the full run |
|-------|----------|----------|
| SHACL series and failcases (suite `OULD`) | 37 jobs OK (12 series, 25 failcases) | 37/37 OK |
| CONSTRUCT verification (suite `OULD_construct`) | 6/6 OK | 6/6 OK |
| CONSTRUCT order (suite `OULD_order`) | every `.rq` in `SPARQL/construct/` listed in `OULD_CMA_STEMS` and vice versa | OK (5 files, 5 steps) |
| SPARQL series on S12 (suite `OULD_queries`) | all against `ABOX/expected_results/` | 12/12 OK |

## SHACL engine note

**Reference implementation:** pyshacl with `inference=rdfs` and `advanced=True`. GraphDB SHACL may diverge on `sh:sparql` constraints.

## Runner disclaimer

The PUBLICATION runner is provided **as is**; run at your own risk.
