# Stand des Projekts (15.12.2026)

Übergabe-Notiz, damit die Arbeit in einer neuen Sitzung oder mit einem neuen Claude-Konto weitergehen kann.
Dieser Zweig (`estado`) wird nicht auf GitHub Pages veröffentlicht; er enthält nur Quellen und diese Notiz.

**Das Repository ist öffentlich. Hier stehen bewusst keine persönlichen Daten der beratenen Personen**
(keine Antworten, keine Ausweis- oder Aktennummern, keine Adressen, keine Lebensläufe).
Diese Unterlagen hat Christian lokal; er gibt sie bei Bedarf in der neuen Sitzung wieder mit.

## Arbeitsweise

- Christian schreibt Deutsch (oft mit Tippfehlern); Antworten an ihn auf Deutsch.
- Alle Apps für Endnutzer sind auf **Spanisch**, mobil zuerst, je eine einzelne HTML-Datei.
- `main` wird bei jedem Push sofort über GitHub Actions veröffentlicht
  (`https://chammerich.github.io/elmigranteconciente/`). **Vor jedem Push nach `main` Christian fragen.**
- Die Start-`index.html` im Wurzelverzeichnis nicht überschreiben.
- Jede Unterseite trägt `<meta name="robots" content="noindex, nofollow">`.
- Neue Unterseite: Ordner anlegen, in `sw.js` den Pfad in `APARTE` eintragen und `CACHE` hochzählen
  (Stand: `mc-v2-227-e13`).
- Keine Pull Requests, außer Christian bittet darum.
- Fragebögen senden die Antworten am Ende per WhatsApp an Christian (`wa.me/34602877115`);
  bis dahin bleiben sie im Browser des Nutzers.

## Seiten auf `main`

| Pfad | Inhalt | Quelle in `fuentes/` |
|---|---|---|
| `/` | PWA „El Migrante Consciente“ (nicht von hier erzeugt) | – |
| `/entrevista/` | allgemeines Berufsinterview | Datei direkt im Repo |
| `/guia/` | Leitfaden: Padrón, Arbeit, Aufenthalt, Führerscheinumtausch | Datei direkt im Repo |
| `/danny/` | ursprünglicher langer Fragebogen (Beruf + Finanzen), bleibt bestehen | `gen_perfil.py` |
| `/danny-profesional/` | Danny: berufliche Zukunft, 37 Fragen | `gen_danny.py dn_pro.py` |
| `/danny-personal/` | Danny: persönliche Entwicklung, 68 Fragen (inkl. Wohnung in Kolumbien) | `gen_danny.py dn_per.py` |
| `/erick/` | Arbeitssuche; Ergebnis ist ein Prompt für eine KI | `gen_erick.py` |
| `/jaimer/` | Nachfragen | `gen_jaimer.py` |
| `/juan/` | Nachfragen für den Lebenslauf | `gen_juan.py` |
| `/ag-limpieza/` | Website-Entwurf Reinigungsfirma (Expressdienst, Sprachschalter als Attrappe) | `gen_ag.py`, `ag.css`, `ag.js`, `agimg/` |
| `/ag-app/` | Konzept der Verwaltungs-App (de/es/en, Standard es) | `gen_core.py`, `tr.txt`, `keys.json`, `gen3.py` |
| `/ag-preguntas/` | Fragebogen für den Inhaber der Reinigungsfirma, 79 Fragen | `gen_agq.py`, `agq_*` |

## Quellen neu bauen

Die Generatoren enthalten feste Pfade aus der alten Sitzung:
`/tmp/claude-0/s/986611655572/scratchpad/` (Quellen) und `/home/user/interview/` (Ausgabe).
Vor dem ersten Lauf diese Pfade anpassen.

- Alle Fragebogen-Generatoren nehmen `plantilla/perfil-index.html` als Vorlage
  (früher `/home/user/interview/perfil/index.html`) und ersetzen Fragen, Texte und Abschlussseite.
- Jeder Lauf schreibt zwei Fassungen: eine für claude.ai-Artifacts (JSZip und Schrift vom CDN) und
  eine `-web`-Fassung für GitHub Pages (JSZip eingebettet, keine externen Schriften, `noindex`).
  Nach `main` gehört die `-web`-Fassung.
- Beispiel: `python3 gen_danny.py dn_per.py`
- Test: `tdn.js`, `tdn2.js`, `tq.js`, `td.js` (Playwright; klicken die Seiten durch).

## Artifacts im alten Claude-Konto

Sie gehören zum alten Konto und sind von einem neuen Konto aus nicht bearbeitbar.
Maßgeblich sind die Seiten auf GitHub Pages; bei Bedarf im neuen Konto neu veröffentlichen.

## Offene Punkte

- WhatsApp-Versand am Ende der Fragebögen wurde nie auf einem echten Handy getestet.
- `/ag-limpieza/`: Sprachschalter zeigt ES/CA/EN; angeboten war ein Wechsel auf ES/EN/DE.
- `/ag-app/`: Annahmen zu Zahlungsarten und Gebühren im Zahlungsdiagramm sind ungeprüft;
  Übersetzungen (de/en) stammen von Claude und sollten gegengelesen werden.
- `/guia/`: Angaben zu Cl@ve/Zertifikat und Telefon 060 sind ungeprüft.
- Juan Manuel: Lebenslauf Version 3 liegt bei Christian (zwei Fotovarianten). Es fehlen die Antworten
  aus `/juan/` (Arbeitgeber, Orte, Jahre, Schule). Vorschlag offen: Variante mit Kasse und
  Kundenservice an erster Stelle.
- Danny: Antworten zum beruflichen Teil liegen vor; ein 30-Tage-Plan auf Spanisch wurde Christian
  übergeben. Der persönliche Teil ist noch nicht beantwortet. Zugesagt: Lebenslauf umschreiben und
  LinkedIn-Profil vorbereiten, sobald sein Lebenslauf da ist.
- Reinigungsfirma: Antworten auf `/ag-preguntas/` stehen aus.
