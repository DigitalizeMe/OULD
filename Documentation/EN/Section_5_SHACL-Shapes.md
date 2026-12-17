## Section 5: SHACL shapes

The TTL file defines **22** node shapes. This section lists the full inventory in TTL order. Narrative explanations are kept where they existed before.

### Inventory

| Shape | Target | Severity | SPARQL | Message (truncated) |
|---|---|---|---|---|
| `ould:UpdateEventShape` | ould:Update | Violation | yes | Update events must be time instants with exactly one CMA chronology timestamp, exactly one generating activity, exactly one chain membership |
| `ould:UpdateActivityShape` | ould:UpdateActivity | Violation | yes | Update activity must generate exactly one Update event; delta values must be internally consistent; LinkedData location deltas must identify |
| `ould:UpdateReplacementActivityShape` | ould:UpdateReplacementActivity | Violation | yes | Replacement activity must reference exactly one replaced Update event and generate exactly one Update event. |
| `ould:UpdateChainShape` | ould:UpdateChain | Violation | no | UpdateChain must contain only Update events as members. |
| `ould:UpdatableEntityShape` | ould:UpdatableEntity | Violation | no | UpdatableEntity holds current state and connects to chains, updates, and linked data inventory. |
| `ould:HashChainGapWarning` | ould:UpdateActivity | Warning | yes | Hash chain gap: hasPreviousHash {?prevHash} of this activity is not the hasNewHash {?earlierHash} of the activity that generated the predece |
| `ould:ContainerShape` | ould:Container | Violation | no | Container contains only UpdatableEntities (collection membership). |
| `ould:LinkedDataShape` | ould:LinkedData | Violation | yes | LinkedData must provide at least one location, must be linked to exactly one introducing Update via ould:hasChronologyEntry, and should prov |
| `ould:DerivedFileBeforeSourceShape` | ould:LinkedData | Warning | yes | A LinkedData individual with prov:wasDerivedFrom must not have an earlier prov:generatedAtTime than its source. |
| `ould:UpdateChainBranchShape` | ould:Update | Violation | yes | Branched update chain. Two updates of the same UpdatableEntity share the predecessor. |
| `ould:UpdateSuccessorClosedChainShape` | ould:Update | Violation | yes | An Update must not participate in a closed chain along ould:hasSuccessor. This covers a self-loop and any longer closed chain. |
| `ould:PredecessorInOtherChainWarning` | ould:Update | Warning | yes | A predecessor Update should belong to the same UpdateChain as this Update. |
| `ould:PredecessorOfOtherEntityWarning` | ould:Update | Warning | yes | A predecessor Update should refer to the same UpdatableEntity as this Update. |
| `ould:AffectedLinkedDataNotInInventoryWarning` | ould:UpdateActivity | Warning | yes | Affected LinkedData should also be listed in the inventory of the same UpdatableEntity via ould:hasLinkedData, unless the affected LinkedDat |
| `ould:LinkedDataGeneratedAtTimeMissingWarning` | ould:LinkedData | Warning | yes | LinkedData should provide prov:generatedAtTime to anchor the concrete referenced file snapshot in file chronology. |
| `ould:EntryAndActivityTimeFormatShape` | targetSubjectsOf ould:entryTime, prov:startedAtTime, prov:endedAtTime | Violation | yes | Time literal {?value} must be xsd:dateTime in UTC with a trailing Z. |
| `ould:BuildingTimeNotAfterUpdateTimeShape` | ould:Update | Violation | yes | ocp:hasActualTime must not be later than time:inXSDDateTime on the same Update when both literals carry an explicit time zone. |
| `ould:UpdateChainExactlyOneRootShape` | ould:UpdateChain | Violation | yes | An UpdateChain has exactly one Update without ould:hasPredecessor. This chain has more than one. |
| `ould:PredecessorAnchorCarriesShape` | ould:Update | Warning | yes | When the direct predecessor carries an anchor, this Update should carry that same anchor. A predecessor without an anchor leaves this Update |
| `ould:UpdateAnchorMatchesEntityShape` | ould:Update | Violation | yes | When the UpdatableEntity has exactly one amo:hasSpatialScope and the Update carries an anchor, that anchor must be the entity anchor. |
| `ould:UpdateWithoutAnchorShape` | ould:Update | Warning | yes | An Update should carry an anchor when neither the Update nor its UpdatableEntity has amo:hasSpatialScope, and the entity is not an amo:Ancho |
| `ould:UpdateOutsidePhaseIntervalWarningShape` | ould:Update | Warning | yes | The building time {?bz} of this Update lies outside the interval of its phase {?phase} (begin {?beginLabel}, end {?endLabel}). |

### Individual entries

### ould:UpdateEventShape (target: ould:Update)
- **Severity**: Violation
- **Message**: Update events must be time instants with exactly one CMA chronology timestamp, exactly one generating activity, exactly one chain membership, exactly one target updatable entity, and at least one buil
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:UpdateActivityShape (target: ould:UpdateActivity)
- **Severity**: Violation
- **Message**: Update activity must generate exactly one Update event; delta values must be internally consistent; LinkedData location deltas must identify exactly one affected LinkedData.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:UpdateReplacementActivityShape (target: ould:UpdateReplacementActivity)
- **Severity**: Violation
- **Message**: Replacement activity must reference exactly one replaced Update event and generate exactly one Update event.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:UpdateChainShape (target: ould:UpdateChain)
- **Severity**: Violation
- **Message**: UpdateChain must contain only Update events as members.
- **Mechanism**: property constraints without SPARQL (see TTL).

### ould:UpdatableEntityShape (target: ould:UpdatableEntity)
- **Severity**: Violation
- **Message**: UpdatableEntity holds current state and connects to chains, updates, and linked data inventory.
- **Mechanism**: property constraints without SPARQL (see TTL).

### ould:HashChainGapWarning (target: ould:UpdateActivity)
- **Severity**: Warning
- **Message**: Hash chain gap: hasPreviousHash {?prevHash} of this activity is not the hasNewHash {?earlierHash} of the activity that generated the predecessor update.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:ContainerShape (target: ould:Container)
- **Severity**: Violation
- **Message**: Container contains only UpdatableEntities (collection membership).
- **Mechanism**: property constraints without SPARQL (see TTL).

### ould:LinkedDataShape (target: ould:LinkedData)
- **Severity**: Violation
- **Message**: LinkedData must provide at least one location, must be linked to exactly one introducing Update via ould:hasChronologyEntry, and should provide prov:generatedAtTime for file chronology. File order alo
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:DerivedFileBeforeSourceShape (target: ould:LinkedData)
- **Severity**: Warning
- **Message**: A LinkedData individual with prov:wasDerivedFrom must not have an earlier prov:generatedAtTime than its source.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:UpdateChainBranchShape (target: ould:Update)
- **Severity**: Violation
- **Message**: Branched update chain. Two updates of the same UpdatableEntity share the predecessor.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:UpdateSuccessorClosedChainShape (target: ould:Update)
- **Severity**: Violation
- **Message**: An Update must not participate in a closed chain along ould:hasSuccessor. This covers a self-loop and any longer closed chain.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:PredecessorInOtherChainWarning (target: ould:Update)
- **Severity**: Warning
- **Message**: A predecessor Update should belong to the same UpdateChain as this Update.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:PredecessorOfOtherEntityWarning (target: ould:Update)
- **Severity**: Warning
- **Message**: A predecessor Update should refer to the same UpdatableEntity as this Update.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:AffectedLinkedDataNotInInventoryWarning (target: ould:UpdateActivity)
- **Severity**: Warning
- **Message**: Affected LinkedData should also be listed in the inventory of the same UpdatableEntity via ould:hasLinkedData, unless the affected LinkedData is itself the updated entity.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:LinkedDataGeneratedAtTimeMissingWarning (target: ould:LinkedData)
- **Severity**: Warning
- **Message**: LinkedData should provide prov:generatedAtTime to anchor the concrete referenced file snapshot in file chronology.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:EntryAndActivityTimeFormatShape (target: targetSubjectsOf ould:entryTime)
- **Severity**: Violation
- **Message**: Time literal {?value} must be xsd:dateTime in UTC with a trailing Z.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:BuildingTimeNotAfterUpdateTimeShape (target: ould:Update)
- **Severity**: Violation
- **Message**: ocp:hasActualTime must not be later than time:inXSDDateTime on the same Update when both literals carry an explicit time zone.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:UpdateChainExactlyOneRootShape (target: ould:UpdateChain)
- **Severity**: Violation
- **Message**: An UpdateChain has exactly one Update without ould:hasPredecessor. This chain has more than one. This chain has none.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:PredecessorAnchorCarriesShape (target: ould:Update)
- **Severity**: Warning
- **Message**: When the direct predecessor carries an anchor, this Update should carry that same anchor. A predecessor without an anchor leaves this Update free.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:UpdateAnchorMatchesEntityShape (target: ould:Update)
- **Severity**: Violation
- **Message**: When the UpdatableEntity has exactly one amo:hasSpatialScope and the Update carries an anchor, that anchor must be the entity anchor.
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:UpdateWithoutAnchorShape (target: ould:Update)
- **Severity**: Warning
- **Message**: An Update should carry an anchor when neither the Update nor its UpdatableEntity has amo:hasSpatialScope, and the entity is not an amo:Anchor. Anchors are not mandatory. The warning is reported only w
- **Mechanism**: contains `sh:sparql` (see TTL).

### ould:UpdateOutsidePhaseIntervalWarningShape (target: ould:Update)
- **Severity**: Warning
- **Message**: The building time {?bz} of this Update lies outside the interval of its phase {?phase} (begin {?beginLabel}, end {?endLabel}).
- **Mechanism**: contains `sh:sparql` (see TTL).








