# Quellencheck Katalogquellen 2026-06-28

Projekt: `!!!PP__Diagnostic` / Multiaxiale Diagnostik
Checktyp: Quellencheck der offenen ICD-/DSM-Katalogquellen aus `TODO.md`

## Scope

Geprüft wurde der neue Planungsblock `Ziel: Vollständige Katalog-Abdeckung (2026-06-27)`.
Die aktive TeX-/PDF-Paperfassung wurde nicht geändert, weil die Fehler im Quellen- und
Importplan lagen, nicht in einer aktiven Paperbibliographie.

## Live-Quellen

- WHO ICD API: `https://icd.who.int/icdapi`
- WHO ICD API Docs v2: `https://icd.who.int/icdapi/docs2/APIDoc-Version2/`
- WHO ICD-11 API License: `https://icd.who.int/docs/icd-api/license`
- WHO ICD-11 Downloads: `https://icd.who.int/dev11/downloads`
- CDC/NCHS ICD-10-CM files: `https://www.cdc.gov/nchs/icd/icd-10-cm/files.html`
- BfArM ICD-10-GM downloads: `https://www.bfarm.de/DE/Kodiersysteme/Services/Downloads/_node.html`
- BfArM ICD-10-GM overview: `https://www.bfarm.de/DE/Kodiersysteme/Klassifikationen/ICD/ICD-10-GM/_node.html`
- PyPI `simple-icd-11`: `https://pypi.org/project/simple-icd-11/`
- PyPI `simple-icd-10-cm`: `https://pypi.org/project/simple-icd-10-cm/`
- PyPI `simple-icd-10`: `https://pypi.org/project/simple-icd-10/`
- PyPI `icd-mappings`: `https://pypi.org/project/icd-mappings/`

## Befunde

- WHO ICD-11 API bleibt die geeignete Primärquelle. Die API-Dokumentation bestätigt die
  linearisierungsbezogenen Endpunkte; die aktuelle Lizenzseite nennt weiter `CC BY-ND 3.0 IGO`.
- WHO ICD-11 Offline-Downloads sind als Fallback plausibel, aber nur mit Beachtung der
  WHO-Lizenzbedingungen.
- CDC/NCHS ist die kanonische Aktualitätsquelle für ICD-10-CM. Die Seite listet aktuell
  `October 1, 2026, ICD-10-CM release` / `ICD-10-CM FY27` und sagt ausdrücklich, dass dieser
  Release den FY26-April-2026-Release ersetzt.
- PyPI-Metadaten per `https://pypi.org/pypi/<package>/json`:
  - `simple-icd-11` Version 1.2.0, Upload 2025-06-10, Klassifier `MIT License`.
  - `simple-icd-10-cm` Version 1.5.0, Upload 2026-02-02, Klassifier `MIT License`; als
    Hilfspaket nutzbar, aber nicht alleinige Aktualitätsquelle fuer den CDC/NCHS-Stand.
  - `simple-icd-10` Version 2.1.1, Upload 2025-01-28, Klassifier `CC0 1.0 Universal`.
    Die alte TODO-Angabe `MIT` war falsch.
  - `icd-mappings` Version 0.6.2, Upload 2026-04-27, Klassifier `MIT License`; die
    Projektbeschreibung nennt ICD-9-CM/ICD-10-CM/CCS-Mappings, aber keinen ICD-11-Crosswalk.
    Die alte TODO-Formel `ICD-9<->ICD-10<->ICD-11` war zu breit.
- BfArM ICD-10-GM 2026 bleibt als deutsche Primärquelle plausibel; der Import muss die
  Download-/Nutzungsbedingungen respektieren und darf nicht als unbeaufsichtigter Paketimport
  behandelt werden.
- DSM-5/DSM-5-TR bleibt rechtlich nur als Grenzfall zu behandeln: keine APA-Kriterien- oder
  Textübernahme; ICD-10-CM-Codes und eigene Beschreibungen bleiben der sichere Weg.

## Korrekturen

Aktualisiert wurde `TODO.md`:

- ICD-10-CM-Plan von statischem `Apr 2026` auf `aktuellen CDC/NCHS-Release automatisch wählen`
  korrigiert.
- `simple-icd-10` von `MIT` auf `CC0/Public Domain` korrigiert.
- `icd-mappings` von angeblichem ICD-11-Mapping auf ICD-9-CM/ICD-10-CM/CCS-Hilfsmappings
  eingegrenzt.
- Pakethelfer wurden von Primärquellen getrennt.
- Zenodo-Gate ergänzt: Bei späterer Paper-/Software-Übernahme dieser Korrekturen muss wegen
  live existierender Zenodo-v6.0-Version eine neue Maintenance-/v7-Version vorbereitet werden.

## Paper- und Upload-Entscheidung

Keine neue Paperversion in diesem Lauf. Grund: Es gab keine TeX-/Bibliographie-Korrektur im
aktiven Paper, sondern eine Korrektur des Implementierungs- und Quellenplans. Daher kein PDF-Build
und kein sofortiger Zenodo-Upload. Der nächste Upload wird erst relevant, wenn die korrigierten
Katalogquellen in Paper oder Software übernommen werden.
