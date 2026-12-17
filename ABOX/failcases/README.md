# Failcase-Dateien

| Datei | Erwartung | Erwartete Meldungen |
|---|---|---|
| `OULD_Fail_ActivityNotExactlyOneUpdate.ttl` | ungueltig | ould:UpdateActivityShape@ex:card_two | ould:UpdateActivityShape@ex:card_zero |
| `OULD_Fail_AffectedFileMissesGeneratedUpdate.ttl` | ungueltig | ould:UpdateActivityShape@ex:s03_act | W:ould:UpdateWithoutAnchorShape@ex:s03_ok_u1 | W:ould:UpdateWithoutAnchorShape@ex:s03_ok_u2 | W:ould:UpdateWithoutAnchorShape@ex:s03_u1 | W:ould:UpdateWithoutAnchorShape@ex:s03_u2 | W:ould:UpdateWithoutAnchorShape@ex:s03_u_other |
| `OULD_Fail_DerivedFileBeforeSource.ttl` | gueltig | W:ould:DerivedFileBeforeSourceShape@ex:df_der |
| `OULD_Fail_EntryAndActivityTimeFormat.ttl` | ungueltig | ould:EntryAndActivityTimeFormatShape@ex:tf_entry | ould:EntryAndActivityTimeFormatShape@ex:tf_start | ould:EntryAndActivityTimeFormatShape@ex:tf_end | W:ould:UpdateWithoutAnchorShape@ex:tf_end_u | W:ould:UpdateWithoutAnchorShape@ex:tf_entry | W:ould:UpdateWithoutAnchorShape@ex:tf_ok_u | W:ould:UpdateWithoutAnchorShape@ex:tf_start_u |
| `OULD_Fail_FileOrderWithoutBackEdge.ttl` | gueltig | W:ould:UpdateWithoutAnchorShape@ex:s08_u1 | W:ould:UpdateWithoutAnchorShape@ex:s08_u2 |
| `OULD_Fail_HashChainGap.ttl` | gueltig | W:ould:HashChainGapWarning@ex:gap_act2 |
| `OULD_Fail_ReplacementWithoutPredecessor.ttl` | ungueltig | ould:UpdateReplacementActivityShape@ex:s04_repl | W:ould:UpdateWithoutAnchorShape@ex:s04_new | W:ould:UpdateWithoutAnchorShape@ex:s04_old |
| `OULD_Fail_SuccessorClosedChain.ttl` | ungueltig | ould:UpdateChainExactlyOneRootShape@ex:cc_chain | ould:UpdateEventShape@ex:cc_a | ould:UpdateSuccessorClosedChainShape@ex:cc_a | ould:UpdateSuccessorClosedChainShape@ex:cc_b | ould:UpdateSuccessorClosedChainShape@ex:cc_c | W:ould:UpdateWithoutAnchorShape@ex:cc_a | W:ould:UpdateWithoutAnchorShape@ex:cc_b | W:ould:UpdateWithoutAnchorShape@ex:cc_c |
| `OULD_Fail_SuccessorSelfLoop.ttl` | ungueltig | ould:UpdateSuccessorClosedChainShape@ex:loop_u | W:ould:UpdateWithoutAnchorShape@ex:loop_u |
| `OULD_Fail_TwoCurrentHashes.ttl` | ungueltig | ould:UpdatableEntityShape@ex:two_entity |
| `OULD_Fail_UpdateChainBranch.ttl` | ungueltig | ould:UpdateChainBranchShape@ex:br_left | W:ould:UpdateWithoutAnchorShape@ex:br_left | W:ould:UpdateWithoutAnchorShape@ex:br_ok_next | W:ould:UpdateWithoutAnchorShape@ex:br_ok_root | W:ould:UpdateWithoutAnchorShape@ex:br_right | W:ould:UpdateWithoutAnchorShape@ex:br_root |
| `OULD_Fail_UpdateOutsideResolvedPhase.ttl` | gueltig | W:ould:UpdateOutsidePhaseIntervalWarningShape@ex:OutU |
| `OULD_Fail_UpdateTimeNotIncreasing.ttl` | ungueltig | ould:UpdateEventShape@ex:fail_u2 | W:ould:UpdateWithoutAnchorShape@ex:fail_u1 | W:ould:UpdateWithoutAnchorShape@ex:fail_u2 |
| `OULD_Fail_UpdateTimeWithoutZone.ttl` | ungueltig | osh:TimeFormatShape@ex:fail_tz_u1 | W:ould:UpdateWithoutAnchorShape@ex:fail_tz_u0 | W:ould:UpdateWithoutAnchorShape@ex:fail_tz_u1 |
| `OULD_Fail_UpdateWithoutAnchor.ttl` | gueltig | W:ould:UpdateWithoutAnchorShape@ex:s02_none_u |
| `OULD_Fail_UpdateWithoutTimestamp.ttl` | ungueltig | ould:UpdateEventShape@ex:fail_update | W:ould:UpdateWithoutAnchorShape@ex:fail_update |
| `OULD_Pass_ActivityExactlyOneUpdate.ttl` | gueltig | keine |
| `OULD_Pass_ActivityOnlyWasGeneratedBy.ttl` | gueltig | keine |
| `OULD_Pass_AffectedFileOnOneOfSeveralUpdates.ttl` | gueltig | W:ould:UpdateWithoutAnchorShape@ex:s03p_u1 | W:ould:UpdateWithoutAnchorShape@ex:s03p_u2 |
| `OULD_Pass_DerivedFileNotBeforeSource.ttl` | gueltig | keine |
| `OULD_Pass_FileOrderWithoutBackEdge.ttl` | gueltig | W:ould:UpdateWithoutAnchorShape@ex:s08p_u1 | W:ould:UpdateWithoutAnchorShape@ex:s08p_u2 |
| `OULD_Pass_HashChain.ttl` | gueltig | keine |
| `OULD_Pass_ReplacementOnlyWasGeneratedBy.ttl` | gueltig | keine |
| `OULD_Pass_ReplacementWithPredecessor.ttl` | gueltig | W:ould:UpdateWithoutAnchorShape@ex:s04p_new | W:ould:UpdateWithoutAnchorShape@ex:s04p_old |
| `OULD_Pass_SameHashTwoEntities.ttl` | gueltig | keine |
