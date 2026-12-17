## Abschnitt 7: Rolle der OULD im cMod-Ökosystem

### Positionierung

OULD liefert die Update-Chronologie des cMod-Ökosystems. Jedes `ould:Update` trägt seine Registrierzeit mit `time:inXSDDateTime`. Bauwerkszeiten an einem Update nutzen `ocp:hasActualTime` oder `ocp:hasEstimatedTime`. Datei-Snapshots nutzen `prov:generatedAtTime` an Linked-Data-Objekten. OULD ist nicht der Träger der Dateichronologie für das Ökosystem.

### Ebenen des cMod-Ökosystems

Vier Ontologie-Module wirken als Ebenen in einem Ökosystem. Jede Ebene beantwortet eine andere Modellierungsfrage. Die Ebenen bedeuten nicht, dass nur drei Ontologien existieren.

| Ebenenfokus | Modul | Beitrag |
|-------------|-------|---------|
| Wann allgemein | OCP | Chronologische Prozesse, Lifecycles, temporale Parthood |
| Wann in der Bauwirtschaft | OCCP | Bauphasen (PhaseA bis PhaseM), Instants, Zyklen |
| Wer oder was sich entwickelt | **OULD** | Versionierbare Entitäten, Update-Ketten, Linked Data |
| Wo | AMO | Räumliche Areas, Anchors, Geltungsbereiche |

### Beziehungen zu den anderen Ontologien

**OULD → OCP/OCCP**: `ould:hasChronologyEntry` verknüpft `UpdatableEntity`-Individuen mit OCP/OCCP-Zeitentitäten. `ould:Update` ist ein `time:Instant`. Die Bauwerkschronologie an einem Update nutzt `ocp:hasActualTime` oder `ocp:hasEstimatedTime`. Die Registrierzeit eines Updates auf `ould:Update` nutzt `time:inXSDDateTime`. Für `ould:LinkedData` wird `prov:generatedAtTime` genutzt, wenn eine konkrete Snapshot-Zeit für das verlinkte Objekt gebraucht wird.

**OULD → AMO**: `amo:Anchor` ist eine Subklasse von `ould:UpdatableEntity`. Anchors erben die Update-Ketten-Semantik. `ould:LinkedData` wird in AMO für räumliche Datenobjekte verwendet.

**OULD → OCCP (Suite-Integration)**: Update-Ketten lassen sich gemeinsam mit Bauphasen abfragen, wenn beides im selben Datensatz vorkommt.

### OULD-CONSTRUCT in der CMA-Pipeline

Die fünf PUBLICATION-`.rq` (Reihenfolge `OULD_CMA_STEMS`) werden über `_runner/validate.py` bzw. in der Gesamt-CMA-Kette **nach** OCP und OCCP-Block materialisiert ([`../../_shared/materialize_cma_publication.py`](../../_shared/materialize_cma_publication.py)). `02_activity_inverse` leitet `prov:wasGeneratedBy` ab. Details: [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md) §5–§6.

### Rolle neben Suite-Beispielen

Die Verwendung der vollständigen cMod-Suite ist in der Suite-Dokumentation beschrieben. Dort ist auch der Aufbau einer Chronological Model ABox (CMA) aus OCP, OCCP, OULD und AMO erläutert. Die Suite-Dokumentation steht unter [cMod](https://w3id.org/cmod/).

### Zusammenfassung

| Aspekt | OULD-Beitrag |
|--------|--------------|
| **cMod** | Update-Chronologie auf `ould:Update`. Hashkette und Linked-Data-Verwaltung. Versionierung bei Git |
| **OCP** | Bauwerkschronologie-Eigenschaften an Updates. Brücke über `hasChronologyEntry` |
| **OCCP** | Abfragen, die Updates mit Bauphasen verbinden, wenn beides im Graphen liegt |
| **AMO** | `amo:Anchor` als Subklasse von `ould:UpdatableEntity`. Linked Data für räumliche Dateien |

OULD verbindet Datenmanagement und Prozessmodellierung im cMod-Ökosystem, damit Informationsänderungen nachvollziehbar bleiben.
