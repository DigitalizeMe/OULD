## Abschnitt 6: Anwendungsbeispiele und Best Practices

Ausführbare und erzählende Beispielgraphen liegen unter [ABOX/](../../ABOX/).

### Beispiel 1: Linked Data an Entitäten (S06)
- Idee: `ould:LinkedData` mit Offline-/Online-Ort; UpdateActivity erzeugt Update und verknüpft OCCP-Instant.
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

### Beispiel 2: Replacement (S07)
- `ould:UpdateReplacementActivity` ersetzt genau ein Update. Es muss das letzte Update der Kette sein. SHACL prüft das als Violation.
- Das neue Update folgt dem ersetzten über `ould:hasPredecessor`. Die Kette bleibt linear.
- Zweige und Merges bildet OULD nicht ab. Alternative Stände versioniert Git.
```turtle
ex:ua_floor_ld_replace_2025_01_12 a ould:UpdateReplacementActivity ;
  ould:replacesUpdate ex:ue_floor_ld_2025_01_08 ;
  prov:generated ex:ue_floor_ld_2025_01_12 .
```

### Beispiel 3: Hashkette (S11)
- `ould:hasPreviousHash` und `ould:hasNewHash` liegen an der `ould:UpdateActivity`.
- `ould:hasHash` liegt an der `ould:UpdatableEntity`.
- Eine Lücke meldet `ould:HashChainGapWarning`. Die Versionierung bleibt bei Git (DEC-2026-56).
```turtle
ex:ua_floor_ifcid_change_2025_01_20 a ould:UpdateActivity ;
  ould:hasPreviousHash "h_floor_v2_1" ;
  ould:hasNewHash "h_floor_v2_2" ;
  prov:generated ex:ue_floor_ifcid_change_2025_01_20 .
ex:IFC_Architecture_parsed ould:hasHash "h_IFC_Architecture_v3" .
```

### CONSTRUCT-Anreicherung (optional)
Vor der SHACL-Validierung können die CONSTRUCT-Queries (`SPARQL/construct/`) ausgeführt werden, um Inverse (`hasSuccessor`/`hasPredecessor`, `hasChild`/`hasParent`), `prov:wasGeneratedBy` und `hasUpdatableEntity` zu inferieren. Reihenfolge: 01, 02, 03, 04, 05. Nachweis: `NACHWEIS_CONSTRUCT.md`. Die Gegenrichtung `contains`/`isContainedIn` steht in den ABoxen ausdrücklich.

### Best Practices
- Ketten sauber halten: nur `ould:Update` als Kettenglieder; Vorgänger-/Nachfolgerpfade korrekt pflegen.
- Deltas konsistent modellieren: Wenn „previous“ vorhanden ist, immer „new“ setzen (Hash, IFC-ID).
- Zeitordnung validieren: SHACL ausführen (Predecessor < Successor; keine Selbst-Zyklen).
- Hashkette: previous und new gemeinsam setzen; `hasHash` auf der Entität; Lücken meldet `HashChainGapWarning`. Versionierung bleibt bei Git.
- Brücke zur Chronologie: `hasChronologyEntry` nutzen, um OCP/OCCP-TemporalEntities mit Updates/Aktivitäten zu verbinden.
- Ein Update mit nur geschätzter Bauwerkszeit ist gültig. Im Modus building erscheint es nicht, weil dieser Modus nur bestätigte Zeiten liest. Im Modus either erscheint es mit seiner Schätzzeit.




