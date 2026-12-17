## Section 6: Application Examples and Best Practices

Runnable and narrative example graphs are collected under [ABOX/](../../ABOX/).

### Example 1: Linked Data on Entities (S06)
- Idea: `ould:LinkedData` with offline/online location; an update activity creates an update and links to an OCCP instant.

```turtle
ex:floor a ould:UpdatableEntity ;
  ould:hasLinkedData ex:floor_material_pdf ;
  ould:hasUpdate ex:ue_floor_ld_2025_01_08 .
ex:floor_material_pdf a ould:LinkedData ;
  ould:hasOfflineData "C:/linked/floor/Material_Info.pdf" .
ex:ue_floor_ld_2025_01_08 a ould:Update , time:Instant ;
  ould:hasUpdatableEntity ex:floor ;
  time:inXSDDateTime "2025-01-08T09:30:00Z"^^xsd:dateTime ;
  prov:wasGeneratedBy ex:ua_floor_ld_2025_01_08 .
```

### Example 2: Replacement (S07)
- `ould:UpdateReplacementActivity` replaces exactly one Update. It must be the last Update of the chain. SHACL checks this as a violation.
- The new Update follows the replaced one via `ould:hasPredecessor`. The chain stays linear.
- OULD does not model branches or merges. Git versions alternative states.

```turtle
ex:ua_floor_ld_replace_2025_01_12 a ould:UpdateReplacementActivity ;
  ould:replacesUpdate ex:ue_floor_ld_2025_01_08 ;
  prov:generated ex:ue_floor_ld_2025_01_12 .
```

### Example 3: Hash chain (S11)
- `ould:hasPreviousHash` and `ould:hasNewHash` sit on the `ould:UpdateActivity`.
- `ould:hasHash` sits on the `ould:UpdatableEntity`.
- `ould:HashChainGapWarning` reports when `hasPreviousHash` is not the `hasNewHash` of the predecessor update's activity. Versioning stays with Git (DEC-2026-56).

```turtle
ex:ua_floor_ifcid_change_2025_01_20 a ould:UpdateActivity ;
  ould:hasPreviousHash "h_floor_v2_1" ;
  ould:hasNewHash "h_floor_v2_2" ;
  prov:generated ex:ue_floor_ifcid_change_2025_01_20 .
ex:IFC_Architecture_parsed ould:hasHash "h_IFC_Architecture_v3" .
```

### CONSTRUCT enrichment (optional)
Before SHACL validation, run the CONSTRUCT queries (`SPARQL/construct/`) to infer inverses (`hasSuccessor` / `hasPredecessor`, `hasChild` / `hasParent`), `prov:wasGeneratedBy`, and `hasUpdatableEntity`. Order: 01, 02, 03, 04, 05. Verification: `Documentation/EN/CONSTRUCT_Verification.md` and `ABOX/construct_verification/`. The pair `contains` / `isContainedIn` is asserted in the ABoxes.

### Best Practices
- Keep chains clean: only `ould:Update` as chain members; maintain predecessor/successor paths correctly.
- Model deltas consistently: whenever a “previous” value is present, always provide the corresponding “new” value (hash, IFC ID).
- Validate temporal order: run SHACL (predecessor < successor; no self-cycles).
- Hash chain: set previous and new together; set `hasHash` on the entity; gaps are `HashChainGapWarning`. Versioning stays with Git.
- Chronology bridge: use `hasChronologyEntry` to connect OCP/OCCP temporal entities with updates/activities.
- An update with only an estimated building time is valid. In the mode building it does not appear, because this mode reads only confirmed times. In the mode either it appears with its estimated time.


