# OULD-Paketrunner

Prüft nur OULD. Keine CMA-Demonstratoren. Aufruf aus dem OULD-Ordner: `python run_ould_offline.py`.

## Was geprüft wird

| Stufe | Inhalt |
|---|---|
| CONSTRUCT `ould` | `SPARQL/construct/` in der Reihenfolge `OULD_CMA_STEMS` (01–05) |
| SHACL | `SHACL/OULD_SHACL-Shapes.ttl` plus OCP, OCCP, AMO wo Terme vorkommen |
| SELECT | 12 Queries `SPARQL/series/S01`–`S12` gegen `ABOX/expected_results/` |
| CONSTRUCT-Nachweis | `ABOX/construct_verification/` |
| Reihenfolge | `OULD_order` |

Es gibt keinen Ordner `ABOX/examples`. Die Serie OULD_OCCP (12 Stufen) und die Failcases sind die ABoxen des Pakets.
