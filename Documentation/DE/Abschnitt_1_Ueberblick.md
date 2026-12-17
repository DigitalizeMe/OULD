## Abschnitt 1: Überblick über die OULD-Ontologie

### Ontologie-Metadaten

Die OULD-Ontologie modelliert Änderungsereignisse (Updates), ihre erzeugenden Aktivitäten (Delta-Träger) und die Verknüpfung zu versionierbaren Datenobjekten (Linked Data). Die zentralen Metadaten basieren auf der aktuellen TBox-Datei (`OULD_TBOX.ttl`):

- **Ontologie-IRI**: `https://w3id.org/cmod/ould` (Term-Namespace: `https://w3id.org/cmod/ould#`)
- **Prefix**: `ould: <https://w3id.org/cmod/ould#>`
- **Imports**: OWL-Time (`<http://www.w3.org/2006/time#>`), PROV-O (`<http://www.w3.org/ns/prov-o#>`), DCTerms (`<http://purl.org/dc/terms/>`)
- **Kommentar**: "Ontology for Updates and Linked Data (OULD); integrates with PROV-O and OWL-Time; interoperable with OCP/OCCP."
- **Version und Umfang**: Die Ontologie umfasst derzeit 7 Kernklassen (`ould:UpdatableEntity`, `ould:Update`, `ould:UpdateChain`, `ould:UpdateActivity`, `ould:UpdateReplacementActivity`, `ould:Container`, `ould:LinkedData`), 21 Object Properties, 16 Datatype Properties und 22 SHACL-Shapes (13 Violation, 9 Warning) (Stand: aktuelle TBox-Version in `OULD_TBOX.ttl`). Sie ist modular aufgebaut und verwendet SHACL-Shapes aus `OULD_SHACL-Shapes.ttl` für die Validierung, um logische Konsistenz in Update-Ketten und Datenobjekt-Verknüpfungen zu gewährleisten. Die Integrität liegt in der Hashkette (`ould:hasHash`, `ould:hasPreviousHash`, `ould:hasNewHash`). Die Versionierung bleibt bei Git (DEC-2026-56).

OULD integriert drei W3C-Standards: OWL-Time für zeitliche Modellierung, PROV-O für Provenance und DCTerms für Metadaten. Sie ist interoperabel mit OCP (chronologische Prozesse) und OCCP (bauspezifische Prozessklassen) und bildet gemeinsam mit diesen den Kern des cMod-Ökosystems.

### Zielbild

OULD verbindet die Update-Chronologie mit den fachlichen Lebenszyklen aus OCP/OCCP. Updates tragen die Registrierzeit mit `time:inXSDDateTime`. Bauwerkszeiten an einem Update nutzen `ocp:hasActualTime` oder `ocp:hasEstimatedTime`. Datei-Snapshots auf Linked-Data-Objekten nutzen `prov:generatedAtTime`. Die Kernidee besteht aus drei ineinandergreifenden Konzepten:

- Ein **`ould:Update`** ist zugleich ein `time:Instant` und eine `prov:Entity`. Es repräsentiert einen zeitpunktbezogenen Änderungszustand einer versionierbaren Entität und trägt über seine generierende Aktivität die zugehörigen Deltas (Hash-Wechsel, IFC-ID-Änderungen).
- Eine **`ould:UpdateActivity`** (`prov:Activity`) erzeugt Updates und dokumentiert die durchgeführten Änderungen. Die Spezialisierung `ould:UpdateReplacementActivity` ersetzt das letzte Update einer Kette. Die Kette bleibt linear. Zweige und Merges versioniert Git.
- Eine **`ould:UpdateChain`** (`prov:Collection`) bündelt alle Updates einer `ould:UpdatableEntity` in einer geordneten Sequenz und ermöglicht die Rekonstruktion der vollständigen Änderungshistorie.

Durch `ould:hasChronologyEntry` werden UpdatableEntities mit OCP/OCCP-TemporalEntities (Phasen, Instants, Transitions) verknüpft, sodass fachliche Lebenszyklen mit technischen Update-Ketten verbunden werden können.

### Gesamtaufbau

Der Aufbau von OULD verbindet Provenance-Konzepte (PROV-O) mit zeitlicher Modellierung (OWL-Time) und prozessorientierter Verknüpfung (OCP/OCCP). Die Klassenhierarchie nutzt Mehrfachvererbung, um Updates sowohl als zeitliche Ereignisse als auch als provenienzrelevante Entitäten zu modellieren.

- **Klassen-Hierarchie** (textbasierte Darstellung):
  ```
  prov:Entity
  ├─ ould:UpdatableEntity        (versionierbare Entität mit UpdateChain)
  │  └─ ould:LinkedData          (verlinkte Datei: IFC, PDF, GeoJSON etc.)
  └─ ould:Update                 (zugleich time:Instant — Änderungsereignis)

  prov:Activity
  └─ ould:UpdateActivity         (Aktivität, die Updates erzeugt)
     └─ ould:UpdateReplacementActivity  (ersetzt das letzte Update einer Kette)

  prov:Collection
  ├─ ould:UpdateChain            (geordnete Kette von Updates je Entity)
  └─ ould:Container              (zugleich ould:UpdatableEntity — Gruppierung)
  ```

- **Zentrale Beziehungen**: Klassen sind durch Object Properties wie `ould:hasUpdateChain` (verknüpft Entity mit Kette), `ould:hasUpdateChainElement` (verknüpft Kette mit Updates), `ould:hasPredecessor`/`ould:hasSuccessor` (direkte Kette, nicht transitiv; Transitivität über `ould:hasPredecessorTransitive`/`ould:hasSuccessorTransitive`) und `ould:hasChronologyEntry` (Brücke zu OCP/OCCP) verbunden. Datatype Properties wie `ould:hasNewHash` und `ould:hasPreviousHash` dokumentieren Datei-Deltas.

### Logik der OULD

OULD erweitert PROV-O und OWL-Time systematisch, indem es spezialisierte Konzepte für versionierbare Datenobjekte und geordnete Änderungsketten einführt. Die Kernlogik basiert auf der Kombination von zeitpunktbezogenen Updates, aktivitätsbasierter Provenance und kettenförmiger Historienverwaltung. Die Integrität einer Änderung trägt die Hashkette. Die Versionierung der Dateibäume bleibt bei Git (DEC-2026-56).

- **Erweiterung von PROV-O und OWL-Time**: PROV-O bietet generische Provenance-Konstrukte (`prov:Entity`, `prov:Activity`, `prov:wasGeneratedBy`), die OULD durch domänenspezifische Klassen spezialisiert. OWL-Time liefert `time:Instant` als Basis für `ould:Update`, sodass jedes Update eine Registrierzeit (`time:inXSDDateTime`) trägt. Die Kombination ermöglicht Abfragen wie „Welche Dateiänderungen fanden während einer bestimmten Bauphase statt?" — ein Szenario, das weder PROV-O noch OWL-Time allein abdecken.

- **Update-Ketten und Sequenzierung**: Eine `ould:UpdatableEntity` kann über `ould:hasUpdateChain` auf eine `ould:UpdateChain` zeigen, die zugehörige Updates in einer sequentiellen Ordnung verwaltet. SHACL prüft an `ould:hasUpdateChain` nur die Klasse und keine Anzahl. Die Kette aus `ould:hasPredecessor` erlaubt die Rekonstruktion der vollständigen Historie, während SHACL-Shapes sicherstellen, dass Zeitstempel monoton aufsteigend sind und keine zyklischen Abhängigkeiten entstehen.

- **Hashkette**: `ould:hasPreviousHash` und `ould:hasNewHash` liegen an der `ould:UpdateActivity`. `ould:hasHash` liegt an der `ould:UpdatableEntity`. `ould:HashChainGapWarning` meldet, wenn `hasPreviousHash` nicht das `hasNewHash` der Aktivität des Vorgänger-Updates ist. Die Versionierung bleibt bei Git (DEC-2026-56).

- **Erstellung komplexer Modelle**:
  - **Schritt 1: Entitäten definieren** — Erstelle `ould:UpdatableEntity`-Instanzen für alle versionierbaren Objekte (z. B. IFC-Bauteile, Dokumente) mit initialer UpdateChain.
  - **Schritt 2: Updates anlegen** — Erzeuge `ould:Update`-Instanzen mit Zeitstempeln und verknüpfe sie über `ould:UpdateActivity` (die Deltas wie Hash-Wechsel oder IFC-ID-Änderungen trägt) mit den Entitäten.
  - **Schritt 3: Ketten aufbauen** — Ordne Updates in Ketten via `ould:hasPredecessor`/`ould:hasSuccessor` und validiere mit SHACL die Monotonie und Zyklenfreiheit.
  - **Schritt 4: Linked Data verknüpfen** — Binde `ould:LinkedData`-Instanzen (IFC, PDF, Shapefile) über `ould:hasLinkedData` an Entitäten, mit `ould:hasOnlineData`/`ould:hasOfflineData` für Speicherorte.
  - **Schritt 5: Chronologie herstellen** — Verknüpfe Entitäten über `ould:hasChronologyEntry` mit OCP/OCCP-Phasen und -Instants, um die Update-Chronologie und die Bauwerkschronologie in den fachlichen Lebenszyklus einzubetten.
  - **Schritt 6: Hashkette setzen** — Trage `ould:hasPreviousHash` und `ould:hasNewHash` an der Aktivität und `ould:hasHash` an der Entität. Die Versionierung der Datei bleibt bei Git.

### Validierung (SHACL)

Die SHACL-Shapes in `OULD_SHACL-Shapes.ttl` gewährleisten die logische Konsistenz von Update-Ketten, der Hashkette und Entitätsverknüpfungen:

- **UpdateEventShape** verlangt genau ein `time:inXSDDateTime` als Registrierzeit (Update-Chronologie) und mindestens eine Bauwerkszeit am Update, bestätigt über `ocp:hasActualTime` oder geschätzt über `ocp:hasEstimatedTime`. Außerdem verlangt sie genau eine erzeugende Aktivität, genau eine UpdateChain und genau eine UpdatableEntity. Ein Vorgänger liegt immer früher und Selbstzyklen sind verboten.
- **UpdateReplacementActivityShape**: Erzeugt genau ein Update; hat genau ein `replacesUpdate`. Violation: ein ersetztes Update darf keinen Successor haben, außer dem neuen Update derselben Replacement-Activity (via `prov:generated` oder `prov:wasGeneratedBy`).
- **HashChainGapWarning**: Warning, wenn die Hashkette an einer Aktivität eine Lücke hat.
- **UpdateChainShape / UpdatableEntityShape / ContainerShape / LinkedDataShape**: Strukturelle Constraints für Vollständigkeit und Konsistenz.

### CONSTRUCT-Anreicherung

Fünf SPARQL-CONSTRUCT-Queries leiten implizite Tripel ab. Das sind die Gegenrichtung von Eltern und Kind, `prov:wasGeneratedBy`, der Entity-Link, sowie Predecessor- und Successor-Relationen. Sie liegen in `SPARQL/construct/` als `01` bis `05` und laufen in dieser Reihenfolge. Reproduzierbare Nachweise stehen in `ABOX/construct_verification/` und in `NACHWEIS_CONSTRUCT.md`. Die Registrierzeit `time:inXSDDateTime` am Update steht in den ABoxen immer ausdrücklich und wird dort nicht aus der Bauwerkszeit abgeleitet. Die OCP-Anreicherung `03_actual_to_time.rq` typisiert das Subjekt von `ocp:hasActualTime` als `time:Instant` und `time:TemporalEntity`. Sie überträgt den Literal nicht auf `time:inXSDDateTime`. `02`, `03` und `05` schließen eine reale Lücke. In den Demonstratoren ist dieselbe Kante meist schon von Hand gesetzt. `02` ist in Demonstrator 2 sichtbar, weil dort `prov:wasGeneratedBy` an einem Update fehlt.

### Nutzung durch andere Ontologien

OULD-Konzepte werden von weiteren Ontologien im cMod-Ökosystem referenziert:

- **AMO (Area Model Ontology)** definiert `amo:Anchor` als Subklasse von `ould:UpdatableEntity` und nutzt `ould:LinkedData` für räumliche Datenobjekte (IFC, GeoJSON). Damit erben Anchors die Update-Ketten-Semantik von OULD.
- **OCCP** verwendet OULD-Konzepte in den CMA-Serien (CMA1, CMA2), um Bauwerks-Lifecycles mit Update-Ketten und fachlichen Phasen zu verbinden.

### Vollständige Funktionsübersicht

| Komponente | Ort | Funktion |
|------------|-----|----------|
| **TBox** | TBOX/OULD_TBOX.ttl | 7 Klassen, 21 Object Properties, 16 Datatype Properties |
| **SHACL** | SHACL/OULD_SHACL-Shapes.ttl | 22 Shapes (13 Violation, 9 Warning) für Updates, Ketten, Hashkette, Container, LinkedData |
| **CONSTRUCT** | SPARQL/construct/ (01, 02, 03, 04, 05) | Inverse Properties, Entity-Links, Predecessor-Inferenz |
| **SPARQL** | SPARQL/series/ (S01–S12) | 12 SELECT-Queries; Referenzergebnisse in `ABOX/expected_results/` |
| **Abhängigkeiten** | PROV-O, OWL-Time, DCTerms | Standards für Provenance, Zeitmodellierung und Metadaten |
