# Changelog

All notable changes to the OULD publication package are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

- Enriched ontology `dct:description` (TBox) from the existing English documentation intro (`Documentation/EN/Title_Page_and_Introduction.md`, `Documentation/EN/Section_1_Overview.md`, `Documentation/EN/Section_5_SHACL-Shapes.md`). Class and constraint logic unchanged.

## [1.0] — PUBLICATION snapshot

Publication-ready package for **OULD – Ontology for Updates and Linked Data** (`https://w3id.org/cmod/ould`, TBox `owl:versionInfo` 1.0).

- **License:** CC-BY-4.0 (Copyright 2026 Albrecht Vaatz)
- **TBOX:** `TBOX/OULD_TBOX.ttl`
- **SHACL:** `SHACL/OULD_SHACL-Shapes.ttl` (shapes remain in the `ould:` term namespace)
- **SPARQL:** construct queries and series under `SPARQL/`
- **ABox:** validation series (S01–S12), failcases, construct verification, and expected results under `ABOX/`
- **Documentation:** bilingual Markdown under `Documentation/`
- **Validation:** `VALIDATION.md`, `run_ould_offline.py`, `requirements.txt`

This snapshot prepares the repository layout for transfer to `DigitalizeMe/OULD`; it does not denote a published GitHub Release or Zenodo deposit by itself.
