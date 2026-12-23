# Multiaxial Diagnostic Expert System (V10)

> **NACHTRAGS-HINWEIS (Stand 2026-09-27):** Dieses Dokument enthält 10 Inventur-Nachträge. Alle finden: Suche nach `NACHTRAG [`. Schwerste Stufe: WIDERLEGT (Abschnitte „Features“ und „Included Instruments“). Astra-Fachprüfung erfolgt; Abschlussbelege im globalen Fallbericht; CLOSED/pausiert bleibt bestehen.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18736725.svg)](https://doi.org/10.5281/zenodo.18736725)

A research-use-only 6-axis software prototype for structured documentation and coding of psychiatric diagnostic reasoning. It integrates DSM-5-TR, ICD-11, and ICF within one expert-system-style interface, plus a standalone bilingual screening-instrument Testcenter.

**Canonical repository:** [`um-bruch/multiaxial-diagnostic-system`](https://github.com/um-bruch/multiaxial-diagnostic-system). Older `research-line/multiaxial-diagnostic-system` search results are legacy redirects.

| Start here | What to open |
|---|---|
| Understand the model | [`paper/Review_Multiaxiale_Diagnostik_v4_en.pdf`](paper/Review_Multiaxiale_Diagnostik_v4_en.pdf), [`paper/Review_Multiaxiale_Diagnostik_v4_ger.pdf`](paper/Review_Multiaxiale_Diagnostik_v4_ger.pdf), and the DOI record |
| Run the main prototype | `streamlit run _data/multiaxial_diagnostic_system.py` |
| Run the Testcenter | `python _data/testcenter/app.py` |
| Check the safety boundary | [`NOTICE`](NOTICE) and [`SECURITY.md`](SECURITY.md) |
| Give citation metadata to tools | [`CITATION.cff`](CITATION.cff) and [`llms.txt`](llms.txt) |

**Search context:** um-bruch multiaxial diagnostic system, multiaxial psychiatric documentation prototype, DSM-5-TR ICD-11 ICF integration, 6-axis diagnostic reasoning model, research-use-only mental-health informatics, Streamlit psychiatric documentation, Flask screening-instrument Testcenter, not-a-medical-device psychiatric research software.

> ⚠️ **Kein Medizinprodukt / Not a Medical Device**
>
> Das multiaxial-diagnostic-system ist **kein Medizinprodukt** im Sinne der MDR
> (EU) 2017/745, **nicht klinisch validiert**, **nicht durch BfArM oder eine
> Benannte Stelle geprüft**, **nicht zertifiziert**. Es ist ein Softwareentwurf
> zur Erforschung von strukturierter Dokumentation und Kodierung diagnostischer
> Prozesse (6-Achsen-Modell, DSM-5-TR / ICD-11 / ICF-Integration) zu
> **Lehr-, Forschungs- und Softwareentwicklungszwecken**.
>
> - **Keine Diagnose.** Ausgaben sind strukturierte Kodierungsvorschläge, keine klinischen Diagnosen.
> - **Keine Therapieempfehlung.**
> - **Keine klinische Entscheidungsunterstützung** im Sinne der MDR-Zweckbestimmung.
>
> Diagnose und Behandlungsentscheidung bleiben qualifizierten Fachleuten
> vorbehalten (Ärztinnen/Ärzte, Psychotherapeutinnen/Psychotherapeuten).
>
> Unentgeltliche Open-Source-Schenkung. Haftung auf Vorsatz und grobe
> Fahrlässigkeit beschränkt (§ 521 BGB). Nutzung auf eigenes Risiko.
>
> *The multiaxial-diagnostic-system is **not a medical device** within the
> meaning of the EU MDR 2017/745, **not clinically validated**, **not reviewed
> or certified** by BfArM or any Notified Body. It is a software prototype
> for teaching, research, and software-engineering purposes exploring the
> structured documentation and coding of diagnostic reasoning. Outputs are
> structured coding proposals, not diagnoses, therapy recommendations, or
> clinical decision support in the regulatory sense. Diagnosis and treatment
> decisions remain reserved for qualified professionals.*

> **For qualified mental health professionals only.** This tool supports but does not replace clinical judgment. See the full legal notice in [`NOTICE`](NOTICE) and section *Legal Notice* below.

<img src="_data/screenshot.jpg" alt="Multiaxial Diagnostic System - Gatekeeper Interface" width="700">

## Overview

This system addresses the structural gap left by the abolition of the multiaxial system in DSM-5 (2013). It provides a comprehensive, multi-professional diagnostic framework with innovations that go beyond any previous classification system.

### The 6-Axis Model

| Axis | Name | Sub-axes | Primary Profession |
|------|------|----------|-------------------|
| I | Mental Health Profiles | Ia-Ij (10 sub-axes) | Psychologist / Psychiatrist |
| II | Biography & Development | Personality (PID-5), Education, IQ | Psychologist |
| III | Medical Synopsis | IIIa-IIIm (13 sub-axes, symmetric to Axis I) | Physician |
| IV | Environment & Functioning | ICF, WHODAS 2.0, GAF, GdB, CFI | Social Worker |
| V | Integrated Condition Model | 3P/4P Case Formulation | Interdisciplinary Team |
| VI | Evidence Collection & Data-Integrity Layer | Evidence Matrix, CAVE pattern notifications, Symptom Timeline | All Professions |

### Key Innovations

- **Formal Coverage Analysis** (Ii/IIIi): Set-based metric C(S) = |explained| / |total symptoms| plus percentage-based symptom-diagnosis matrix identifying unexplained symptoms

> **NACHTRAG [P 2026-09-27] — PRÄZISIERT**
> Die Kennzahl ist ein unkalibrierter, hypothesengenerierender Audit-Index; weder Diagnosevollständigkeit noch Genauigkeit oder Patientennutzen sind damit belegt. Fehlende Angaben, Dubletten, Provenienz und Leakage brauchen getrennte Kontrollen; die Mengenquote ist nicht ohne Weiteres identisch mit der im v5-Paper definierten heuristischen Gewichtsmittelung.
> **Beleg:** `BEWEISNOTIZ.md` §„Inventur WS-N042“; `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N042.md` P2.
- **Symmetric Axis I/III Architecture**: Identical structural tools for psychologists and physicians
- **PRO/CONTRA Evidence Evaluation**: Structured evidence for/against each diagnosis with confidence estimation
- **CAVE pattern-based notifications**: Cross-axis rule-based notifications (drug-interaction patterns, lab artifacts, contraindication patterns) — *no automated clinical risk assessment*
- **Prioritized Investigation Plan**: 3-tier system (Urgent / Important / Monitoring)

> **NACHTRAG [P 2026-09-27] — IRREFÜHREND**
>
> Die gemeinsame Vier-Wochen-Kategorie im aktuellen v5-Paper darf nicht auf akute Suizidgefahr oder medizinische Notfälle übertragen werden. Bei akuter Gefährdung ist unverzügliche fachliche Einschätzung und gegebenenfalls Notfallversorgung nötig; reguläre Abklärungsfristen setzen voraus, dass keine akute Gefährdung besteht. Eine Suizidalitätsabklärung allein bezeichnet noch nicht in jedem Fall einen akuten Notfall. Der Forschungsprototyp besitzt damit keine validierte Triage oder klinische Freigabe.
>
> **Beleg:** .RESEARCH/_inventur/global/berichte/INVENTUR-WS-N042-ASTRA.md#F15; v5EN324/v5GER332, translations.json:507/1197; NICE NG222, §1.2.8–1.2.9.
- **Longitudinal Symptom Timeline**: Tracking onset, status, and therapy response over time
- **HiTOP Spectra**: Automatically computed from Cross-Cutting screening results

> **NACHTRAG [P 2026-09-27] — PRÄZISIERT**
> Automatische Berechnung bezeichnet hier einen heuristischen Profil-/Visualisierungspfad, kein validiertes HiTOP-Messinstrument. Die Wiederverwendung von Cross-Cutting-Domänen und max()-Proxys belegt weder Konstruktvalidität noch eine klinisch kalibrierte Zuordnung.
> **Beleg:** `BEWEISNOTIZ.md` §„Inventur WS-N042“; `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N042-TERRA.md` D005/6.
- **6-Step Gatekeeper Logic**: Implementing First's (2024) gold-standard differential diagnosis sequence

> **NACHTRAG [P 2026-09-27] — PRÄZISIERT**
> Der vorhandene historische Review stützt höchstens eine Ausrichtung an der Makrosequenz, nicht eine vollständige Übernahme oder Validierung des lokalen Prototyps. Der nötige Buchkontext von First2024 wurde in dieser Inventur nicht geprüft; der Goldstandard-Anspruch bleibt deshalb unverifiziert und darf keine klinische Gültigkeit weitergeben.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N042-LUNA.md` MC10/D004; `_results/REVIEW_CHAIN_Step7_abschluss.md` Makrosequenz-Qualifizierung.
- **11 Disorder Modules**: Complete screening-to-diagnosis coverage via hierarchical state machine

> **NACHTRAG [P 2026-09-27] — PRÄZISIERT**
> Die Modul-/Workflowstruktur ist kein Nachweis vollständiger diagnostischer Abdeckung, korrekter individueller Diagnosen oder klinischer Validierung. Die vorhandenen System- und Pilotgates bleiben offen; „complete“ darf nicht als abgeschlossene klinische Leistung übernommen werden.
> **Beleg:** `BEWEISNOTIZ.md` §„Inventur WS-N042“/„Aktuelle Manuskript-Nachzüge“; `PROJEKTPLAN.md` Claim-Ceiling.

## Scientific Paper

The theoretical foundation and clinical rationale for this system are described in the accompanying preprint:

> **Geiger, L.** (2026). *An Integrated Multiaxial Model for Computer-Assisted Psychiatric Diagnosis: Synthesis of DSM-5-TR, ICD-11, and ICF in a 6-Axis Expert System.* Zenodo. [https://doi.org/10.5281/zenodo.18736725](https://doi.org/10.5281/zenodo.18736725)

The preprint is available in English, German, and a combined bilingual edition:
- [`paper/Review_Multiaxiale_Diagnostik_v4_en.pdf`](paper/Review_Multiaxiale_Diagnostik_v4_en.pdf) -- English
- [`paper/Review_Multiaxiale_Diagnostik_v4_ger.pdf`](paper/Review_Multiaxiale_Diagnostik_v4_ger.pdf) -- German
- [`paper/Review_Multiaxiale_Diagnostik_v4_kombi.pdf`](paper/Review_Multiaxiale_Diagnostik_v4_kombi.pdf) -- combined bilingual edition

> **NACHTRAG [P 2026-09-27] — ÜBERHOLT**
> Die v4-Rootverweise oben sind veraltet; der lokale Bestand führt aktuell `paper/Review_Multiaxiale_Diagnostik_v5_en.pdf`, `paper/Review_Multiaxiale_Diagnostik_v5_ger.pdf` und `paper/Review_Multiaxiale_Diagnostik_v5_kombi.pdf`. Lokaler v5-Bestand ist nicht automatisch identisch mit dem öffentlichen Release; die Inventur ändert oder veröffentlicht keine PDFs.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N042-MANIFEST.json` L0; `TODO.md` Zenodo Upload Check2026-08-01 und offener Paritäts-/Release-HOLD.

### Data-Integrity & Input-Validation Layer (V10)

- **XSS Protection**: All user-supplied data HTML-escaped before rendering
- **GAF Deprecation Notice**: DSM-5 replaced GAF with WHODAS 2.0; system shows deprecation warning
- **Professional-Use Disclaimer**: Sidebar warning for qualified personnel only
- **Robust Input Parsing**: Likert scale extraction with fallback handling
- **Full Bilingual Coverage**: All UI strings (584 keys DE/EN) via `translations.json`, no hardcoded strings

## Diagnostic Testcenter (NEW)

A standalone web application for digital administration of all 16 validated screening instruments referenced in the paper. Supports both **remote client assessment** (link sharing) and **pen & paper** (print-friendly PDFs).

### Features

- **26 validated instruments** -- the original adult/core set plus 10 expansion instruments for child/adolescent, bipolar, drug-use, and extended cross-cutting screening; all publicly documented in the repo and available bilingually (DE/EN), with translation-status notes where official German wording is not available

> **NACHTRAG [P 2026-09-27] — PRÄZISIERT**
> Die Zahl26 beschreibt vorhandene JSON-Definitionen, nicht26 validierte lokale digitale Implementierungen oder validierte deutsche Arbeitsübersetzungen. Validierung der Originalinstrumente überträgt sich nicht automatisch auf diese Übersetzungen, Auswertungswege und das Gesamtsystem.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N042-TERRA.md` §„Dispatcher-Gegenfälle“; `_data/testcenter/tests/itq.json` und `mdq.json` `_translation_note`.
- **Automatic scoring** with severity classification, color-coded thresholds, and clinical action guides

> **NACHTRAG [P 2026-09-27] — WIDERLEGT**
> Als pauschale Funktionszusage für alle26 Definitionen trägt dies nicht: acht Methoden fehlen im Dispatcher, und MDQ wird fälschlich über den ITQ-Pfad als CPTSD ausgewertet. Außerdem liefert ein leerer PHQ9-Antwortsatz dasselbe Objekt wie neun Nullantworten einschließlich „Keine Behandlung erforderlich“; das ist ein reproduzierter technischer Fehler, kein klinisches Ergebnis.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N042-TERRA.md` §„Sol-Verifikation“ (zwei reine Scorer-Gegenfalltests in isolierter Kopie, Exit0).
> **NACHTRAG [C 2026-11-22] — PRÄZISIERT**
> Seit 2026-11-22 arbeitet der Scorer fail-closed: leere, unvollständige oder ungültige Antworten ergeben `incomplete`/`invalid` statt „Keine Behandlung erforderlich“ (fehlende Antworten werden nie als 0 gewertet); MDQ hat eine eigene Regel (≥ 7 von 13 + Clustering + mäßige/schwere Beeinträchtigung, Item 15 wird erfasst) und läuft nicht mehr über den ITQ-Pfad. Weiterhin nicht auswertbar (`not_implemented`): CRAFFT, CRIES-8, DAST-10, DSM-5-XC Parent, RCADS-25, SCARED-C, SDQ-Self, SNAP-IV-26. Das ist technische Korrektheit eines Forschungsprototyps, keine klinische Validierung.
> **Beleg:** `tests/test_testcenter_scoring.py`, `tests/test_testcenter_security.py` (61 Tests grün, Mac-Lauf 2026-11-22); Sicherung der Vorfassung unter `_archive/vor_inventur_fix_2026-11-22/`.
- **Test batteries**: Send multiple tests as a package -- client receives one link and works through all tests sequentially with progress tracking
- **Link sharing**: Clinician creates session → generates token URL → sends to client → client fills out remotely → clinician views results
- **Print-friendly output**: Single tests or bundles as printable HTML (pen & paper), with patient header, scoring tables, and references
- **Critical item alerts**: Suicidality screening (PHQ-9 Item 9, C-SSRS) triggers immediate warnings with emergency resources
- **REST API**: Full JSON API for programmatic integration (`/api/tests`, `/api/results/<token>`, `/api/score`)
- **Integration with main system**: Cross-Cutting screening in the Streamlit app (Gate 5) links directly to the Testcenter for recommended Level-2 instruments

### Testcenter Quick Start

```bash
cd _data/testcenter
pip install flask
python app.py
# → http://localhost:5050
```

> **Sicherheitsvorgaben (seit 2026-11-22):** Der Testcenter bindet standardmäßig nur an `127.0.0.1` und erzeugt ohne `TESTCENTER_SECRET` pro Start ein Zufallsgeheimnis. Ein Start auf einer anderen Adresse (`TESTCENTER_HOST`) verlangt ein gesetztes `TESTCENTER_SECRET` und keinen Debug-Modus, sonst verweigert `app.py` den Start (Ausnahme nur für isolierte Tests: `TESTCENTER_ALLOW_INSECURE=1`). Fehlt das Modul `disclaimer`, startet die App nicht (nur Tests: `TESTCENTER_ALLOW_NO_DISCLAIMER=1`). Session-Links sind Bearer-Token (128 Bit); es gibt keine Benutzeranmeldung. Für nicht-lokalen Betrieb gehört Authentifizierung und TLS davor. Fehler liefern keine Stacktraces an den Client.

### Included Instruments

> **Item wording:** For SDQ (self-report), WHODAS 2.0, RCADS-25, MDQ, CRAFFT 2.1+N, DAST-10, DSM-5 XC Parent, PID-5-BF, CRIES-8, AQ-10, C-SSRS, ISI, OCI-R, PQ-16, SCARED-C, SSS-8, SCOFF, SNAP-IV-26 and PHQ-A, the repository contains only numbers, answer values and scoring, not the questions themselves. The same applies to the WHODAS, PID-5 and DSM-5 cross-cutting forms in the main application. Use the publisher's original form and enter the answers. See `_data/testcenter/NOTICE.md`.

| Instrument | Items | Domain | Axis | Scoring |
|-----------|-------|--------|------|---------|
| PHQ-9 | 9 | Depression | I | Sum (0-27), cutoff ≥10 |
| GAD-7 | 7 | Anxiety | I | Sum (0-21), cutoff ≥10 |
| PCL-5 | 20 | PTSD (DSM-5) | I | Sum + DSM-5 clusters |
| ITQ | 18 | PTSD/CPTSD (ICD-11) | I | ICD-11 algorithm + impairment |
| PQ-16 | 16 | Psychosis risk | I | Endorsement + distress |
| ASRS v1.1 Screener | 6 | ADHD | I | Threshold count |
| AQ-10 | 10 | Autism spectrum | I | Directional sum |
| AUDIT | 10 | Alcohol use | I | Sum (0-40), 3 subscales |
| C-SSRS | 6 | Suicidality | I | Risk classification |
| OCI-R | 18 | OCD | I | Sum + 6 subscales |
| SSS-8 | 8 | Somatic symptoms | I | Sum (0-32) |
| DES-II | 28 | Dissociation | I | Mean (0-100%) |
| SCOFF | 5 | Eating disorders | I | Sum (0-5) |
| ISI | 7 | Insomnia | I | Sum (0-28) |
| PID-5-BF | 25 | Personality traits | II | 5 domains → HiTOP |
| WHODAS 2.0 | 12 + 3 impact items | Functioning | IV | 12-item sum + impact-day fields |

> **NACHTRAG [P 2026-09-27] — WIDERLEGT**
> Die drei H1–H3-Impact-Items liegen in `impact_items`, werden aber von Formular und POST-Sammlung, die ausschließlich `items` verarbeiten, nicht erfasst. Der Scorer implementiert die einfache0–48-Summe, nicht die in der JSON-Konfiguration ebenfalls beschriebene komplexe IRT-Auswertung.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N042-TERRA.md` D005/4 und Sol-Verifikation; `_data/testcenter/templates/test_form.html:30`, `app.py:433`, `scoring.py` `_score_simple_sum`.
> **NACHTRAG [C 2026-11-22] — PRÄZISIERT**
> Formular und POST-Sammlung erfassen die optionalen Impact-Tage H1–H3 jetzt (Feld `impact_H1…H3`); sie werden getrennt berichtet (`details.impact_days`) und gehen nie in die 0–48-Summe ein. Die komplexe IRT-Auswertung ist weiterhin NICHT implementiert (`details.irt_scoring = not_implemented`); es gilt nur die einfache Summe.
> **Beleg:** `_data/testcenter/scoring.py` `_score_simple_sum`, `tests/test_testcenter_scoring.py::test_whodas_impact_items_stay_outside_score_and_irt_is_flagged`.
| PHQ-A | 9 | Adolescent depression | I | Sum (0-27), adolescent cutoff |
| RCADS-25 | 25 | Child/adolescent anxiety + depression | I | T-score based |
| SCARED-C | 41 | Child anxiety | I | Sum with dimensional interpretation |
| SDQ Self | 25 | Psychosocial screening | I | Total difficulties + subscales |
| DSM-5 XC Parent | 25 | Child/adolescent cross-cutting | I | Domain triage thresholds |
| SNAP-IV-26 | 26 | Child/adolescent ADHD | I | Subscale means |
| CRAFFT 2.1+N | 10 | Adolescent substance use | I | Part A + CRAFFT + nicotine |
| CRIES-8 | 8 | Child PTSD screening | I | Sum cutoff |
| DAST-10 | 10 | Drug use problems | I | Sum (0-10) |
| MDQ | 14 | Bipolar spectrum screening | I | Symptom count + co-occurrence |

## Classification Catalogues: ICD-10, ICD-10-CM, ICD-11

The system keeps **no private copy** of the ICD classifications. Maintaining a
hand-typed catalogue inside the repository would create a second, silently
diverging source of truth — the classic failure mode of clinical coding tools.
Instead, `_data/icd_modules.py` **binds established external catalogue modules**
behind one uniform provider interface.

| Catalogue | Bound via | Data licence | Mode |
|---|---|---|---|
| **ICD-10** (WHO 2019) | `simple-icd-10` | Public domain (CC0) | Offline |
| **ICD-10-CM** (US) | `simple-icd-10-cm` | Public-domain CDC/NCHS data, MIT wrapper | Offline |
| **ICD-11** (WHO) | `simple-icd-11` → official WHO ICD-API | CC BY-ND 3.0 IGO | **Online, credential-gated** |

Two properties are deliberate:

**Graceful degradation.** A missing package or a missing WHO credential never
raises. The provider reports `available == False` with a human-readable reason,
and the application falls back to the bundled psychiatric seed catalogue in
`diagnostic_codes.db`.

**Provenance is explicit.** Every answer carries its source, licence, module and
release. The UI states which catalogue actually answered. A coding proposal whose
origin cannot be named is not a usable coding proposal.

The verification result is deliberately **tri-state**, because the distinction is
clinically load-bearing:

- `verified` — the external catalogue confirms the code
- `not_found` — the catalogue is bound and does **not** know this code
- `unavailable` — we could not ask the catalogue

Collapsing `unavailable` into `not_found` would let an unverifiable code look
refuted; collapsing it into `verified` would be worse. The system never does either.

### Enabling ICD-11 (WHO ICD-API)

ICD-11 is served by the WHO's authoritative live API and requires free OAuth2
credentials. Register at <https://icd.who.int/icdapi>, then:

```bash
export WHO_ICD_CLIENT_ID=...
export WHO_ICD_CLIENT_SECRET=...
```

Without credentials the ICD-11 binding stays unavailable **by design** and the app
keeps working offline against the seed catalogue. It does not guess codes.

Inspect the current bindings at any time:

```bash
python _data/icd_modules.py     # prints the capability/provenance report as JSON
```

In the app: sidebar → **Catalogue bindings (ICD)** / **Katalog-Anbindung (ICD)**.

## Tech Stack

- **Diagnostic System UI**: Streamlit
- **Testcenter UI**: Flask + Bootstrap 5 + Jinja2
- **Decision Engine**: `transitions` (Hierarchical State Machine)
- **Visualization**: Plotly (PID-5 + HiTOP radar charts)
- **Classification Catalogues**: external module bindings (`simple-icd-10`, `simple-icd-10-cm`, `simple-icd-11` → WHO ICD-API)
- **Data Storage**: SQLite (psychiatric seed catalogue + test sessions)
- **Internationalization**: Bilingual (German/English) via `translations.json` (688 keys per language)

## Installation

```bash
# Main diagnostic system
pip install -r _data/requirements.txt

# or explicitly:
pip install streamlit plotly pandas transitions anytree
pip install simple-icd-10 simple-icd-10-cm simple-icd-11   # catalogue bindings

# Testcenter (separate)
pip install flask
```

## Usage

```bash
# Main diagnostic system (clinician interface)
streamlit run _data/multiaxial_diagnostic_system.py

# Testcenter (patient-facing + clinician admin)
python _data/testcenter/app.py
```

## Project Structure

```
paper/                                       # Scientific preprint (EN + DE + .bib)
_data/multiaxial_diagnostic_system.py        # Main application (V10, ~2850 lines)
_data/translations.json                      # Bilingual i18n (661 keys DE/EN)
_data/build_code_database.py                 # Diagnostic code database builder
_data/diagnostic_codes.db                    # Pre-built code database (ICD-11/DSM-5-TR/ICF)
_data/requirements.txt                       # Python dependencies
_data/testcenter/                            # Diagnostic Testcenter (Flask web app)
    app.py                                   #   Main application
    scoring.py                               #   Scoring engine (9 methods)
    config.py                                #   Configuration
    tests/                                   #   26 test definitions (JSON, bilingual)
    templates/                               #   HTML templates (Bootstrap 5)
    static/                                  #   CSS + JavaScript
_results/Konzept_Dimensionale_Integration.md # Dimensional integration concept (DE)
_results/Ausbauplan_Prototyp_V9.md           # Development roadmap (DE)
_results/QUELLENCHECK_2026-05-27.md          # Source-verification report for paper v4
_results/QUELLENCHECK_2026-05-01.md          # Source-verification report for paper v3
```

## Development Roadmap

See [Ausbauplan_Prototyp_V9.md](_results/Ausbauplan_Prototyp_V9.md) for the full roadmap.

**Completed (Sprint 1 / V9 + V9.1):**
- Ii/Ij swap (coverage before investigation)
- HiTOP spectra from Cross-Cutting data
- Symmetric Axis III (13 sub-axes)
- PRO/CONTRA evidence evaluation with confidence
- Formal + quantitative coverage analysis with metrics
- Prioritized investigation plan (3-tier)
- CAVE pattern-based notifications
- Longitudinal symptom timeline
- Extended medication form (IIIm)
- Full JSON export
- XSS protection (html escaping)
- WHODAS 2.0 domain score persistence
- GAF deprecation notice
- Professional-use disclaimer
- Full i18n coverage (no hardcoded strings)
- Robust Likert scale parsing

**Completed (Sprint 2 / V10):**
- Axis V P1-P4 structured coding (source axis + evidence level per factor)
- Pathophysiological causal model (genetic-neurobiological / psychological-developmental / environmental-situational)
- Therapy resistance tracking (treatment attempts, response rates, switch reasons)
- CGI-S / CGI-I outcome parameters with longitudinal tracking
- Session auto-save / data persistence (JSON-based save & load)

**Completed (Sprint 3 / V10.1 -- Testcenter):**
- Diagnostic Testcenter: standalone Flask web app with 26 validated instruments

> **NACHTRAG [P 2026-09-27] — PRÄZISIERT**
> „Completed“ dokumentiert hier den früheren Ausbau-/Definitionsstand, nicht vollständige Auswertungsfunktion oder klinische Validierung aller26 lokalen Fassungen. Die heutigen Dispatcher-, Missingness- und Instrumentenrouting-Gegenfälle sperren eine solche Übernahme bis zur gezielten Reparatur und unabhängigen Prüfung.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N042-TERRA.md` §„Dispatcher-Gegenfälle“ und `BEWEISNOTIZ.md` §„Inventur WS-N042“.
- Bilingual test definitions (DE/EN) with complete item content and scoring
- Test batteries: multiple tests as a single client link
- Print-friendly output for pen & paper administration
- Automatic scoring with 9 scoring methods (sum, mean, algorithm, classification, etc.)
- REST API for programmatic integration
- Cross-Cutting → Testcenter integration (Gate 5 links to recommended instruments)
- Session management with token-based link sharing and deletion

**Next (Sprint 4):**
- Multi-professional role model (login/role-based axis access)
- Automated coverage analysis (cross-cutting to diagnosis mapping)
- Comorbidity rules (automated warnings)
- HSM disorder modules (11 structured modules)

## Citation

If you use this system in your research, please cite:

```bibtex
@article{geiger2026multiaxial,
  title={An Integrated Multiaxial Model for Computer-Assisted Psychiatric Diagnosis},
  author={Geiger, Lukas},
  year={2026},
  doi={10.5281/zenodo.18736725},
  publisher={Zenodo}
}
```

## License

- **Software** (code, templates, scoring engine): [MIT License](LICENSE)
- **Scientific papers** (`paper/`): [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Test instruments** (`_data/testcenter/tests/`): Each instrument under its original license (Public Domain, WHO, APA, etc.) -- see [`_data/testcenter/NOTICE.md`](_data/testcenter/NOTICE.md)

## Author

**Lukas Geiger** -- Independent Researcher, Bernau, Germany

*AI-assisted development: Claude Opus 4.6 (Anthropic), Gemini (Google DeepMind), Copilot (Microsoft)*

> ⚠️ **Rechtlicher Hinweis / Legal Notice**
>
> Dieses Projekt ist **kein Medizinprodukt** im Sinne der MDR (EU) 2017/745 / IVDR (EU) 2017/746. Es ist **nicht klinisch validiert**, **nicht durch BfArM oder eine Benannte Stelle geprüft**, **nicht zertifiziert**. Es verarbeitet Daten ausschließlich zu Forschungs- und Softwareentwicklungszwecken. Eine klinische oder diagnostische Nutzung ist ausdrücklich **nicht** die Zweckbestimmung. Entscheidungen über Diagnose und Therapie bleiben qualifizierten Fachpersonen vorbehalten.
>
> This project is **not a medical device** within the meaning of MDR (EU) 2017/745 / IVDR (EU) 2017/746. It is **not clinically validated**, **not approved by BfArM or any Notified Body**, **not certified**. Data is processed exclusively for research and software development purposes. Clinical or diagnostic use is explicitly **not** the intended purpose. Decisions about diagnosis and therapy remain reserved for qualified professionals.
>
> Unentgeltliche Open-Source-Schenkung (§§ 516 ff. BGB). Haftung auf Vorsatz und grobe Fahrlässigkeit beschränkt (§ 521 BGB). Nutzung auf eigenes Risiko. / Unpaid open-source donation. Liability limited to intent and gross negligence. Use at own risk.

