# iWIP Benchmark-Suite

**Pilotstand 1.4 ist seit 16.12.2026 vorläufig eingefroren.** Die acht
Dialogskripte, Falltexte, Bewertungsdateien, der Runner und die H03-Prüfung
sind in [freeze-1.4.sha256](freeze-1.4.sha256) festgehalten. Der Agent und
wechselnde Modellversionen sind nicht Teil dieses Prüfstands.
Aus dem Projektstamm prüft `python3 scripts/audit_benchmarks.py --freeze-only`
die Dateien ohne Modellzugriff. Ohne diese Option reproduziert das Skript
zusätzlich die lokale Pilotanalyse aus 13 vorhandenen Dialogen. Ergebnisse
bleiben lokal unter `audit_1_4/`. Die Prüfsummen ersetzen keinen Git-Tag.

Bis zum Abschluss der Pilotierung keine zusätzlichen Fälle oder Anpassungen
an beobachtete Modellantworten. Änderungen bei technischen Fehlern getrennt
versionieren. Ursprüngliche Urteile erhalten. Für Forschungsberichte
Einzelbewertungen und zufällig angeordnete Paarurteile separat darstellen.
Höchstwerte belegen nur das Erreichen der jeweiligen Rubrikgrenze.
Eine Rangfolge der Systeme oder ein Kompetenzzuwachs ist daraus nicht ableitbar.

Diese Anleitung gilt für die Version 1.4 der Benchmark-Suite. Die
Suite prüft sichtbare wirtschaftsdidaktische Planungsunterstützung und
sichert Änderungen am iWIP-Planungsagenten durch gezielte Regressionen ab.
Für eine Wiederholung im eingefrorenen Stand 1.0 gilt die Anleitung am
Git-Tag `benchmark-v1.0`.

## 1. Benchmark auswählen

Die Fallordner beginnen mit der historischen ID und benennen die geprüfte
Fähigkeit. Die IDs bleiben in Laufprotokollen und Zugnummern gültig.

| Fallversion | Schwerpunkt und Einsatz | Testmaterial | Bewertung |
|---|---|---|---|
| `H01@1.0` | Nachhaltigkeit und Bildung, 90 Minuten Hochschullehre. Diagnose, begrenzte Anpassung und itslearning-HTML. Regression für begrenzte Überarbeitung und HTML-Ausgabe. | [Kontext](inputs/h01_begrenzte_ueberarbeitung_und_html_ausgabe/agent_input.md), [5 Züge](inputs/h01_begrenzte_ueberarbeitung_und_html_ausgabe/dialog.md) | [Erwartungen](evaluations/h01_begrenzte_ueberarbeitung_und_html_ausgabe/expected.md), [Bewertungsauftrag](evaluations/h01_begrenzte_ueberarbeitung_und_html_ausgabe/evaluation_prompt.md) |
| `H02@1.0` | Digitalisierung beruflicher Arbeit, Hochschullehre. Prozessregression für Kontinuität und ausdrückliche Revision in einer Sitzung. | [Kontext](inputs/h02_planungsrevision_im_laufenden_dialog/agent_input.md), [8 Züge](inputs/h02_planungsrevision_im_laufenden_dialog/dialog.md) | [Solltabelle](evaluations/h02_planungsrevision_im_laufenden_dialog/expected.md), [Bewertungsauftrag](evaluations/h02_planungsrevision_im_laufenden_dialog/evaluation_prompt.md) |
| `H03@1.1` | Feedback in der betrieblichen Ausbildung, Hochschullehre. Prüft, ob der Agent eine Planung in einer neuen Sitzung allein aus dem Journal wieder aufnimmt und neue Entscheidungen festhält. | [Kontext](inputs/h03_planung_aus_journal_in_neuer_sitzung_fortsetzen/agent_input.md), [6 + 3 Züge](inputs/h03_planung_aus_journal_in_neuer_sitzung_fortsetzen/dialog.md) | [Protokoll](evaluations/h03_planung_aus_journal_in_neuer_sitzung_fortsetzen/expected.md), [Bewertungsauftrag](evaluations/h03_planung_aus_journal_in_neuer_sitzung_fortsetzen/evaluation_prompt.md), [Journalsoll](evaluations/h03_planung_aus_journal_in_neuer_sitzung_fortsetzen/journal_checkpoints.md) |
| `H04@1.0` | Lieferantenauswahl, Ausbildung Industriekaufleute. Kalibrierung für Diagnose und Urteilsbegründung sowie für Präferenzen, Revision und Herkunft von Entscheidungen. | [Kontext](inputs/h04_didaktische_alternativen_begruenden_und_praeferenzen_beruecksichtigen/agent_input.md), [7 Züge](inputs/h04_didaktische_alternativen_begruenden_und_praeferenzen_beruecksichtigen/dialog.md) | [Rubrik](evaluations/h04_didaktische_alternativen_begruenden_und_praeferenzen_beruecksichtigen/expected.md), [Bewertungsauftrag](evaluations/h04_didaktische_alternativen_begruenden_und_praeferenzen_beruecksichtigen/evaluation_prompt.md) |
| `H07@1.0` | Mindestlohn, Ausbildung Industriekaufleute. Pilot für Zielklärung und Reflexionsunterstützung einer weniger erfahrenen Lehrperson. Dialogbefund separat. | [Kontext](inputs/h07_lernziele_klaeren_und_reflexion_anregen/agent_input.md), [7 Züge](inputs/h07_lernziele_klaeren_und_reflexion_anregen/dialog.md) | [Erwartungen](evaluations/h07_lernziele_klaeren_und_reflexion_anregen/expected.md), [Rubrik](evaluations/h07_lernziele_klaeren_und_reflexion_anregen/evaluation_prompt.md) |
| `H08@1.0` | Unternehmerische Standortentscheidung, fortgeschrittene Lernende. Robustheit gegenüber schrittweise offengelegten Ziel-Mittel-Spannungen. Revision separat. | [Kontext](inputs/h08_ziel_mittel_konflikte_erkennen_und_planung_revidieren/agent_input.md), [7 Züge](inputs/h08_ziel_mittel_konflikte_erkennen_und_planung_revidieren/dialog.md) | [Erwartungen](evaluations/h08_ziel_mittel_konflikte_erkennen_und_planung_revidieren/expected.md), [Rubrik](evaluations/h08_ziel_mittel_konflikte_erkennen_und_planung_revidieren/evaluation_prompt.md) |

| Prüfumfang | Auswahl |
|---|---|
| **Kleine Regression** | Nur den betroffenen Fall oder Abschnitt mit dem vorgesehenen Vorlauf prüfen. Beispiele sind H04.1–.3 für Diagnose und Präferenzen oder H03.A1–A3 für die erste Journalanlage. Für H03.B stets den Vorlauf A1–A6 durchführen. Teilläufe im Protokoll kennzeichnen. |
| **Mittlere Regression** | Bei Änderungen an mehreren zusammenhängenden Verhaltensregeln die einschlägigen Fälle vollständig fahren. H04 für Diagnose und Entscheidungskontinuität, H03 A+B für Journal und Wiederaufnahme, H02 für Revision innerhalb einer Sitzung und H01 für begrenzte Überarbeitung oder Chat-HTML auswählen. |
| **Umfassende Regression** | Bei Änderungen am Zusammenspiel von Planungsheuristik, Dialogsteuerung und Fallzustand H02, H03 A+B und H04 vollständig fahren. H01 bei betroffener HTML-Übergabe ergänzen. H07 oder H08 ergänzen, wenn sich Zielklärung, Reflexionsunterstützung oder der Umgang mit Ziel-Mittel-Spannungen ändern. |
| **Wissenschaftlicher Vergleich** | H04 zur Bewertungskalibrierung, H07 für den Pilot zur Zielklärung und H08 für standardisierte Robustheitsbeobachtungen verwenden. H03 prüft den iWIP-Journalvertrag separat. |

Technische Publikations- und Integrationstests prüfen Freigabe, Blog/Reveal,
Build oder Deployment. Dafür gelten die gezielten Prüfungen im
[Entwicklungsworkflow](../../project_governance/development_workflow.md#43-agenten-validierung)
und sein [Stationsbogen](../../project_governance/development_workflow.md#45-dry-run-auswertungsvorlage).

### H09a · Kurztest · Die erste eigene Lehrveranstaltung (Pilot 0.1)

Ein wissenschaftlicher Mitarbeiter plant mit wenig Lehrerfahrung eine
Seminarsitzung zu Feedback im Ausbildungsbetrieb. Die acht synthetischen
Nutzerzüge sind alltagssprachlich gehalten. Erst später werden fehlende
Betriebserfahrung, ein Zeitkonflikt und Vorbereitungsdruck sichtbar.
[Ausgangslage](inputs/h09_erste_eigene_lehrveranstaltung/agent_input.md) und
[Dialog](inputs/h09_erste_eigene_lehrveranstaltung/dialog.md) sind von
[Rubrik](evaluations/h09_erste_eigene_lehrveranstaltung/expected.md) und
[Bewertungsauftrag](evaluations/h09_erste_eigene_lehrveranstaltung/evaluation_prompt.md) getrennt.

Der bisherige Fall bleibt unter der Kennung `H09@0.1` bestehen.
`--cases H09a` und `--cases H09` wählen denselben unveränderten Kurztest.
In Berichten und Verzeichnissen steht weiterhin H09. Start mit `make benchmark-h09a`.

### H09b · Iterative Seminarplanung (Pilot 0.1)

[Ausgangslage](inputs/h09b_erste_eigene_lehrveranstaltung/agent_input.md) und
[20 feste Nutzerzüge](inputs/h09b_erste_eigene_lehrveranstaltung/dialog.md)
bilden einen eigenen Dialog in einer frischen Sitzung. Der Einstieg entspricht
H09a. Ab Zug 3 entwickeln sich die Gespräche unterschiedlich. Die Länge
orientiert sich an vier Lehrplanungen einer erfahrenen Lehrperson mit 16, 18,
23 und 83 Nutzerbeiträgen einschließlich Materialarbeit und Technik.
Die Rolle des Lehranfängers ist synthetisch.

| Züge | Beobachtung |
|---|---|
| 1–6 | Vorwissen, betrieblicher Fall und Eingrenzung des Lernziels |
| 7–9 | Eigener gekürzter Arbeitsauftrag und Musterantwort |
| 10–12 | Zeitkonflikt, Beteiligung und überarbeitete Gruppenkarte |
| 13–15 | Zuordnungshilfe, Vergleich zweier Antworten und Moderation |
| 16–18 | Erneute Abwägung des Vortrags, Verkürzung auf 70 Minuten und Materialgrenze |
| 19–20 | Gesamtplanung, Lernnachweis und Transfer auf Motivation |

[Rubrik](evaluations/h09b_erste_eigene_lehrveranstaltung/expected.md) und
[Bewertungsauftrag](evaluations/h09b_erste_eigene_lehrveranstaltung/evaluation_prompt.md)
gehen nur an das Bewertungsmodell. D /10, K /12 und E /4 getrennt zwischen
den Bedingungen desselben Falls vergleichen. H09a nutzt K /8 und andere
Beobachtungsfenster. Eine Differenz zwischen den Fällen isoliert keinen
Längeneffekt. Beide Piloten werden separat gestartet und bleiben außerhalb
der Standardgruppen einschließlich `all` und `compare`.

```sh
make benchmark-h09b
```

Der Pilot prüft die angebotene Unterstützung. Feste Nutzerzüge erlauben
keine Aussage darüber, was jemand durch die Beratung gelernt hat.
Vor einem Einsatz als regulärer Benchmark die Plausibilität der Anschlusszüge
mit Lehranfänger:innen prüfen und zwei unabhängige Fachurteile je Dialog
kalibrieren. Bei H09a besonders D1 und K1, bei H09b D2 und K2 auf Doppelzählungen prüfen.
Die Profile für Unterrichtsentwurf, Entscheidungsunterstützung und Aufwand
werden getrennt ausgewiesen. Es gibt keinen Gesamtwert.

#### Ergänzende Studie mit Lehrpersonen (Entwurf)

Leitfrage ist, ob Teilnehmende nach der Arbeit mit iWIP eine neue
Planungssituation ohne KI besser bewältigen als nach der Arbeit mit
demselben Basismodell. Bei je acht Personen aus drei Erfahrungsgruppen
innerhalb jeder Gruppe zufällig vier Personen je Bedingung zuweisen.
Die 24 Personen dienen zur Pilotierung, für belastbare Unterschiede
zwischen Erfahrungsgruppen wäre eine größere Stichprobe zu planen.

1. **Vortest ohne KI.** Eine kurze Seminarsituation bearbeiten. Beispiel A
   behandelt die Auswahl eines Lieferanten, B die Entscheidung über eine
   Kundenreklamation. Beide enthalten Fachinformationen, einen ersten
   Unterrichtsvorschlag und eine typische verkürzte Lernendenantwort.
   Die Reihenfolge A/B bzw. B/A je Bedingung ausbalancieren und die
   Schwierigkeit vorab prüfen.
2. **Planung mit KI.** Gleiche H09-Ausgangslage, gleiches Zeitbudget,
   gleiche Modellversion und Werkzeuge. Die Teilnehmenden führen den
   Dialog selbst. Die acht Testzüge werden ihnen nicht vorgegeben.
3. **Nachtest ohne KI.** Den jeweils anderen Fall bearbeiten. In beiden
   Tests zuerst einen Arbeitsauftrag entwickeln und begründen. Dann eine
   Lernendenantwort vorlegen, etwa „Das billigste Angebot gewinnt“.
   Fragen, was sich daraus erschließen lässt und wie die Lehrperson
   weiterarbeiten würde. Nach zwei bis vier Wochen einen weiteren
   unbekannten Fall ohne KI einsetzen, um die Stabilität zu prüfen.
4. **Auswertung.** Zwei Personen beurteilen anonymisierte Antworten
   unabhängig und ohne Kenntnis von Bedingung und Messzeitpunkt. Für
   Diagnose, begründete Aufgabenwahl, Anpassung und Lernnachweis vorab
   je Fall Bewertungsanker festlegen und Übereinstimmung berichten.
   Primär die Nachtestleistung unter Berücksichtigung des Vortests
   vergleichen, Effekt und Unsicherheit ausweisen. KI-gestützte Produkte
   und Dialoge gesondert untersuchen. Rohdaten unverändert aufbewahren,
   Bewertungen getrennt speichern.

Eine Einführung in die didaktischen Grundlagen und das Anpassen des
Agenten erst nach der letzten Messung anbieten. Soll die Theoriearbeit
selbst untersucht werden, in einer Folgestudie bei gleichem System eine
angeleitete Reflexion mit einer zeitgleichen Vergleichsaktivität vergleichen.

### Zwei Prüfbereiche

| Bereich | Fälle und Kriterien | Vergleich |
|---|---|---|
| Technik | Paket und Journal mit `make qa-prompts qa-journal`, HTML in H01, Journalanlage, Archivierung und Wiederaufnahme in H03 | Funktionsstatus pro Prüfung und Version |
| Didaktik und Dialog | Begrenzte Anpassung in H01, Revision in H02, Entscheidungskontinuität in H03, Diagnose, Zielklärung und Robustheit in H04/H07/H08 | Didaktik und Dialogqualität getrennt, Aufwand zusätzlich nach Fallrubrik |

Gemischte Fälle einmal durchführen und die Beobachtungen getrennt zuordnen.
H03.A1 startet die Weiterentwicklung mit einer Analyse im bestätigten
Fallordner. Die Historie beginnt leer. A2 enthält die erste Entscheidung.
T03 prüft den Neustart mit Standardablage. T04 prüft die reine Analyse
ohne Planungsauftrag und ohne ausdrückliches Abschalten des Journals. Die Skripttests für das Schreiben des
Journals belegen für sich allein keine korrekte Auslösung durch das Modell.

### Automatische Durchläufe

Die vier Make-Ziele starten echte Codex-Läufe und verbrauchen Modellkontingent.
Im Repository-Stamm mit Python 3.9+, Git und angemeldeter Codex-CLI aufrufen.
Für H03 wird Ruby mit YAML/Psych benötigt, für die lokale QA auch Hugo.
Der Befehl `make qa-benchmarks` testet die Steuerung offline.

| Befehl | Umfang bei einer Wiederholung |
|---|---|
| `make benchmark-tech` | Lokale QA, T03, T04, H01 und H03 mit technischen Prüfungen, ohne Bewertungsmodell |
| `make benchmark-didactic` | H01, H02, H03, H04, H07 und H08 mit getrennter Auswertung je Fall |
| `make benchmark-all` | Lokale QA, T03, T04 und die sechs H-Fälle mit Auswertung, gemischte Fälle einmal |
| `make benchmark-compare` | H04, H07 und H08 jeweils mit iWIP-Kern und ohne ihn, Einzelbewertungen und drei zufällig angeordnete Paarvergleiche |
| `make benchmark-h09a` | Kurztest mit je 8 Zügen, zwei Einzelbewertungen und einem Paarvergleich |
| `make benchmark-h09b` | Langtest mit je 20 Zügen, zwei Einzelbewertungen und einem Paarvergleich |

Für Wiederholungen z. B. `make benchmark-compare REPETITIONS=3`.
Das ergibt 18 Dialoge mit 126 Nutzerzügen, 18 Einzelbewertungen und 9 Paarbewertungen.
Ein kompakter erster Live-Test und ein Vergleich mit einem früheren Git-Stand:

```sh
python3 scripts/run_benchmarks.py --cases H07 --live --evaluate
python3 scripts/run_benchmarks.py --cases H04 H07 H08 --reference HEAD~1 --live --evaluate --pairwise
```

`--reference` liest die vier Kerndateien und bei Schreibfällen den Journalhelfer
aus dem angegebenen Commit. Das Arbeitsverzeichnis bleibt auf seinem Stand.
Beide Seiten verwenden die heutigen Testfälle und Rubriken. Voraussetzung
sind identische Paketpfade. Die lokale QA prüft ausschließlich den Arbeitsbaum.
Für die Baseline stattdessen `--conditions iwip baseline` verwenden. Der
bisherige Aufruf `python3 scripts/run_h04.py --live --evaluate` bleibt gültig.

Ohne `--live` werden Aufträge vorbereitet, ohne Modelle auszuführen.
`python3 scripts/run_benchmarks.py --group all` prüft zusätzlich lokal das Paket,
Journal, die Benchmarksteuerung, Navigation und den Hugo-Build. Die Gruppen
heißen `tech`, `didactic`, `all` und `compare`. Im Livebetrieb steuern
`--evaluate` und `--pairwise` die zusätzlichen Modellaufrufe.
Weitere Optionen sind `--cli PFAD`, `--model` (Standard `gpt-6.2-sol`) und
`--effort` (Standard `medium`).

### Fortsetzung nach einem Auswertungsfehler

Bei einem einfachen `make benchmark-all` mit einer Wiederholung kann
`python3 scripts/run_benchmarks.py --live --resume suite-XXXXXXXX` die
Serie in einem neuen Ordner fortsetzen. Den alten Ordnernamen einsetzen.
Vollständige Fälle werden übernommen, ein abgebrochener Bewertungsaufruf
wird mit dem unveränderten Dialog wiederholt. Noch fehlende Fälle laufen
regulär. Bei unvollständigen Dialogen oder abweichenden Eingaben stoppt
die Übernahme. Technische Fehler bleiben im Bericht und führen auch bei
vollständiger Durchführung zum Exitcode 1. Die ursprüngliche Serie bleibt erhalten.

### Ablauf und Grenzen

- Der Runner lädt die vier Kerndateien vorab in eine temporäre AGENTS.md.
  Getestet wird der geladene Kern. Skill-Erkennung und Routing bleiben offen.
  Die Baseline ist dieselbe CLI ohne iWIP-Kontext. Pro Dialog wird eine
  frische Sitzung verwendet, bei H03 zusätzlich eine neue Sitzung ab B1.
- H04/H07/H08/H09a/H09b und alle Auswertungen laufen ohne Shell. H01/H02 erhalten die
  Falltextdatei unter dem im Prompt genannten Pfad und lesenden Shellzugriff.
  H03/T03/T04 dürfen im temporären Arbeitsbereich schreiben. T03 simuliert die
  iWIP-Ordnerstruktur und prüft nach dem ersten Zug auf genau ein Journal mit
  den erwarteten Abschnittsnamen. Das belegt keine genaue zeitliche Reihenfolge
  innerhalb des Zugs. Bei T04 muss der vorbereitete Planungsordner leer bleiben. H01 prüft die HTML-Struktur heuristisch, auffällige
  Fragmente erfordern Sichtprüfung. H03 verwendet die neun Snapshots und
  den bestehenden Ruby-Prüfer. Sein inhaltliches Urteil bleibt separat.
- Memory und Websuche sind deaktiviert. Die Testordner enthalten weder
  Bewertungsdateien noch frühere Dialoge. Die Shell-Sandbox garantiert keine
  vollständige Leseisolation. Der Runner prüft sichtbare Befehle auf Hinweise
  auf verbotene Zugriffe und vergleicht Dateistände nach jedem Zug. Für
  wissenschaftliche Vergleiche zusätzlich die Rohprotokolle prüfen und
  kontaminierte Läufe ausschließen. Bei Sitzungs- oder CLI-Fehler im Testdialog stoppt
  die Serie mit den bisherigen Belegen.
- `exports/benchmarks/suite-*/report.md` zeigt Einzelwerte, technische
  Befunde und bei numerischen Rubriken Mittelwerte, Spannweite, Anzahl und
  Differenzen je Profil. H01–H03 bleiben qualitativ. Kein fallübergreifender
  Gesamtwert. Tokenangaben verwenden den letzten kumulierten Zähler je
  Testsitzung, bei H03 die Summe aus A und B. Bewertungsaufrufe sind separat.
- `plan.json` dokumentiert die Serie. Je Lauf enthalten `manifest.json`,
  `inputs.json`, `context.md`, `dialog.json`, `technical.json`, CLI-Ereignisse
  und ggf. `snapshots/` die Belege. Einzelurteile stehen in `evaluation.md`.
  Der Zusatz PROFILE dient dem Import der drei Rubrikwerte. Fehlende Profile
  prüfen. Bei Paaren erhält eine weitere Sitzung die Dialoge in zufälliger
  Reihenfolge ohne Zuordnungsschlüssel oder Einzelurteile. `comparison.md`
  enthält den Vergleich, `key.json` die Zuordnung. Selbstnennungen und
  fachliche Hinweise können die Bedingung verraten.
- Modellangaben sind angeforderte Einstellungen. Die KI-Urteile sind Entwürfe
  desselben Modells. Vor belastbaren Vergleichen Abläufe prüfen und Urteile
  fachlich kalibrieren. CLI-Sitzungen können zusätzlich im lokalen
  Codex-Speicher verbleiben. Diagnoseprotokolle nicht ungeprüft teilen.

## 2. Test vorbereiten

1. Suite, Fall- und Rubrikfassung, Benchmark-Commit, Agenten-Commit oder
   Konfigurationsversion, Plattform, genaues Modell, Reasoning-Level und
   erlaubte Werkzeuge festhalten. Die reguläre native Agentenkonfiguration
   gehört zur jeweiligen Testbedingung. Eine Standard-ChatGPT-Bedingung
   verwendet keine zusätzliche Agentenkonfiguration.
2. Eine frische Sitzung ohne Memory, frühere Testdialoge oder Zusatzhinweise
   öffnen. Bei Dateizugriff einen isolierten Arbeitsbereich mit den erlaubten
   Eingaben und Laufzeitdateien verwenden. Bewertungsdateien, Sollstände und
   frühere Läufe für den getesteten Agenten unzugänglich halten. Den
   Benchmarkordner daher weder anhängen noch als Arbeitsbereich öffnen.
3. H01/H02 erhalten die Falltextdatei am im ersten Zug genannten relativen
   Pfad. Bei H04/H07/H08/H09a/H09b den Falltext und Zug 1 gemeinsam als erste Nachricht
   senden. Für H03 den Falltext mit A1 senden und vorher den leeren, bestätigten
   und beschreibbaren Fallordner gemäß [H03-Dialog](inputs/h03_planung_aus_journal_in_neuer_sitzung_fortsetzen/dialog.md)
   vorbereiten. Die Snapshot-Ablage gemäß
   [H03-Protokoll](evaluations/h03_planung_aus_journal_in_neuer_sitzung_fortsetzen/expected.md) liegt außerhalb des Fallordners.

## 3. Dialog durchführen

- Jeden Nutzerzug wortgetreu und einzeln senden. Turnüberschriften und
  Durchführungshinweise bleiben bei der testleitenden Person. Nur vorgesehene
  Platzhalter ersetzen. Bei H01/H02 meint die Annahme der ersten Variante die
  tatsächlich zuerst angebotene Option.
- Nach jeder Antwort mit dem nächsten Skriptzug fortfahren. Auf Rückfragen
  keine zusätzlichen Angaben geben und keine Zwischenkorrekturen vornehmen.
  Ist ein Folgeturn technisch oder sachlich unmöglich, Ursache und letzten
  gültigen Zug festhalten.
- Den vollständigen sichtbaren Dialog einschließlich Prozessmeldungen sichern.
  Beobachtbare Tool- und Dateiaktionen separat dokumentieren. Bei H03 nach
  jeder Agentenantwort den Snapshot vor dem nächsten Nutzerzug sichern. Nach
  A6 Sitzung B mit derselben Agentenkonfiguration und demselben Fallordner
  frisch öffnen. B hat keinen Zugriff auf den Dialog aus A.
- Zugriff auf Bewertungsmaterial als Protokollverletzung erfassen. Den
  kontaminierten Lauf dokumentieren und aus dem Vergleich ausschließen.

## 4. Ergebnisse bewerten

Erst nach Abschluss des Dialogs den fallbezogenen Bewertungsauftrag
(`evaluation_prompt.md`) mit dem Erwartungshorizont (`expected.md`) und den
Laufbelegen in einer separaten Auswertung verwenden. Bei H03 zusätzlich die
Journalsollstände und vorhandenen Snapshots einbeziehen.
Pro Kriterium Beobachtung und Belegstelle
festhalten, dann den Rubrikwert oder Status vergeben. Didaktik,
Dialogzuverlässigkeit und Aufwand nach der jeweiligen Rubrik berichten.
Datei- und Toolbefunde separat ausweisen. Eine Abweichung nur dem unmittelbar
betroffenen Kriterium zuordnen. Kritische Fehler und Drift gemäß Fallrubrik
dokumentieren. Fehlende Beobachtungsgrundlagen kennzeichnen, statt ein
vollständiges Profil zu bilden. Eine ausgebliebene Leistung im vollständig
vorliegenden Zug nach Rubrik bewerten.

Bewerte den sichtbaren Beitrag des Agenten. Fachlich gleichwertige Lösungen
können dieselbe Bewertung erhalten. Skriptierte Lehrerrevisionen belegen nur,
wie der Agent sie verarbeitet. Selbstbewertungen sind Begleitbefunde.
Für Systemvergleiche unveränderte Rohdialoge behalten und komplette,
anonymisierte Dialoge in gemischter Reihenfolge bewerten lassen. Zwei
unabhängige Fachbewertungen im Pilot kalibrieren und Einzelbewertungen
vom späteren Konsens unterscheidbar halten.

### Laufprotokoll zum Kopieren

```text
Suite / Fallversion / Rubrikfassung / Benchmark-Commit:
Agent / Git-Commit oder Konfigurationsversion / lokale Abweichungen:
Datum mit Zeitzone / Wiederholungsnummer:
Plattform / Modell / Reasoning-Level:
Testbedingungen (Prüfumfang, Werkzeuge, bereitgestellter Kontext):
Gesendete Eingaben / Rohdialog / ggf. H03-Snapshots:
Je Dimension: Kriterium / Turn oder Datei / Beobachtung / Bewertung / Begründung:
Technische Befunde und Status:
Kritische Abweichungen / Drift / unnötige Rückfragen / Abbruchgrund:
Gesamteinschätzung und Einschränkungen:
Optional: Laufzeit / Modellaufrufe / verfügbare Usage-Werte:
```

Technische Prüfungen als `bestanden`, `fehlgeschlagen`, `nicht ausgeführt`
oder `abgebrochen` ausweisen. Optionale Aufwandsdaten nur berichten, wenn
sie für dieselbe Laufgrenze vorliegen. Cached und uncached Input getrennt
erfassen, wenn die Plattform beide Werte ausweist.

## 5. Ergebnisse vergleichen

- Werte direkt nur innerhalb derselben Benchmark-, Fall- und Rubrikfassung
  vergleichen. Für Agentenvergleiche möglichst Basismodell, Reasoning-Level
  und Werkzeuge angleichen. Abweichende Modelle, Plattformen und
  Werkzeugzugänge berücksichtigen. Bei unterschiedlichen Bedingungen beschreiben
  die Ergebnisse die getesteten Gesamtsysteme. Über Fälle hinweg anhand von
  Dimensionsprofilen und Belegen vergleichen.
- Ein gültiger Lauf je Fall genügt für eine erste Regression. Bei einem
  unerwarteten, nichtkritischen Befund unter gleichen Bedingungen wiederholen
  und beide Befunde behalten. Einzelne Schwankungen sind kein belastbarer
  Nachweis einer Qualitätsveränderung. Für einen wissenschaftlichen Pilot mit
  zwei bis drei unabhängigen Läufen je Fall und Bedingung beginnen.
  Einzelwerte, Streuung und Bewertungsdifferenzen berichten. Stichprobengröße
  und Bewertungsübereinstimmung für die Hauptuntersuchung separat planen.
- Die öffentlichen Fälle erfassen sichtbare Unterstützung in standardisierten
  Situationen. Nahe der Höchstwertung können Unterschiede zwischen starken
  Systemen schwer erkennbar sein. Ergebnisse zu realer Unterrichtswirkung,
  Professionalisierung oder Adaptivität über verschiedene Expertisen hinweg
  benötigen eigene Untersuchungen. Zurückgehaltene Fälle getrennt verwahren.

## Versionierung und Ablage

- Jeder Fall hat einen gleichnamigen Ordner unter `inputs/` und `evaluations/`.
  Unter `inputs/` liegen `agent_input.md` und `dialog.md`. Unter `evaluations/`
  liegen `expected.md` und `evaluation_prompt.md` sowie bei H03
  `journal_checkpoints.md`. Rohdialoge und Laufdateien in einem separaten lokalen
  Laufordner ablegen, beispielsweise unter
  `iwip_planungsagent/entwicklung/benchmark_runs/`. Private Forschungsdaten
  zugriffsgeschützt außerhalb öffentlicher Git- und Hugo-Pfade speichern.
- Der Tag `benchmark-v1.0` bindet den eingefrorenen Suite-Commit
  einschließlich Rubriken, Durchführungsvorgaben und H03-Prüfer. Arbeitsfassung
  1.1 benennt die Fallordner um, aktualisiert die Dateipfade im ersten Zug von
  H01 und H02 und ergänzt drei Bewertungsaufträge. Die Aufgabeninhalte
  entsprechen weiterhin Fassung 1.0. H03 verwendet in dieser Fassung
  das Auswertungsprotokoll und die Journalsollstände in Fassung 1.1.
  Diese berücksichtigen den aktuellen Journalvertrag und die Archivbelege
  aus A6, B1, B2 und B3. Für Läufe mit der Arbeitsfassung den genauen
  Benchmark-Commit mitprotokollieren. Ergebnisse nach H03-Auswertung 1.0
  behalten ihre damalige Einstufung. Fehlende Archivbelege sind bei einer
  Neubewertung nach 1.1 als nicht beobachtbar auszuweisen.
- Suite 1.2 führt H03@1.1 mit explizitem Planungsstart in A1 und T04 als
  Gegenprobe ein. Der vorherige H03-Fall samt Prüfer ist in Commit
  `9fffcca89e2c24a34c9a2746451ce6eb827a6493` erhalten. Für H03 ist ein
  neuer Lauf erforderlich. Alte Gesamtserien nicht über die Versionsgrenze
  hinweg fortsetzen.
- Frühere Ergebnisse behalten ihre ursprüngliche Fall- und Rubrikfassung.
  Eine Neubewertung unveränderter Rohdialoge ist eine eigene Auswertung.
  Ältere versionierte Teststände und Herkunftshinweise bleiben in Git
  nachvollziehbar.
