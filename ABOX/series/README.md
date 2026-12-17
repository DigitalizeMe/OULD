# OULD-ABox-Serie (Deltas)

Die Serie S01–S12 liegt unter `deltas/` als `<Stufenname>.delta.ttl` (neue Tripel der Stufe, mit Goal/Demonstrates-Kommentar). Wo Tripel entfallen, gibt es zusätzlich `<Stufenname>.remove.ttl`. Die Vollstufe **S12** (`OULD_OCCP_S12_Inverses_DataLocation.ttl`) bleibt als Datei und ist die Abfragebasis. S01–S11 werden aus `SERIES.csv` zusammengesetzt, nicht als Vollkopie eingecheckt.

`SERIES.csv` Spalten (Semikolon): `stufe;basis;delta;remove;vollkopie;kanon_sha256`. Zusammensetzung je Stufe: Graph(Basis) plus Delta minus Remove. `kanon_sha256` stammt aus `pruefung/delta_serien/phase0_basis/BASIS_HASHES.csv`.

```text
python _shared/series_compose.py --check ABOX/series
python _shared/series_compose.py --materialize ./materialize_ould_voll ABOX/series
```

`--check` prüft die kanonischen SHA-256, die Isomorphie vorhandener Vollstufen und das Monotonieprotokoll. `--materialize` schreibt Vollstufen nur auf Abruf. Diese Kopien gehören nicht ins Repo.

S03, S09, S11 und S12 entfernen Tripel (siehe die zugehörigen `.remove.ttl`).
