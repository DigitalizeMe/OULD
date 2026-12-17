## Abschnitt 3: Object Properties

Für jede Property: Domain, Range, Inverse/Subproperty, Kurznotiz.

- ould:hasUpdate — D: `ould:UpdatableEntity`; R: `ould:Update`; Inv: `ould:hasUpdatableEntity`.
- ould:hasUpdatableEntity — D: `ould:Update`; R: `ould:UpdatableEntity`; Inv: `ould:hasUpdate`.
- ould:hasUpdateChain — D: `ould:UpdatableEntity`; R: `ould:UpdateChain`.
- ould:hasUpdateChainElement — D: `ould:UpdateChain`; R: `ould:Update`; Inv: `ould:isUpdateChainElementOf`; ⊑ `prov:hadMember`.
- ould:isUpdateChainElementOf — D: `ould:Update`; R: `ould:UpdateChain`; Inv: `ould:hasUpdateChainElement`.
- ould:hasPredecessor — D/R: `ould:Update`; Inv: `ould:hasSuccessor`; direkte Kette, nicht transitiv (Pfad `ould:hasPredecessor+` bzw. Reasoner über `ould:hasPredecessorTransitive`).
- ould:hasSuccessor — D/R: `ould:Update`; Inv: `ould:hasPredecessor`; direkte Kette, nicht transitiv (Pfad `ould:hasSuccessor+` bzw. Reasoner über `ould:hasSuccessorTransitive`).
- ould:hasPredecessorTransitive — `owl:ObjectProperty`, `owl:TransitiveProperty`; D/R: `ould:Update`; Inv: `ould:hasSuccessorTransitive`; Superproperty von `ould:hasPredecessor` (Reasoner-Transitivität).
- ould:hasSuccessorTransitive — `owl:ObjectProperty`, `owl:TransitiveProperty`; D/R: `ould:Update`; Inv: `ould:hasPredecessorTransitive`; Superproperty von `ould:hasSuccessor`.
- ould:hasChild — D/R: `ould:UpdatableEntity`; Inv: `ould:hasParent`; ⊑ `dct:hasPart`.
- ould:hasParent — D/R: `ould:UpdatableEntity`; Inv: `ould:hasChild`; ⊑ `dct:isPartOf`.
- ould:contains — D: `ould:Container`; R: `ould:UpdatableEntity`; Inv: `ould:isContainedIn`; ⊑ `prov:hadMember`.
- ould:isContainedIn — D: `ould:UpdatableEntity`; R: `ould:Container`; Inv: `ould:contains`.
- ould:hasChronologyEntry — D: `ould:UpdatableEntity`; R: `time:TemporalEntity`; Inv: `ould:isChronologyEntryOf`.
- ould:isChronologyEntryOf — D: `time:TemporalEntity`; R: `ould:UpdatableEntity`; Inv: `ould:hasChronologyEntry`.
- ould:hasLinkedData — D: `ould:UpdatableEntity`; R: `ould:LinkedData`; ⊑ `dct:relation`.
- ould:hasUpdatedEvent — D: `ould:UpdateActivity`; R: `time:TemporalEntity`; Inv: `ould:isUpdated`. Verweist die Aktivität auf den Instant (oder die Phase), auf den sich der dokumentierte Bauwerkszustand bezieht, oder auf eine korrigierte Zeitentität. Die Bauwerkszeit liegt am Instant (`ocp:hasActualTime` oder `ocp:hasEstimatedTime`). Die Updatezeit ist `time:inXSDDateTime` am `ould:Update`.
- ould:isUpdated — D: `time:TemporalEntity`; R: `ould:UpdateActivity`; Inv: `ould:hasUpdatedEvent`.
- ould:replacesUpdate — D: `ould:UpdateReplacementActivity`; R: `ould:Update`.
- ould:hasAffectedLinkedData — D: `ould:UpdateActivity`; R: `ould:LinkedData`; Inv: `ould:isAffectedLinkedDataOf`; SHACL: maxCount 1.
- ould:isAffectedLinkedDataOf — D: `ould:LinkedData`; R: `ould:UpdateActivity`; Inv: `ould:hasAffectedLinkedData`.

Hinweise
- Sequenzregeln werden via SHACL auf Zeitordnung geprüft (Predecessor < Successor).
- `replacesUpdate`: Violation — ersetzte Updates dürfen keinen Successor haben, außer dem neuen Update, das dieselbe Replacement-Activity via `prov:generated` oder `prov:wasGeneratedBy` erzeugt.
- Hashkette: `ould:hasPreviousHash` und `ould:hasNewHash` (Datatype Properties, Abschnitt 4) liegen an der Aktivität, `ould:hasHash` an der Entität.

