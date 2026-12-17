## Documentation of the OULD Ontology: Ontology for Updates and Linked Data

### Title Page
- **Title**: Documentation of the OULD Ontology: Ontology for Updates and Linked Data
- **Version**: 1.0 (publication package)
- **Date**: 2026-12-01
- **License**: CC-BY-4.0 (see [LICENSE](../../LICENSE))
- **Sources**: `TBOX/OULD_TBOX.ttl`, `SHACL/OULD_SHACL-Shapes.ttl`, `ABOX/series/*`, `ABOX/construct_verification/`, `ABOX/failcases/`, `SPARQL/construct/` (CONSTRUCT queries 01, 02, 03, 04, 05)

### Introduction
The Ontology for Updates and Linked Data (OULD) models change events (updates), their activities (delta carriers), and the connection to versionable data objects (linked data). It integrates OWL-Time (time instants/intervals) and PROV-O (provenance) and is interoperable with `OCP` (chronological processes) and `OCCP` (domain-specific process classes).

- **Goal**: Provide a consistent, compact and query-friendly representation of histories and update chains. Integrity is the hash chain. Versioning stays with Git (DEC-2026-56).
- **Scope**: 7 classes, 21 object properties, 16 datatype properties, 22 SHACL shapes (13 violation, 9 warning).
- **Core idea**: An `ould:Update` is both a `time:Instant` and a `prov:Entity`. An `ould:UpdateActivity` produces updates and carries deltas (hash / IFC ID changes). `ould:UpdateChain` groups updates of an `ould:UpdatableEntity`.
- **Interoperability**: `ould:hasChronologyEntry` links updatable entities to OCP/OCCP temporal entities (phases/instants), so that domain-level lifecycles can be connected to technical update chains.

### Ontology Metadata
- **Ontology IRI**: `https://w3id.org/cmod/ould` (term namespace: `https://w3id.org/cmod/ould#`)
- **Prefix**: `ould: <https://w3id.org/cmod/ould#>`
- **Author**: Albrecht Vaatz
- **Part of**: [cMod – Chronological Model Ontology Suite](https://w3id.org/cmod/)
- **Imports**: OWL-Time (`<http://www.w3.org/2006/time#>`), PROV-O (`<http://www.w3.org/ns/prov-o#>`), DCTerms (`<http://purl.org/dc/terms/>`)
- **Comment (from TBox)**: "Ontology for Updates and Linked Data (OULD); integrates with PROV-O and OWL-Time; interoperable with OCP/OCCP."

### Structure of this Documentation
1. Overview (`Section_1_Overview.md`)
2. Classes (`Section_2_Classes.md`)
3. Object Properties (`Section_3_Object_Properties.md`)
4. Datatype Properties (`Section_4_Datatype_Properties.md`)
5. SHACL Shapes (`Section_5_SHACL-Shapes.md`)
6. Application Examples and Best Practices (`Section_6_Application_Examples_and_Best_Practices.md`)
7. Role in cMod (`Section_7_Role_in_cMod.md`)
8. Appendices (`Appendices.md`)
9. Competency Questions (`CQs.md`)
10. CONSTRUCT verification (`CONSTRUCT_Verification.md`)


