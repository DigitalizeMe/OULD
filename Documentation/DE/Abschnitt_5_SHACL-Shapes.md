## Abschnitt 5: SHACL-Shapes

Die Datei enthält **22** NodeShapes. Dieser Abschnitt führt das vollständige Inventar in der Reihenfolge der TTL-Datei. Ausführliche Erläuterungen stehen bei den Shapes, für die bereits narrative Texte vorlagen.

### Inventar

| Shape | Ziel | Severity | SPARQL | Meldung (gekürzt) |
|---|---|---|---|---|
| `ould:UpdateEventShape` | ould:Update | Violation | ja | Update events must be time instants with exactly one CMA chronology timestamp, exactly one generating activity, exactly one chain membership |
| `ould:UpdateActivityShape` | ould:UpdateActivity | Violation | ja | Update activity must generate exactly one Update event; delta values must be internally consistent; LinkedData location deltas must identify |
| `ould:UpdateReplacementActivityShape` | ould:UpdateReplacementActivity | Violation | ja | Replacement activity must reference exactly one replaced Update event and generate exactly one Update event. |
| `ould:UpdateChainShape` | ould:UpdateChain | Violation | nein | UpdateChain must contain only Update events as members. |
| `ould:UpdatableEntityShape` | ould:UpdatableEntity | Violation | nein | UpdatableEntity holds current state and connects to chains, updates, and linked data inventory. |
| `ould:HashChainGapWarning` | ould:UpdateActivity | Warning | ja | Hash chain gap: hasPreviousHash {?prevHash} of this activity is not the hasNewHash {?earlierHash} of the activity that generated the predece |
| `ould:ContainerShape` | ould:Container | Violation | nein | Container contains only UpdatableEntities (collection membership). |
| `ould:LinkedDataShape` | ould:LinkedData | Violation | ja | LinkedData must provide at least one location, must be linked to exactly one introducing Update via ould:hasChronologyEntry, and should prov |
| `ould:DerivedFileBeforeSourceShape` | ould:LinkedData | Warning | ja | A LinkedData individual with prov:wasDerivedFrom must not have an earlier prov:generatedAtTime than its source. |
| `ould:UpdateChainBranchShape` | ould:Update | Violation | ja | Branched update chain. Two updates of the same UpdatableEntity share the predecessor. |
| `ould:UpdateSuccessorClosedChainShape` | ould:Update | Violation | ja | An Update must not participate in a closed chain along ould:hasSuccessor. This covers a self-loop and any longer closed chain. |
| `ould:PredecessorInOtherChainWarning` | ould:Update | Warning | ja | A predecessor Update should belong to the same UpdateChain as this Update. |
| `ould:PredecessorOfOtherEntityWarning` | ould:Update | Warning | ja | A predecessor Update should refer to the same UpdatableEntity as this Update. |
| `ould:AffectedLinkedDataNotInInventoryWarning` | ould:UpdateActivity | Warning | ja | Affected LinkedData should also be listed in the inventory of the same UpdatableEntity via ould:hasLinkedData, unless the affected LinkedDat |
| `ould:LinkedDataGeneratedAtTimeMissingWarning` | ould:LinkedData | Warning | ja | LinkedData should provide prov:generatedAtTime to anchor the concrete referenced file snapshot in file chronology. |
| `ould:EntryAndActivityTimeFormatShape` | targetSubjectsOf ould:entryTime, prov:startedAtTime, prov:endedAtTime | Violation | ja | Time literal {?value} must be xsd:dateTime in UTC with a trailing Z. |
| `ould:BuildingTimeNotAfterUpdateTimeShape` | ould:Update | Violation | ja | ocp:hasActualTime must not be later than time:inXSDDateTime on the same Update when both literals carry an explicit time zone. |
| `ould:UpdateChainExactlyOneRootShape` | ould:UpdateChain | Violation | ja | An UpdateChain has exactly one Update without ould:hasPredecessor. This chain has more than one. |
| `ould:PredecessorAnchorCarriesShape` | ould:Update | Warning | ja | When the direct predecessor carries an anchor, this Update should carry that same anchor. A predecessor without an anchor leaves this Update |
| `ould:UpdateAnchorMatchesEntityShape` | ould:Update | Violation | ja | When the UpdatableEntity has exactly one amo:hasSpatialScope and the Update carries an anchor, that anchor must be the entity anchor. |
| `ould:UpdateWithoutAnchorShape` | ould:Update | Warning | ja | An Update should carry an anchor when neither the Update nor its UpdatableEntity has amo:hasSpatialScope, and the entity is not an amo:Ancho |
| `ould:UpdateOutsidePhaseIntervalWarningShape` | ould:Update | Warning | ja | The building time {?bz} of this Update lies outside the interval of its phase {?phase} (begin {?beginLabel}, end {?endLabel}). |

### Einzeleinträge

### ould:UpdateEventShape (Ziel: ould:Update)
- **Severity**: Violation
- **Meldung**: Update events must be time instants with exactly one CMA chronology timestamp, exactly one generating activity, exactly one chain membership, exactly one target updatable entity, and at least one buil
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:UpdateActivityShape (Ziel: ould:UpdateActivity)
- **Severity**: Violation
- **Meldung**: Update activity must generate exactly one Update event; delta values must be internally consistent; LinkedData location deltas must identify exactly one affected LinkedData.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:UpdateReplacementActivityShape (Ziel: ould:UpdateReplacementActivity)
- **Severity**: Violation
- **Meldung**: Replacement activity must reference exactly one replaced Update event and generate exactly one Update event.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:UpdateChainShape (Ziel: ould:UpdateChain)
- **Severity**: Violation
- **Meldung**: UpdateChain must contain only Update events as members.
- **Mechanismus**: Property-Constraints ohne SPARQL (siehe TTL).

### ould:UpdatableEntityShape (Ziel: ould:UpdatableEntity)
- **Severity**: Violation
- **Meldung**: UpdatableEntity holds current state and connects to chains, updates, and linked data inventory.
- **Mechanismus**: Property-Constraints ohne SPARQL (siehe TTL).

### ould:HashChainGapWarning (Ziel: ould:UpdateActivity)
- **Severity**: Warning
- **Meldung**: Hash chain gap: hasPreviousHash {?prevHash} of this activity is not the hasNewHash {?earlierHash} of the activity that generated the predecessor update.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:ContainerShape (Ziel: ould:Container)
- **Severity**: Violation
- **Meldung**: Container contains only UpdatableEntities (collection membership).
- **Mechanismus**: Property-Constraints ohne SPARQL (siehe TTL).

### ould:LinkedDataShape (Ziel: ould:LinkedData)
- **Severity**: Violation
- **Meldung**: LinkedData must provide at least one location, must be linked to exactly one introducing Update via ould:hasChronologyEntry, and should provide prov:generatedAtTime for file chronology. File order alo
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:DerivedFileBeforeSourceShape (Ziel: ould:LinkedData)
- **Severity**: Warning
- **Meldung**: A LinkedData individual with prov:wasDerivedFrom must not have an earlier prov:generatedAtTime than its source.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:UpdateChainBranchShape (Ziel: ould:Update)
- **Severity**: Violation
- **Meldung**: Branched update chain. Two updates of the same UpdatableEntity share the predecessor.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:UpdateSuccessorClosedChainShape (Ziel: ould:Update)
- **Severity**: Violation
- **Meldung**: An Update must not participate in a closed chain along ould:hasSuccessor. This covers a self-loop and any longer closed chain.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:PredecessorInOtherChainWarning (Ziel: ould:Update)
- **Severity**: Warning
- **Meldung**: A predecessor Update should belong to the same UpdateChain as this Update.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:PredecessorOfOtherEntityWarning (Ziel: ould:Update)
- **Severity**: Warning
- **Meldung**: A predecessor Update should refer to the same UpdatableEntity as this Update.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:AffectedLinkedDataNotInInventoryWarning (Ziel: ould:UpdateActivity)
- **Severity**: Warning
- **Meldung**: Affected LinkedData should also be listed in the inventory of the same UpdatableEntity via ould:hasLinkedData, unless the affected LinkedData is itself the updated entity.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:LinkedDataGeneratedAtTimeMissingWarning (Ziel: ould:LinkedData)
- **Severity**: Warning
- **Meldung**: LinkedData should provide prov:generatedAtTime to anchor the concrete referenced file snapshot in file chronology.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:EntryAndActivityTimeFormatShape (Ziel: targetSubjectsOf ould:entryTime)
- **Severity**: Violation
- **Meldung**: Time literal {?value} must be xsd:dateTime in UTC with a trailing Z.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:BuildingTimeNotAfterUpdateTimeShape (Ziel: ould:Update)
- **Severity**: Violation
- **Meldung**: ocp:hasActualTime must not be later than time:inXSDDateTime on the same Update when both literals carry an explicit time zone.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:UpdateChainExactlyOneRootShape (Ziel: ould:UpdateChain)
- **Severity**: Violation
- **Meldung**: An UpdateChain has exactly one Update without ould:hasPredecessor. This chain has more than one. This chain has none.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:PredecessorAnchorCarriesShape (Ziel: ould:Update)
- **Severity**: Warning
- **Meldung**: When the direct predecessor carries an anchor, this Update should carry that same anchor. A predecessor without an anchor leaves this Update free.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:UpdateAnchorMatchesEntityShape (Ziel: ould:Update)
- **Severity**: Violation
- **Meldung**: When the UpdatableEntity has exactly one amo:hasSpatialScope and the Update carries an anchor, that anchor must be the entity anchor.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:UpdateWithoutAnchorShape (Ziel: ould:Update)
- **Severity**: Warning
- **Meldung**: An Update should carry an anchor when neither the Update nor its UpdatableEntity has amo:hasSpatialScope, and the entity is not an amo:Anchor. Anchors are not mandatory. The warning is reported only w
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### ould:UpdateOutsidePhaseIntervalWarningShape (Ziel: ould:Update)
- **Severity**: Warning
- **Meldung**: The building time {?bz} of this Update lies outside the interval of its phase {?phase} (begin {?beginLabel}, end {?endLabel}).
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).








