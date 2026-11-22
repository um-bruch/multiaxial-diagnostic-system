# Stilcheck Fachsprache Deutsch -- 2026-07-27

## Projekt

- Projekt: `!!!PP__Diagnostic`
- Aktiver Satz: `paper/Review_Multiaxiale_Diagnostik_v5_{en,ger}.tex`
- Checktyp: German-Style-Check (Fachsprache, EN->DE-Terminologie, wissenschaftlicher Stil)

## Auswahlbegründung

Vor der Projektauswahl wurden `CHECKED-REGISTRY.md` und `CHECKS-LOG.txt` gelesen. Für `!!!PP__Diagnostic` lag am 2026-07-27 kein frischer German-Style-Check oder eng verwandter Stil-/Übersetzungslauf vor. Der in der Registry dokumentierte Ausschluss betraf einen LLM-Muster-Check am 2026-07-11 und blockiert diesen Sprachlauf nicht.

## Befund

Der aktive deutsche Satz ist insgesamt fachlich tragfähig und eng an die englische Leitfassung gebunden. Korrekturbedarf bestand nur an wenigen klaren Register- und Übersetzungsdrifts:

1. `Goldstandard-Rahmen` war für `reference framework` unnötig stark und wurde zu `Referenzrahmen` zurückgeführt.
2. `geht aber substanziell über diese hinaus` verschob den Ton gegenüber `extends them in a computer-assisted direction`; präzisiert zu `führt sie in computergestützter Richtung weiter`.
3. `objektive Ergänzung zum klinischen Urteil` war für `structured complement to clinical judgment` zu stark; korrigiert zu `strukturierte Ergänzung`.
4. `Korsett zur Stütze` war stilistisch unnötig hart und wich von `supportive framework` ab; geglättet zu `stützender Rahmen`.

## Nicht automatisch geändert

- Die Formulierung `Die klinische Gemeinschaft verlor dabei mehr als sie gewann.` ist pointierter als der übrige Ton des Manuskripts. Sie ist nicht falsch, aber stilistisch zugespitzter als der enge Rest des Textes. Wegen der Regel `nur eindeutige Fehler sofort korrigieren` blieb sie unangetastet und ist höchstens ein Kandidat für einen späteren Feinschliff.

## Verifikation

- `pdflatex -interaction=nonstopmode -halt-on-error Review_Multiaxiale_Diagnostik_v5_ger.tex` erfolgreich.
- `pdflatex -interaction=nonstopmode -halt-on-error Review_Multiaxiale_Diagnostik_v5_en.tex` erfolgreich.
- `python build_kombi_pdf.py --version v5` erfolgreich; Kombi-PDF neu erzeugt.
- PDF-Größen / Seiten:
  - GER: 47 Seiten, 391625 Bytes
  - EN: 44 Seiten, 371915 Bytes
  - Kombi: 91 Seiten, 696772 Bytes
- Textspur-Prüfung mit `pypdf`: `Referenzrahmen`, `strukturierte Ergänzung` und `stützender Rahmen` in GER- und Kombi-PDF vorhanden.
- Deutsche Umlaute in der PDF-Textspur bestätigt (`Ä`, `Ü`, `ä`, `ö`, `ü`, `ß`; kein Mojibake-Befund an den geprüften Stellen).
- LaTeX-Logs ohne harte Fehler; nur bestehende `Underfull \hbox`-Hinweise.

## Ergebnis

PASS nach kleinem Terminologie- und Register-Patch.

## Nächster sinnvoller Schritt

Erneut erst nach substanzieller Manuskriptänderung oder unmittelbar vor einer externen Freigabe/Veröffentlichung stilistisch nachprüfen.
