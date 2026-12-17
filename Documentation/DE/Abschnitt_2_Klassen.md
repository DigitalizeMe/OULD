## Abschnitt 2: Klassen

Kurzüberblick je Klasse gemäß `TBOX/OULD_TBOX.ttl`.

### ould:UpdatableEntity (⊑ prov:Entity)
- Zweck: Änderbares logisches Ding (z. B. IFC-Modell/-Komponente, Datei).
- Wichtige Relationen: `hasUpdateChain`, `hasUpdate`, `hasHash`, `hasIFCModelID`, `hasLinkedData`, `hasChronologyEntry`.
- SHACL: `hasLinkedData`, falls zugewiesen, muss auf `ould:LinkedData`-Individuen zeigen.

### ould:LinkedData (⊑ ould:UpdatableEntity)
- Zweck: Versionierbares externes Datenobjekt (z. B. PDF/URL).
- Datenorte: `hasOnlineData` (anyURI), `hasOfflineData` (string).
- SHACL: Mindestens ein Ort muss angegeben sein; genau ein `hasChronologyEntry` zum einführenden `ould:Update`.
- SHACL (Empfehlung/Warning): `prov:generatedAtTime` sollte angegeben werden, um den konkreten File-Snapshot zeitlich zu verankern.
- SHACL (Violations): Falls `prov:generatedAtTime` angegeben ist, darf der Wert nicht später sein als der `time:inXSDDateTime`-Zeitstempel des einführenden Updates.
- Hinweis. Die Dateireihenfolge entlang der Updatekette ist vorwärts und rückwärts nicht gefordert. `DerivedFileBeforeSourceShape` (Warning) vergleicht die Registrierzeit einer abgeleiteten Datei mit ihrer Quelle.

### ould:Update (⊑ prov:Entity ∧ time:Instant)
- Zweck: Atomarer Update-Knoten mit zwei Zeiten. Die Registrierzeit `time:inXSDDateTime` ist Pflicht. Dazu kommt mindestens eine Bauwerkszeit, bestätigt über `ocp:hasActualTime` oder geschätzt über `ocp:hasEstimatedTime`.
- Relationen: `prov:wasGeneratedBy` (UpdateActivity), `isUpdateChainElementOf`, `hasPredecessor/hasSuccessor`.
- OWL-Inferenz: Die Ontologie definiert `ould:Update` als Subklasse von `time:Instant`, sodass ein Reasoner `rdf:type time:Instant` inferiert. Ohne OWL-Reasoning kann `time:Instant` explizit zugewiesen werden; SHACL erfordert diese Assertion nicht.
- SHACL (Violations): genau ein `time:inXSDDateTime`; genau eine Aktivität/Chain/Entity; mindestens ein Building-Chronologie-Timestamp (`ocp:hasActualTime` oder `ocp:hasEstimatedTime`); Predecessor < this; keine Selbst-Zyklen; `ould:UpdateSuccessorClosedChainShape` verbietet geschlossene Ketten entlang `ould:hasSuccessor` (Selbstschleife und längere Zyklen).
- SHACL (Warnings): Predecessor sollte zur selben UpdateChain gehören; Predecessor sollte dieselbe UpdatableEntity referenzieren.

### ould:UpdateActivity (⊑ prov:Activity)
- Zweck: Führt Änderungen aus; erzeugt Updates; trägt Deltas (`hasPreviousHash/NewHash`, `hasPreviousIFCModelID/NewIFCModelID`, Location-Deltas).
- SHACL: Wenn „previous" gesetzt, muss „new" gesetzt und verschieden sein. `hasAffectedLinkedData` maximal einmal (zeigt auf betroffene LinkedData). Bei Location-Deltas muss `hasAffectedLinkedData` gesetzt sein; die betroffene LinkedData muss via `hasChronologyEntry` auf ein von dieser Activity generiertes Update verweisen.
- SHACL (Warning): `hasAffectedLinkedData` sollte auch via `hasLinkedData` im Inventar der gleichen UpdatableEntity erscheinen (außer die LinkedData ist selbst das UpdatableEntity).

### ould:UpdateReplacementActivity (⊑ ould:UpdateActivity)
- Zweck: Ersetzt das letzte Update einer Kette und erzeugt das neue Update. Die Kette bleibt linear. Zweige und Merges gibt es nicht. Alternative Stände versioniert Git.
- SHACL: `replacesUpdate` genau einmal; Nachfolger-Prüfung auch über `prov:wasGeneratedBy`.
- SHACL (Violation): Das ersetzte Update darf keinen Nachfolger haben außer dem neuen Update, das diese Activity über `prov:generated` erzeugt.

### ould:UpdateChain (⊑ prov:Collection; disjointWith ould:UpdatableEntity)
- Zweck: Sammlung von `ould:Update`-Events zu einer UpdatableEntity.
- SHACL: Mindestens ein Element via `hasUpdateChainElement` (minCount 1); nur `ould:Update`-Mitglieder.

### ould:Container (⊑ ould:UpdatableEntity ∧ prov:Collection)
- Zweck: Container/Gruppe von UpdatableEntities (z. B. Site/Projekt/Repo).
- Relationen: `contains`/`isContainedIn`.
- Die Container-Version ist ein Git-Commit des Dateibaums, kein OULD-Term (DEC-2026-56).
