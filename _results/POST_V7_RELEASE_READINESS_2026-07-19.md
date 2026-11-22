# Lokaler Release- und Quellen-Readiness-Check nach v7.0

Stand: 2026-07-19  
TASKPLAN: `DIAG-CTRL-001` / #336 und `DIAG-RELEASE-009` / #344  
Ergebnis: **HOLD — kein Push, Upload oder Release freigegeben**

Die maschinenlesbare Gate-Fassung liegt in
`MAINTENANCE_RELEASE_GATE_LEDGER_v1_2026-07-19.json`. Dieser Lauf ist eine
lokale Vorprüfung. Er hat weder Git-Remote-Refs noch Zenodo-, DOI- oder ORCID-
Metadaten live aktualisiert und keine externe Schreibaktion ausgeführt.

## 1. Historisch, dokumentiert öffentlich und aktuell lokal unterscheiden

| Ebene | Maßgeblicher Stand | Bewertung |
|---|---|---|
| Historisch | v6.0/v6.1 und `research-line/...` in älteren Chronik-/PR-Blöcken | Nur Archivkontext; nicht als aktuelle Release-Kommunikation wiederverwenden. |
| Auf 2026-07-11 dokumentierter Zenodo-Stand | v7.0, Record `21311927`, DOI `10.5281/zenodo.21311927`, Concept DOI `10.5281/zenodo.18736725`, `software`, `cc-by-4.0` | Release-Baseline; in diesem Lauf nicht live nachgeprüft. |
| Release-Commit | `3e7f2ca` im kanonischen Repo `um-bruch/multiaxial-diagnostic-system` | Verknüpft den dokumentierten v7.0-Stand mit den ICD-Katalogbindungen. |
| Aktueller lokaler Git-Stand | `master`/lokal gecachtes `origin/master` `1e44fa9`, Ahead/Behind `+0/-0` | Kein frischer Fetch. Seit `3e7f2ca` wurden Paper/PDFs weiter gepflegt. |
| Lokale interne Steuerung | `PROJEKTPLAN.md`, `TODO.md`, `ZENODO_CREDENTIALS.md`, dieses Gate | Privat/ignored; keine öffentliche Releasebehauptung. |

## 2. Kanonische Identifikatoren und Lizenzen

- Repository: `https://github.com/um-bruch/multiaxial-diagnostic-system`.
- `research-line/multiaxial-diagnostic-system` ist nur ein historischer
  Redirect und darf nicht wieder als kanonisch publiziert werden.
- Stabile Zitierreferenz: Concept DOI `10.5281/zenodo.18736725`.
- Dokumentierter latest Versionsstand: v7.0 / DOI
  `10.5281/zenodo.21311927`; Live-Readback bleibt Release-Preflight.
- Repository-Software: MIT (`LICENSE`, `CITATION.cff`).
- Paper/auf Zenodo dokumentiertes Bundle: CC-BY 4.0.
- Instrumente und Klassifikationskataloge behalten ihre jeweiligen
  Upstream-Rechte; offene Rechte- oder Quellenpositionen sind HOLD.

## 3. Changelog- und Artefaktdrift

Der v7.0-Changelog ist lokal vollständig in `ZENODO_CREDENTIALS.md`
dokumentiert. Danach änderten die Commits `cb086b2`, `2c60930` und `f5818a7`
EN/GER/Kombi-Paper beziehungsweise Claim-Sprache; `1e44fa9` schärfte die
Git-Grenze für private Research-Steuerdateien. Damit ist der aktuelle
Repository-Papersatz nicht mehr identisch mit dem in `3e7f2ca` gebundenen
v7.0-Releasekandidaten.

Aktuelle lokale PDF-SHA256:

- EN: `9B2966DC0F817838A4852FCC588DCBE5DB3FE9AA8EEF9AFCDED4EF695AAF93D2`
- GER: `E6889F5EA1E2075748239F7CBFCD3FE4ABEEF0A6D10BE796767C7F8233BB7DE6`
- Kombi: `67F458014DC7696250DB3E5CED24CD0FF5CF293B99E6147ACB2151A71B805439`

Die aktuelle Zenodo-Dateiparität wurde absichtlich nicht live geprüft. Für
eine spätere Maintenance-Version muss daher ein neuer, exakt gehashter
Releasekandidat definiert werden; diese Prüfung vergibt keine Versionsnummer.

## 4. DE/EN- und Testreadback

- `python -m pytest -q`: 26 Tests grün.
- PDF-Seiten: EN 44, GER 47, Kombi 91.
- Sektionshierarchie: EN/GER je 52 Kommandos, Reihenfolge gleich.
- Bibliografieinventar: EN/GER je 61 `bibitem`-Keys, Sets gleich.
- Aktive Zitationsverwendung: EN 60, GER 59; `Achenbach2001` wird in EN
  zitiert, steht in GER aber nur im Bibliografieinventar.

Damit ist die strukturelle Paarung weitgehend belegt, aber keine vollständige
aktive Zitationsparität. Weil dieses Bündel Paperänderungen ausdrücklich
ausschließt, wird die Abweichung nicht still korrigiert, sondern sperrt die
Release-Readiness.

## 5. Quellen- und Metadatenentscheidungen

Der bereits vorhandene, fremde Bericht
`_results/QUELLENCHECK_KATALOGQUELLEN_2026-06-28.md` bleibt unverändert. Sein
SHA256 ist
`BBFB12C6B70CC029E26C87E4E9C33F86E12072B3A43B0759054F9317F0B33E82`;
Git führt ihn als untracked. Die Entscheidung „privat halten, archivieren,
verwerfen oder integrieren“ gehört zu `DIAG-META-003` / TASKPLAN #338 und ist
nicht Teil dieses Bündels. Dasselbe gilt für den manuellen ORCID-Werkseintrag.

## 6. Verbindliche Gates für einen späteren Release-Lauf

1. Separat autorisierten Live-Readback von GitHub, Zenodo, DOI/Concept DOI und
   den veröffentlichten Dateien durchführen.
2. EN/GER-Zitationsdrift klären und den exakten Releasekandidaten paarweise
   prüfen.
3. Katalogquellen-/ORCID-Disposition unter #338 abschließen.
4. Erst danach mit ausdrücklicher Nutzerentscheidung Versionsnummer,
   Changelog und Releaseumfang festlegen.
5. Tests, Quellen-/Lizenzprüfung, DE/EN-Parität, PDF-Hashes und
   GitHub↔Zenodo-Dateiparität auf genau diesem Kandidaten wiederholen.
6. Push und Upload bleiben bis zur ausdrücklichen Freigabe gesperrt.

Das Projekt bleibt **CLOSED / pausiert / PP-maintenance**. Der Readiness-Check
schließt die lokale Prüfung ab, nicht die offenen fachlichen oder externen
Gates.
