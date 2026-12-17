# OULD publication – validation result

**Date:** 2026-10-31
**Script:** `_runner/validate.py` (CONSTRUCT 01, 02, 03, 04, 05 + SHACL)
**Full run:** exit code 0. Result digest `b58bcb8c89aefb486db397f787524f929be94ddcf4c3440e431650fc1d8f61a7`. Date 2026-10-31T11:03:57+00:00. Duration 1771.8 s. Jobs 3. Python 3.12.3. The full run used no `--only`. OULD SHACL is 37/37, queries on S12 are 12/12, CONSTRUCT is 6/6 and the order check is 5 files and 5 steps. The certificate records python _runner/validate.py. That run printed this digest.

The ABoxes under `series/` are stored as deltas (`series/deltas/`); S12 remains as the full file. Each delta keeps the OCP-style `Goal` / `Demonstrates` header. The **validation graph** is **S12** (`OULD_OCCP_S12_Inverses_DataLocation.ttl`). Episodes **S05–S07** are staged as follows: S05 estimated review ends only (no linked data / replacement); S06 linked data; S07 replacement of the last Update of a chain and a single final offline path for drawing v3. Chains stay linear. Branches and merges are not modelled, Git versions alternative states. Integrity is the hash chain. Versioning stays with Git (DEC-2026-56).

## How to run

From the tree root:

```powershell
python _runner/validate.py
```

## Results (last run)

### 1. CONSTRUCT verification [OK]

- 6/6 pass. Five cases are the five query files `01_hierarchical`, `02_activity_inverse`, `03_update_entity_link`, `04_successor` and `05_predecessor`. The sixth case is `02_input_activity_inverse__from_inverse.ttl` (`prov:generated` from `prov:wasGeneratedBy`).
- The order suite is separate. It has 5 files and 5 steps.

### 2. S12 (final stage) – CONSTRUCT 01, 02, 03, 04, 05 + SHACL

- **CONSTRUCT:** five queries on S12. The count is the graph growth, not a stored certificate. The previous note (678 raw, 694 after, 16 inferred) described the earlier S12 file before the commit triples were removed.
- **SHACL:** `conforms = true` [OK]. 0 violations. 23 expected warnings (`b` empty), listed in `expected_validation.csv`.
- Loaded envelope `OCP+OCCP+OULD`.

### 3. Failcase `OULD_Fail_UpdateWithoutTimestamp` [OK]

- **Expected:** `conforms = false` (`UpdateEventShape`: missing timestamp)  
- **Observed:** `conforms = false` [OK]

## SPARQL reference check

Suite `OULD_queries` of the PUBLICATION runner (`python _runner/validate.py`). Reference bindings: `expected_results/*.json`.
