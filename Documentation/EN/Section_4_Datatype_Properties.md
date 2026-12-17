## Section 4: Datatype Properties

- **ould:entryTime** — **Domain**: `ould:Update`; **Range**: `xsd:dateTime`; convenience next to `time:inXSDDateTime`.
- **ould:hasHash** — **Domain**: `ould:UpdatableEntity`; **Range**: `xsd:string`; current content hash.
- **ould:hasIFCModelID** — **Domain**: `ould:UpdatableEntity`; **Range**: `xsd:string`.
- **ould:hasPreviousHash** — **Domain**: `ould:UpdateActivity`; **Range**: `xsd:string`.
- **ould:hasNewHash** — **Domain**: `ould:UpdateActivity`; **Range**: `xsd:string`.
- **ould:hasPreviousIFCModelID** — **Domain**: `ould:UpdateActivity`; **Range**: `xsd:string`.
- **ould:hasNewIFCModelID** — **Domain**: `ould:UpdateActivity`; **Range**: `xsd:string`.
- **ould:hasDataLocation** — **Domain**: `ould:LinkedData`; **Range**: `rdfs:Literal`.
- **ould:hasOnlineData** — ⊑ `ould:hasDataLocation`; **Domain**: `ould:LinkedData`; **Range**: `xsd:anyURI`.
- **ould:hasOfflineData** — ⊑ `ould:hasDataLocation`; **Domain**: `ould:LinkedData`; **Range**: `xsd:string`.
- **ould:hasPreviousDataLocation** — **Domain**: `ould:UpdateActivity`; **Range**: `rdfs:Literal`; generic location delta (previous).
- **ould:hasNewDataLocation** — **Domain**: `ould:UpdateActivity`; **Range**: `rdfs:Literal`; generic location delta (new).
- **ould:hasPreviousOfflineData** — ⊑ `ould:hasPreviousDataLocation`; **Domain**: `ould:UpdateActivity`; **Range**: `xsd:string`.
- **ould:hasNewOfflineData** — ⊑ `ould:hasNewDataLocation`; **Domain**: `ould:UpdateActivity`; **Range**: `xsd:string`.
- **ould:hasPreviousOnlineData** — ⊑ `ould:hasPreviousDataLocation`; **Domain**: `ould:UpdateActivity`; **Range**: `xsd:anyURI`.
- **ould:hasNewOnlineData** — ⊑ `ould:hasNewDataLocation`; **Domain**: `ould:UpdateActivity`; **Range**: `xsd:anyURI`.

### Notes
- Delta consistency (previous/new) is enforced via SHACL (if previous is set, new must be set and distinct).
- For location deltas, `hasAffectedLinkedData` must be set; new values must match the corresponding properties of the affected LinkedData.


