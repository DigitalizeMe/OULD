# Dokumentation der OULD-Ontologie: Ontology for Updates and Linked Data

## Titelblatt
- **Titel**: Dokumentation der OULD-Ontologie: Ontology for Updates and Linked Data
- **Autor**: Albrecht Vaatz
- **Version**: 1.0 (Stand: Veröffentlichungspaket)
- **Datum**: 2026-12-01
- **Lizenz**: CC-BY-4.0 (siehe [LICENSE](../../LICENSE))
- **Quellen**: `TBOX/OULD_TBOX.ttl`, `SHACL/OULD_SHACL-Shapes.ttl`, `SPARQL/construct/` (5 Queries), `ABOX/construct_verification/`, `ABOX/failcases/` (Fehlerfälle für Test und Validierung)
- **Aufbau**: Abschnitte 1–7, Anhänge, CQs, NACHWEIS_CONSTRUCT

## Einleitung

### Überblick
Die Ontology for Updates and Linked Data (OULD) modelliert Änderungsereignisse (Aktualisierungen), ihre erzeugenden Aktivitäten (Delta-Träger) und die Verknüpfung zu versionierbaren Datenobjekten (Linked Data, vgl. Berners-Lee 2006: *Linked Data Design Issues*, W3C). Sie integriert OWL-Time (Zeitpunkte/Intervalle), PROV-O (Provenance) und DCTerms (Metadaten) und ist interoperabel mit OCP (chronologische Prozesse) und OCCP (bauspezifische Prozessklassen).

Die Kernidee besteht darin, Historien und Aktualisierungsketten (Update-Ketten) konsistent, kompakt und abfragefreundlich darzustellen. Ein `ould:Update` ist zugleich ein `time:Instant` und eine `prov:Entity`. Eine `ould:UpdateActivity` erzeugt Updates und trägt Deltas (Hash-/IFC-ID-Wechsel). `ould:UpdateChain` bündelt Updates einer `ould:UpdatableEntity` in einer geordneten Sequenz. Die Integrität liegt in der Hashkette. Die Versionierung bleibt bei Git (DEC-2026-56).

Die Interoperabilität mit OCP/OCCP wird über `ould:hasChronologyEntry` hergestellt, das UpdatableEntities mit OCP/OCCP-TemporalEntities (Phasen, Instants) verknüpft, sodass fachliche Lebenszyklen mit technischen Update-Ketten verbunden werden können.

### Metadaten der Ontologie
- **Ontologie-IRI**: `https://w3id.org/cmod/ould` (Term-Namespace: `https://w3id.org/cmod/ould#`)
- **Prefix**: `ould: <https://w3id.org/cmod/ould#>`
- **Imports**: OWL-Time (`<http://www.w3.org/2006/time#>`), PROV-O (`<http://www.w3.org/ns/prov-o#>`), DCTerms (`<http://purl.org/dc/terms/>`)
- **Kommentar** (aus TBox): "Ontology for Updates and Linked Data (OULD); integrates with PROV-O and OWL-Time; interoperable with OCP/OCCP."
- **Version und Umfang**: 7 Kernklassen, 21 Object Properties, 16 Datatype Properties, 22 SHACL-Shapes (13 Violation, 9 Warning) (Stand: `OULD_TBOX.ttl`).
- **Lizenz**: CC-BY-4.0 (siehe [LICENSE](../../LICENSE)).

### Aufbau der Dokumentation
1. Überblick
2. Klassen
3. Object Properties
4. Datatype Properties
5. SHACL-Shapes
6. Anwendungsbeispiele und Best Practices
7. Rolle im cMod-Ökosystem
8. Anhänge (inkl. Glossar, ABOX-Serienübersicht, Referenzen, Index)
9. CQs (Competency Questions)
10. NACHWEIS_CONSTRUCT (Nachweisführung der CONSTRUCT-Queries)
