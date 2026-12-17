## Anhänge

### Glossar

Alphabetische Liste zentraler Begriffe aus der OULD-Ontologie.

- **ould:Container**: Klasse für gruppierende Entitäten (z. B. Site); enthält UpdatableEntities über `ould:contains`. Die Container-Version ist ein Git-Commit des Dateibaums, kein OULD-Term (DEC-2026-56).
- **ould:LinkedData**: Klasse für verlinkte Dateien im Sinne von Linked Data (vgl. Berners-Lee 2006: *Linked Data Design Issues*, W3C) – hier: IFC, PDF, GeoJSON; mit `ould:hasOnlineData` / `ould:hasOfflineData`.
- **Hashkette**: `ould:hasHash` an der UpdatableEntity, `ould:hasPreviousHash` und `ould:hasNewHash` an der UpdateActivity. Eine Lücke meldet `ould:HashChainGapWarning`. Die Versionierung bleibt bei Git (DEC-2026-56).
- **ould:Update**: Zeitpunkt einer Aktualisierung (Änderungsereignis); Subklasse von `time:Instant` und `prov:Entity`; erfordert Zeitstempel und generierende Activity.
- **ould:UpdateActivity**: Aktivität, die Updates erzeugt; trägt Deltas (Hash, IFC-ID).
- **ould:UpdateChain**: Kette von Updates pro UpdatableEntity; `ould:hasUpdateChainElement` verknüpft Updates.
- **ould:UpdateReplacementActivity**: Spezialisierung von UpdateActivity. Ersetzt über `ould:replacesUpdate` genau das letzte Update einer Kette. Die Nachfolger-Regel ist in SHACL eine Violation.
- **ould:UpdatableEntity**: Versionierbare Entität; hat UpdateChain, optional LinkedData und ChronologyEntry.
- **ould:hasChronologyEntry**: Brücke zu OCP/OCCP; verknüpft UpdatableEntity mit Phase/Instant.
- **ould:hasPredecessor / ould:hasSuccessor**: Sequenzielle Ordnung von Updates (inferiert durch CONSTRUCT).
- **ould:hasUpdateChainElement**: Verknüpft UpdateChain mit ihren Updates (explizit oder inferiert).

### Prefixe
- ould: `https://w3id.org/cmod/ould#`
- ocp Ontologie: `https://w3id.org/cmod/ocp` (Terms: `https://w3id.org/cmod/ocp#`)
- occp: `https://w3id.org/cmod/occp#`
- time: `http://www.w3.org/2006/time#`
- prov: `http://www.w3.org/ns/prov#`
- dct: `http://purl.org/dc/terms/`
- xsd: `http://www.w3.org/2001/XMLSchema#`

### Quellen & Dateien
- TBox: `TBOX/OULD_TBOX.ttl`
- SHACL: `SHACL/OULD_SHACL-Shapes.ttl`
- ABox-Beispiele: `ABOX/series/`
- CONSTRUCT-Queries: `SPARQL/construct/` (01_hierarchical.rq, 02_activity_inverse.rq, 03_update_entity_link.rq, 04_successor.rq, 05_predecessor.rq)
- Nachweisführung CONSTRUCT: `ABOX/construct_verification/`, `Documentation/DE/NACHWEIS_CONSTRUCT.md`

### CONSTRUCT-Anreicherung
Die CONSTRUCT-Queries inferieren implizite Tripel (Inverse und Entity-Links). Sie sind in der Reihenfolge 01, 02, 03, 04, 05 auszuführen. Details und Einzelnachweise: siehe `NACHWEIS_CONSTRUCT.md`.

### Referenzen

- **PROV-O / Provenance**
  - Lebo, T., Sahoo, S. & McGuinness, D. (2013). *PROV-O: The PROV Ontology*. W3C Recommendation.

- **OWL-Time / Zeitmodellierung**
  - Cox, S. & Little, C. (2022). *Time Ontology in OWL*. W3C Recommendation.

- **OCP/OCCP / cMod-Ökosystem**
  - OCCP-Paketdokumentation ([https://github.com/DigitalizeMe/OCCP/tree/main/Documentation/](https://github.com/DigitalizeMe/OCCP/tree/main/Documentation/)).

- **Im Veröffentlichungspaket**
  - `TBOX/OULD_TBOX.ttl` – TBox-Definition der OULD-Ontologie.
  - `SHACL/OULD_SHACL-Shapes.ttl` – SHACL-Validierungsregeln für OULD.
  - `ABOX/series/` – OULD-Beispiel-ABOXen (S01–S12).
  - `ABOX/expected_results/` – SPARQL-Referenzergebnisse (rdflib).
  - `ABOX/VALIDATION_RESULT.md` – Kurzprotokoll (CONSTRUCT + SHACL).
  - `_runner/` – PUBLICATION-Runner, Suite `OULD_queries` prüft die Serien-Queries.

### ABOX-Serienübersicht (S01–S12)

S01–S11 dienen der schrittweisen Darstellung. **S12** ist die letzte Stufe der Serie. **SHACL**, **CONSTRUCT** und die **SPARQL**-Referenzsuite nutzen S12. Jede Stufe übernimmt den Graphen ihrer Vorgängerin und ergänzt neue Tripel. In S03, S09, S11 und S12 ersetzen neue Tripel zusätzlich einzelne Tripel der Vorgängerin. Die Seriendateien liegen unter `ABOX/series/`, die Queries unter `SPARQL/series/`.

| Serie | ABOX-Datei | Fokus |
|-------|------------|-------|
| S01 | deltas/OULD_OCCP_S01_Init.delta.ttl | UpdatableEntity, Update, UpdateChain, hasChronologyEntry |
| S02 | deltas/OULD_OCCP_S02_AddBuilding.delta.ttl | hasChild, hasParent, keine Updates |
| S03 | deltas/OULD_OCCP_S03_AddStorey.delta.ttl | Kettenköpfe, Kettenlängen, keine OCCP-Phasen |
| S04 | deltas/OULD_OCCP_S04_AddBuildingSubcomponent.delta.ttl | Hierarchie-Pfade, Phasenabdeckung |
| S05 | deltas/OULD_OCCP_S05_EstimatedEnds.delta.ttl | Phase B Review, hasEstimatedEnd/hasEstimatedTime, Einreichungs-Instants (ohne LD, ohne Replacement) |
| S06 | deltas/OULD_OCCP_S06_LinkedData.delta.ttl | LinkedData, hasLinkedData, LD-einführende Updates, prov:generatedAtTime, hasAffectedLinkedData |
| S07 | deltas/OULD_OCCP_S07_UpdateReplacement.delta.ttl | UpdateReplacementActivity, replacesUpdate am Kettenende (floor), lineare Fortschreibung slab_left mit v3, finaler Offline-Pfad (ein hasOfflineData auf v3) |
| S08 | deltas/OULD_OCCP_S08_SiteContainer.delta.ttl | Container, uncontained Entities |
| S09 | deltas/OULD_OCCP_S09_SiteChronology.delta.ttl | Chronologie-Einträge an Containern |
| S10 | deltas/OULD_OCCP_S10_BatchUpdate_OnlineLinkedData.delta.ttl | hasOnlineData, Batch-Updates |
| S11 | deltas/OULD_OCCP_S11_IFCIDChange.delta.ttl | IFC-ID- und Hash-Deltas |
| S12 | OULD_OCCP_S12_Inverses_DataLocation.ttl | Inverse Properties, letzte Stufe (Vollstufe) |

S12 ist der Endstand der Serie und dient als Referenz für SHACL-Validierung und CONSTRUCT-Anreicherung.

### Index

- **Klassen** (Abschnitt 2): `ould:UpdatableEntity`, `ould:Update`, `ould:UpdateChain`, `ould:UpdateActivity`, `ould:UpdateReplacementActivity`, `ould:Container`, `ould:LinkedData`.
- **Object Properties** (Abschnitt 3): `ould:hasUpdateChain`, `ould:hasUpdateChainElement`, `ould:hasPredecessor`, `ould:hasSuccessor`, `ould:hasChronologyEntry`, `ould:hasLinkedData`, `ould:replacesUpdate`, `ould:contains`.
- **Datatype Properties** (Abschnitt 4): `ould:hasPreviousHash`, `ould:hasNewHash`, `ould:hasPreviousIFCModelID`, `ould:hasNewIFCModelID`, `ould:hasOnlineData`, `ould:hasOfflineData`.
- **SHACL-Shapes** (Abschnitt 5): `UpdateEventShape`, `UpdateActivityShape`, `UpdateReplacementActivityShape`, `UpdateChainShape`, `UpdatableEntityShape`, `ContainerShape`, `LinkedDataShape`, `HashChainGapWarning`. 22 Shapes (13 Violation, 9 Warning).

### Hinweise

- Validierung: `python _runner/validate.py` (CONSTRUCT + SHACL).
- Interop: Verbindung zu OCP/OCCP über `ould:hasChronologyEntry`.




