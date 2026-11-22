# Zenodo Upload Check 2026-08-01 -- !!!PP__Diagnostic

## Scope

- Projekt: `.LAB/_CLOSED/!!!PP__Diagnostic`
- Checktyp: Zenodo-Live-Status / Upload- und Folgeversionscheck
- Live-Record: `21311927`
- DOI: `10.5281/zenodo.21311927`
- Concept DOI: `10.5281/zenodo.18736725`
- Status: kein Upload, keine neue Version, eine sichere In-place-Metadatenkorrektur

## Auswahlgrund

`!!!PP__Diagnostic` wurde gewählt, weil die jüngsten dedizierten Zenodo-Upload-Checks bereits CRM, RFEP, IUT/abc_forensik, System Medicine und Beal abgedeckt hatten. Für Diagnostic lag zwar ein v7.0-Release und ein Readiness-HOLD vom 2026-07-19 vor, aber kein frischer dedizierter Live-Readback nach der aktuellen Zenodo-Folgeversionsregel. Es gab keine aktive Projekt-Lockdatei; für diesen Lauf wurde ein enger temporärer Lock gesetzt.

## Live-Readback

`paper_publisher.py --list-versions 21311927` bestätigt die Versionskette:

- `7.0` -- Record `21311927`, publiziert 2026-07-11
- `6.1` -- Record `21311264`, publiziert 2026-07-11
- `6.0` -- Record `20467855`, publiziert 2026-05-30
- `5.0` bis `1.0` -- ältere historische Versionen

`paper_publisher.py --get-last-title`, `--get-last-description`, `--get-last-metadata` und `--verify 21311927` wurden ausgeführt. Der finale Verify-Readback meldet:

- Live-Version `7.0`
- Description-Changelog-Invarianten erfüllt
- öffentliche Description-Auslieferung bestätigt

## Metadaten

Der Live-Titel ist korrekt und enthält kein `(DRAFT)`. Die Description beginnt mit der Hauptbeschreibung und nicht mit `DRAFT version. Subject to revisions.`; für diesen Software-/CLOSED-Maintenance-Record ist kein neuer DRAFT-Titelhinweis nötig.

Live-Metadaten nach Korrektur:

- Resource Type: `software`
- License: `cc-by-4.0`
- Language: `eng`
- Creator: Lukas Geiger, ORCID `0009-0005-7296-1534`, Affiliation vorhanden
- Related Identifier: `isSupplementTo https://github.com/um-bruch/multiaxial-diagnostic-system`
- Notes: GitHub-Link ebenfalls auf `https://github.com/um-bruch/multiaxial-diagnostic-system`
- Zenodo revision nach Korrektur: `5`

## Korrektur

Eine sichere In-place-Metadatenkorrektur wurde direkt über den Zenodo-API-Edit-Flow durchgeführt. Die öffentlichen Notes verlinkten noch `https://github.com/research-line/multiaxial-diagnostic-system`, während die kanonische Projekt-URL und der Related Identifier bereits `https://github.com/um-bruch/multiaxial-diagnostic-system` sind. Der Notes-Link wurde auf `um-bruch` umgestellt; kein neuer Version-Record wurde angelegt.

Finaler API-Readback:

- `notes_has_umbruch = True`
- `notes_has_research_line = False`
- Related Identifier bleibt `https://github.com/um-bruch/multiaxial-diagnostic-system`

## Dateien

Live-Dateien sind genau drei PDFs:

- `Review_Multiaxiale_Diagnostik_en.pdf` -- `md5:4beb7975f309f701a842ad9485fb382b`
- `Review_Multiaxiale_Diagnostik_ger.pdf` -- `md5:e16c3cf0a1344381545574db5a0f84aa`
- `Review_Multiaxiale_Diagnostik_kombi.pdf` -- `md5:8398360028c0ccdf65db54ac0c6c803a`

Lokale aktive Upload-Dateien aus `ZENODO_CREDENTIALS.md`:

- `paper/Review_Multiaxiale_Diagnostik_v5_en.pdf` -- `md5:48ff3c71551e9eb2c0c0036044fbe4de`
- `paper/Review_Multiaxiale_Diagnostik_v5_ger.pdf` -- `md5:f6cf3002cb67548a827bd5ffc8103b3b`
- `paper/Review_Multiaxiale_Diagnostik_v5_kombi.pdf` -- `md5:2bb5793bd07dff4b22af010431d31a69`

Damit besteht echte lokale-vs-live-Dateidrift. Diese darf nicht per Metadata-Edit behandelt werden. Falls der lokale aktive Stand veröffentlicht werden soll, braucht es eine echte neue Zenodo-Version mit explizit freier Versionsnummer und neuem `Zenodo Changes`-Block.

## Versions- und Credentials-Befund

Ein technischer Dry-Run mit `--new-version 21311927` ohne freie neue Versionsnummer bricht korrekt ab, weil `ZENODO_CREDENTIALS.md` aktuell noch `Version: 7.0` trägt und v7.0 bereits live existiert. Das ist als Schutzsignal korrekt: Für einen späteren Upload muss zuerst eine echte Folgeversion vorbereitet werden, etwa `7.1` oder eine bewusst gewählte höhere Version, inklusive neuem Changes-Block und frischem Preflight.

## Ergebnis

PASS mit einer sicheren Metadatenkorrektur und dokumentiertem Folgeversionsbedarf. Live-v7.0 ist korrekt identifiziert, Titel/Description/Changelog/Related Identifier/GitHub-Link sind nach Korrektur konsistent, die Live-Dateiliste ist vollständig und nicht überzählig. Die lokalen aktiven PDFs unterscheiden sich vom Live-Record; daher ist der lokale Stand nur als echte neue Version publishbar, nicht als `--modify-last`.
