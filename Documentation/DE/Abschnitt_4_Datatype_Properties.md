## Abschnitt 4: Datatype Properties

- ould:entryTime — D: `ould:Update`; R: `xsd:dateTime`; Hinweis: Convenience neben `time:inXSDDateTime`.
- ould:hasHash — D: `ould:UpdatableEntity`; R: `xsd:string`; aktueller Inhalts-Hash.
- ould:hasIFCModelID — D: `ould:UpdatableEntity`; R: `xsd:string`.
- ould:hasPreviousHash — D: `ould:UpdateActivity`; R: `xsd:string`.
- ould:hasNewHash — D: `ould:UpdateActivity`; R: `xsd:string`.
- ould:hasPreviousIFCModelID — D: `ould:UpdateActivity`; R: `xsd:string`.
- ould:hasNewIFCModelID — D: `ould:UpdateActivity`; R: `xsd:string`.
- ould:hasDataLocation — D: `ould:LinkedData`; R: `rdfs:Literal`.
- ould:hasOnlineData — ⊑ `ould:hasDataLocation`; D: `ould:LinkedData`; R: `xsd:anyURI`.
- ould:hasOfflineData — ⊑ `ould:hasDataLocation`; D: `ould:LinkedData`; R: `xsd:string`.
- ould:hasPreviousDataLocation — D: `ould:UpdateActivity`; R: `rdfs:Literal`; generische Location-Delta (vorher).
- ould:hasNewDataLocation — D: `ould:UpdateActivity`; R: `rdfs:Literal`; generische Location-Delta (nachher).
- ould:hasPreviousOfflineData — ⊑ `ould:hasPreviousDataLocation`; D: `ould:UpdateActivity`; R: `xsd:string`.
- ould:hasNewOfflineData — ⊑ `ould:hasNewDataLocation`; D: `ould:UpdateActivity`; R: `xsd:string`.
- ould:hasPreviousOnlineData — ⊑ `ould:hasPreviousDataLocation`; D: `ould:UpdateActivity`; R: `xsd:anyURI`.
- ould:hasNewOnlineData — ⊑ `ould:hasNewDataLocation`; D: `ould:UpdateActivity`; R: `xsd:anyURI`.

Hinweise
- Delta-Konsistenz (previous/new) wird via SHACL erzwungen (wenn previous gesetzt ist, muss new gesetzt und verschieden sein).
- Bei Location-Deltas muss `hasAffectedLinkedData` gesetzt sein; neue Werte müssen mit den entsprechenden Properties der betroffenen LinkedData übereinstimmen.
