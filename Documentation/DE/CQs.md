## Competency Questions (CQs)

Voraussetzung: Daten (ABox/TBox) sind in einem beliebigen Triple Store oder via Apache Jena ARQ/`tdb2.tdbloader` oder rdflib/pySHACL geladen. Keine projektspezifischen Skripte nötig.

### CQ-zu-SPARQL-Mapping (Serie S01–S12)

| CQ | SPARQL-Datei | Beschreibung |
|----|--------------|--------------|
| CQ2 (Kettenenden) | S01_latest_state_per_entity.rq | Letzter Stand je Entity |
| CQ2, CQ6 | S02_entity_children_and_updates.rq | Pfad vom Wurzelknoten zum Blatt, ohne Update |
| CQ6 | S03_component_chain_and_phases.rq | Kettenköpfe und Kettenlänge, ohne Phase |
| CQ6 | S04_subcomponents_and_chains.rq | Unterkomponenten und Ketten |
| — | S05_estimated_ends.rq | Geschätzte Enden |
| CQ1 | S06_linked_data_locations.rq | Linked-Data-Orte |
| CQ8 | S07_replacements_at_chain_end.rq | Replacements am Kettenende (COUNT pro Aktivität, stets 1) |
| — | S08_container_membership.rq | Uncontained Entities |
| CQ10 | S09_site_phases_and_links.rq | Site-Phasen und Links |
| CQ1 | S10_prefer_online_linked_data.rq | Online vs. Offline Linked Data |
| CQ4, CQ5 | S11_id_and_hash_deltas.rq | IFC-ID- und Hash-Deltas |
| CQ9 | S12_timeline_to_entities_and_updates.rq | OCP/OCCP-Chronologie, Activity und Update am selben Temporal |

Die Zeile CQ10 zu `S09_site_phases_and_links.rq` bleibt CQ10. Das ist die Frage nach Site-Phasen, nicht die Chronologie-Frage. Die frühere Chronologie-Frage (Abschnitt CQ10, Query S14) ist jetzt CQ9 und die Datei `S12_timeline_to_entities_and_updates.rq`. Die Serien-Queries unter `SPARQL/series/` (`S01_*.rq` … `S12_*.rq`) sind inhaltlich gegen die zusammengesetzte ABOX-Stufe mit gleicher Episodennummer gedacht. `_shared/series_compose.py` setzt diese Stufe aus `ABOX/series/SERIES.csv` zusammen. In S05–S07 bauen die Themenblöcke geschätzte Enden, Linked Data, Replacement und finaler LD-Pfad aufeinander auf. Für CQ1 und CQ8 ist die Abdeckung erst ab den jeweils passenden Stufen vollständig. Zeilen mit „—“ im Mapping markieren Serienstufen ohne eigene Competency Question (Stufe ohne eigene CQ).

Die **Referenz** für alle 12 Queries bleibt der **volle Graph S12** inkl. TBox und CONSTRUCT 01–05, geprüft mit der Suite `OULD_queries` des PUBLICATION-Runners `_runner/`.

### CQ1 – Welche UpdatableEntities besitzen Linked Data und wo liegen die Daten?
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
SELECT ?entity ?ld ?online ?offline WHERE {
  ?entity ould:hasLinkedData ?ld .
  OPTIONAL { ?ld ould:hasOnlineData ?online }
  OPTIONAL { ?ld ould:hasOfflineData ?offline }
}
```
Beispiel (fiktiv):
| entity | ld | online | offline |
| --- | --- | --- | --- |
| ex:floor | ex:floor_material_pdf |  | C:/linked/floor/Material_Info.pdf |

### CQ2 – Welche Updates sind Kettenenden (kein Successor)?
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
SELECT ?update WHERE {
  ?update a ould:Update .
  FILTER NOT EXISTS { ?update ould:hasSuccessor ?any }
}
```
Beispiel:
| update |
| --- |
| ex:ue_floor_ld_2025_01_12 |

### CQ3 – Letzter Zeitstempel je UpdatableEntity
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
PREFIX time: <http://www.w3.org/2006/time#>
SELECT ?entity (MAX(?t) AS ?latestTime) WHERE {
  ?u a ould:Update ; ould:hasUpdatableEntity ?entity ; time:inXSDDateTime ?t .
}
GROUP BY ?entity
```
Beispiel:
| entity | latestTime |
| --- | --- |
| ex:floor | 2025-01-12T09:00:00Z |

### CQ4 – Welche Activities haben Hash-Deltas und wie?
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
SELECT ?activity ?prev ?next WHERE {
  ?activity a ould:UpdateActivity ; ould:hasPreviousHash ?prev ; ould:hasNewHash ?next .
}
```
Beispiel:
| activity | prev | next |
| --- | --- | --- |
| ex:ua_floor_ld_replace_2025_01_12 | hash_floor_mat_v1 | hash_floor_mat_v2 |

### CQ5 – IFC-ID-Änderungen (vorher/nachher)
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
SELECT ?activity ?prevIFC ?newIFC WHERE {
  ?activity a ould:UpdateActivity ; ould:hasPreviousIFCModelID ?prevIFC ; ould:hasNewIFCModelID ?newIFC .
}
```
Beispiel:
| activity | prevIFC | newIFC |
| --- | --- | --- |
| ex:ua_floor_ifcid_change_2025_01_20 | 3zR0BOE... | 3zR0BOE..._v2 |

### CQ6 – Welche Updates betreffen eine bestimmte Entity (Historie)?
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
SELECT ?u WHERE { ?u a ould:Update ; ould:hasUpdatableEntity ex:floor }
ORDER BY ?u
```
Beispiel:
| u |
| --- |
| ex:ue_floor_v1 |
| ex:ue_floor_ld_2025_01_08 |
| ex:ue_floor_ld_2025_01_12 |

### CQ7 – Welche Updates wurden von einer bestimmten Activity erzeugt?
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
PREFIX prov: <http://www.w3.org/ns/prov#>
SELECT ?u WHERE { ex:ua_floor_ld_replace_2025_01_12 prov:generated ?u }
```
Beispiel:
| u |
| --- |
| ex:ue_floor_ld_2025_01_12 |

### CQ8 – Welche `ould:UpdateReplacementActivity` ersetzt welche Updates?
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
SELECT ?act ?replaced WHERE {
  ?act a ould:UpdateReplacementActivity ; ould:replacesUpdate ?replaced .
}
```
Beispiel (ABox S07):
| act | replaced |
| --- | --- |
| ex:ua_floor_ld_replace_2025_01_12 | ex:ue_floor_ld_2025_01_08 |
| ex:ua_slab_left_ld_2025_01_09_alt | ex:ue_slab_left_ld_2025_01_08 |

### CQ9 – Welche OCP/OCCP-TemporalEntities sind einer UpdatableEntity zugeordnet?
Serie `S12_timeline_to_entities_and_updates.rq` (CQ9). Die Abfrage startet bei der Chronologie-Zuordnung (beide Richtungen). Ein `ould:Update` ist kein Chronologie-Eintrag dieser Frage. Activity und das von ihr erzeugte Update hängen geschachtelt an demselben `?temporal`.
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
PREFIX prov: <http://www.w3.org/ns/prov#>
SELECT DISTINCT ?entity ?temporal ?activity ?update WHERE {
  { ?entity ould:hasChronologyEntry ?temporal } UNION { ?temporal ould:isChronologyEntryOf ?entity }
  FILTER NOT EXISTS { ?temporal a ould:Update }
  OPTIONAL { { ?activity ould:hasUpdatedEvent ?temporal } UNION { ?temporal ould:isUpdated ?activity }
    OPTIONAL { ?update a ould:Update ; prov:wasGeneratedBy ?activity } }
}
```
Beispiel (ABox S12):
| entity | temporal | activity | update |
| --- | --- | --- | --- |
| ex:floor | ex:instant_EditBeforeSubmission_floor | ex:ua_floor_ld_2025_01_08 | ex:ue_floor_ld_2025_01_08 |
| ex:IfcSlab | ex:phaseA_slab | | |

`ex:floor_material_pdf` mit `ex:ue_floor_ld_2025_01_08` ist kein Treffer: das Ziel ist ein `ould:Update`.



### CQ10 – Welche Site-Container verknüpfen welche Chronologie-Einträge?

Serienabfrage `S09_site_phases_and_links.rq`. Maßgeblich ist die Datei.

```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?container ?entry WHERE {
  ?container a ould:Container ; ould:hasChronologyEntry ?entry .
}
```


## Spezifische CQs (OULD × OCP/OCCP × Bauwerks-/Datei‑Chronologie)

### CQ11 – Aktuelle Bauwerksphase und letztes Datei-Update je Entity
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
PREFIX ocp:  <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>
SELECT ?entity ?lastUpdate ?t ?phase WHERE {
  ?lastUpdate a ould:Update ; ould:hasUpdatableEntity ?entity ; time:inXSDDateTime ?t .
  FILTER NOT EXISTS { ?lastUpdate ould:hasSuccessor ?any }
  OPTIONAL { ?entity ould:hasChronologyEntry ?phase . ?phase a ocp:Phase }
}
ORDER BY ?entity DESC(?t)
```
Beispiel: entity=ex:floor, lastUpdate=ex:ue_floor_ld_2025_01_12, t=2025‑01‑12T09:00:00Z, phase=ex:phaseA_slab


### CQ12 – Updates in Bezug auf OCCP‑Review‑Instants (vor/nach)
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
PREFIX occp: <https://w3id.org/cmod/occp#>
PREFIX time: <http://www.w3.org/2006/time#>
PREFIX ocp:  <https://w3id.org/cmod/ocp#>
SELECT ?entity ?update ?t ?review ?reviewTime (IF(?t < ?reviewTime,"before","after") AS ?pos) WHERE {
  ?update a ould:Update ; ould:hasUpdatableEntity ?entity ; time:inXSDDateTime ?t .
  ?entity ould:hasChronologyEntry ?review .
  ?review a occp:ReviewApproval ; ocp:hasActualTime ?reviewTime .
}
ORDER BY ?entity ?reviewTime ?t
```
Beispiel: entity=ex:floor, update=ex:ue_floor_ld_2025_01_08, pos=before


### CQ13 – Updates nach tatsächlichem Phasenende (Warning)
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
PREFIX ocp:  <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>
SELECT ?entity ?phase ?endTime ?update ?t WHERE {
  ?entity ould:hasChronologyEntry ?phase . ?phase a ocp:Phase .
  ?phase ocp:hasActualEnd ?e . ?e ocp:hasActualTime ?endTime .
  ?update a ould:Update ; ould:hasUpdatableEntity ?entity ; time:inXSDDateTime ?t .
  FILTER(?t > ?endTime)
}
ORDER BY ?entity ?t
```
Beispiel: entity=ex:IfcBuilding, endTime=2025‑01‑18T18:00:00, t=2025‑01‑20T09:00:00Z


### CQ14 – Phasenabdeckung: Wie viele Datei-Updates fallen in eine Phase?
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
PREFIX ocp:  <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>
PREFIX xsd:  <http://www.w3.org/2001/XMLSchema#>
SELECT ?phase (COUNT(?update) AS ?numUpdates) WHERE {
  ?entity ould:hasChronologyEntry ?phase . ?phase a ocp:Phase .
  ?phase ocp:hasActualBeginning ?b . ?b ocp:hasActualTime ?tBegin .
  OPTIONAL { ?phase ocp:hasActualEnd ?e . ?e ocp:hasActualTime ?tEnd }
  OPTIONAL { ?phase ocp:hasEstimatedEnd ?ee . ?ee ocp:hasEstimatedTime ?tEst }
  BIND(COALESCE(?tEnd, xsd:dateTime(CONCAT(STR(?tEst),"T23:59:59Z"))) AS ?tEndAny)
  ?update a ould:Update ; ould:hasUpdatableEntity ?entity ; time:inXSDDateTime ?t .
  FILTER(?t >= ?tBegin && ?t <= ?tEndAny)
}
GROUP BY ?phase
ORDER BY DESC(?numUpdates)
```
Beispiel: phase=ex:phaseA_slab, numUpdates=5


### CQ15 – Integrierte Timeline: Datei-Updates entlang der OCP-Phasen
```sparql
PREFIX ould: <https://w3id.org/cmod/ould#>
PREFIX ocp:  <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>
PREFIX xsd:  <http://www.w3.org/2001/XMLSchema#>
SELECT ?entity ?phase ?tBegin ?tEndAny ?update ?tUpd WHERE {
  ?entity ould:hasChronologyEntry ?phase . ?phase a ocp:Phase .
  ?phase ocp:hasActualBeginning ?b . ?b ocp:hasActualTime ?tBegin .
  OPTIONAL { ?phase ocp:hasActualEnd ?e . ?e ocp:hasActualTime ?tEnd }
  OPTIONAL { ?phase ocp:hasEstimatedEnd ?ee . ?ee ocp:hasEstimatedTime ?tEst }
  BIND(COALESCE(?tEnd, xsd:dateTime(CONCAT(STR(?tEst),"T23:59:59Z"))) AS ?tEndAny)
  ?update a ould:Update ; ould:hasUpdatableEntity ?entity ; time:inXSDDateTime ?tUpd .
  FILTER(?tUpd >= ?tBegin && ?tUpd <= ?tEndAny)
}
ORDER BY ?entity ?tBegin ?tUpd
```
Beispiel: entity=ex:house_-_roof_-_slab_left, phase=ex:phaseA_slab, tBegin=2025‑01‑05, tUpd=2025‑01‑08T10:00:00Z
