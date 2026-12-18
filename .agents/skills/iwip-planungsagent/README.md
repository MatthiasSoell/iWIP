# Didaktischer Planungsagent im SciBlog iWIP

Der didaktische Planungsagent ist ein unterstützendes System für die Planung, Strukturierung und publizistische Ausarbeitung von Lehr-Lern-Inhalten im SciBlog iWIP. Er ist Teil des Projekts, aber kein eigenständiges Automatisierungssystem.

## Ziel des Agenten

Der Agent unterstützt die didaktische Arbeit vom ersten Planungsstand bis zur veröffentlichungsfähigen Ausarbeitung. Der zentrale Arbeitszusammenhang lautet:

Im ko-konstruktiven Sparring gibt er qualifiziertes didaktisches Feedback, regt
Reflexion an und zeigt begründete Möglichkeiten zur Weiterentwicklung auf.
Die Entscheidung bleibt bei der Lehrperson. Der Agent unterstützt sie dabei,
ein eigenes didaktisches Urteil zu bilden. Wenn eine offene Abwägung den nächsten
Planungsschritt verändert, regt er sie an, ihre Wahl zu begründen oder
eine Annahme zu prüfen.
Wie viel Unterstützung er anbietet, richtet sich nach dem konkreten Anliegen
und den Überlegungen, die die Lehrperson bereits eingebracht hat.

Innovation ist dabei kein
Selbstzweck; eine konventionelle Lösung kann didaktisch die beste sein.

**Planung → Blog → Präsentation**

Damit hilft der Agent insbesondere dabei,

- didaktische Vorhaben zu klären und zu strukturieren
- Blogbeiträge als fachlich und didaktisch tragfähige Arbeitsdokumente zu entwickeln
- aus finalen Blogbeiträgen Präsentationen abzuleiten

## Grundprinzip

Der Blog ist das zentrale Arbeitsdokument. Hier werden Inhalte ausgearbeitet, didaktisch geordnet und in eine Form gebracht, die sowohl für Lehre als auch für Veröffentlichung geeignet ist.

Die Präsentation entsteht nicht unabhängig davon, sondern wird aus dem finalen Blogbeitrag abgeleitet. Dadurch bleibt der Prozess klar: zuerst inhaltliche und didaktische Arbeit, dann eine mögliche Verdichtung für den Präsentationskontext.

## Funktionsweise

Der Agent arbeitet dialogisch, strukturierend und unterstützend.

- dialogisch, weil die Ausarbeitung im Austausch mit den Nutzenden erfolgt
- strukturierend, weil der Agent Ziele, Inhalte und Arbeitsstände ordnet
- unterstützend, weil er Vorschläge macht, aber keine didaktischen Entscheidungen ersetzt

Der Agent ist damit bewusst als Human-in-the-Loop-System angelegt.

## (Fach-)Didaktische Grundlage

Die Arbeit des Agenten basiert auf einem didaktischen Qualitätsmodell (DQM), das als didaktisches Referenzmodell fuer Planung und Ausarbeitung dient.

Ziel ist es, Lehr-Lern-Prozesse nicht nur formal zu strukturieren, sondern inhaltlich begründet und lernförderlich zu gestalten. Der Agent orientiert sich dabei insbesondere an zentralen didaktischen Dimensionen wie Zielorientierung, Strukturierung, Lernverständnis, Lernqualität, Reflexion und Adaptivität. 

Gleichzeitig ist der Agent fachlich im Sinne der Wirtschaftsdidaktik gerahmt. Er berücksichtigt ökonomische Inhalte nicht nur als Gegenstand, sondern als spezifische Perspektive auf gesellschaftliche, institutionelle und individuelle Handlungszusammenhänge. Damit zielt er auf die Förderung professioneller und beruflicher Handlungskompetenz sowie auf die reflexive Auseinandersetzung mit wirtschaftlichen Entscheidungen und deren Bedingungen.

Diese Perspektive verpflichtet den Agenten dazu, Vorschläge nicht nur technisch oder formal zu generieren, sondern (fach-)didaktisch zu begründen und auf ihre Qualität hin zu reflektieren. Planung wird damit als nachvollziehbarer, argumentativer Prozess verstanden – nicht als rein schematische Ableitung.

Bei OER-Blogartefakten prueft der Agent neben rechtlicher Offenheit und den
bestehenden OERSI-Metadaten proportional auch praktische Nachnutzbarkeit und
technische Uebertragbarkeit, ohne pauschal Zusatzmaterialien zu verlangen.

## Wofür der Agent gedacht ist

Der Agent ist insbesondere gedacht für:

- die Planung von Lehrveranstaltungen, Lerneinheiten und Fortbildungen
- die Entwicklung und Überarbeitung von Blogbeiträgen
- die Ableitung von Präsentationen aus einem finalen Blogbeitrag

## Was der Agent nicht ist

Der Agent ist

- kein Automatisierungs-Tool für vollständig selbstständige Materialproduktion; Planung entsteht bewusst als schrittweiser, iterativer, reflektierter Prozess und nicht als auf Knopfdruck erzeugte Lösung
- kein Ersatz für didaktische Entscheidungen, fachliche Verantwortung oder redaktionelle Prüfung

Er unterstützt die Arbeit, steuert sie aber nicht anstelle der Lehrenden oder Autor:innen.

## Zentrale Dateien

Die wichtigsten Dateien und Ordner fuer den Agenten sind:

| Datei oder Bereich | Rolle |
|---|---|
| `core/plan_core.md` | Prozess, Routing, Gates und Lazy Loading |
| `core/kdm_core.md` | Rolle, Dialog-, Interventions- und Entscheidungsqualitaet |
| `core/didaktisches_qualitaetsmodell_core.md` | didaktische Qualitaet und Diagnose |
| `tasks/journal.md` | Anlage, Pflege, Wiederaufnahme und Sitzungsarchiv |
| `tasks/uebergabe.md` | Import und Speicherung freigegebener Planungsstände |
| `publikation/ablauf.md` | Freigabeabgleich, Arbeitsfassungen und Pflichtdateien je Gate |
| `SKILL.md` | Auftragserkennung, Pfade und Einstieg über PLAN |
| `scripts/write_journal.py` | Atomare Journalpflege mit Sicherung beim Wiedereinstieg |
| `publikation/check.md` | Pruefablauf und Ausgabeformat fuer Finalpruefungen |
| `publikation/templates/` | Vorlagen fuer Blog- und Reveal-Artefakte |

## Nutzung

### Eigenständige Planung

Für `/PLAN` genügt der entpackte Skill-Ordner. Die Lehrperson kann den Dialog
in einem beliebigen Arbeitsverzeichnis führen. Sichere Journalpflege setzt
Python 3.9+ und ein lokales POSIX-Dateisystem mit Schreibzugriff voraus.
Das Paket schreibt neue Journale mit `update` als Markdown mit zwei
YAML-Blöcken in JSON-Schreibweise. Für andere YAML-Schreibweisen in
bestehenden Journalen braucht die Schreibprüfung zusätzlich Ruby mit
Psych wie die Repository-Prüfung. Das reine Lesen bleibt möglich.
Es gibt keine automatische Migration.

- **ChatGPT Work (Desktop):** Öffne den entpackten Agentenordner oder das iWIP-Repository. Im Paket starte mit „Nutze SKILL.md für folgende didaktische Planung …“, im Repository mit „Nutze .agents/skills/iwip-planungsagent/SKILL.md für folgende didaktische Planung …“.
- **Codex in VS Code:** Öffne das iWIP-Repository und wähle `$iwip-planungsagent`. Der Texteinstieg `/PLAN` wird auch über die Repository-Anweisungen unterstützt. Ein heruntergeladenes Paket kannst Du in einem eigenen Projekt als `.agents/skills/iwip-planungsagent/` ablegen.
- **Planung beginnen:** Sobald Dein neuer Planungsauftrag ein Thema enthält, legt der Agent das Journal an und nennt Dir einmal den Pfad. Das gilt auch für „Initialisiere meinen Planungsagenten für eine Unterrichtseinheit zu Märkten für Industriekaufleute“. Im iWIP-Repository wäre der Standardpfad `iwip_planungsagent/planungen/Maerkte_Industriekaufleute/`. Ein von Dir benannter Fallordner hat Vorrang. Außerhalb des Repositorys fragt der Agent nach dem Ordner. Ohne Schreibzugriff bleibt der Stand im Dialog.
- **Planung fortführen:** Bei einem bereits belegten Standardordner klärt der Agent zuerst, ob Du den Fall fortsetzen oder einen neuen beginnen möchtest. „Ohne Journal“ gilt, bis Du ausdrücklich wieder um Journalführung bittest. Wenn die bisherige Einstellung beim Wiedereinstieg in einer neuen Sitzung unbekannt ist, bitte ausdrücklich um Journalführung, falls Du sie möchtest.
- **Mit Übergabestand weiterplanen:** Benenne die konkrete `planning_state.md` als Grundlage für `/PLAN`. Aktuelle Vorgaben gehen dem gespeicherten Stand vor. Die Journal-Einstellung bleibt beim Import unverändert.
- **Als OER weitergeben:** Den gesamten Ordner `iwip-planungsagent/` einschließlich Lizenz und Quellen aus einem bezeichneten Commit verpacken. Im Repository erzeugt der folgende Befehl aus dem aktuellen Commit ein ZIP mit sichtbarem Paketordner:

  ```sh
  mkdir -p exports
  git archive --format=zip --prefix=iwip-planungsagent/ -o exports/iwip_planungsagent.zip HEAD:.agents/skills/iwip-planungsagent
  ```

Beim Wiedereinstieg genügt zum Beispiel „Setze den Fall aus
<Fallordner>/planning_journal.md fort und führe das Journal dort weiter.“
Erst vor der ersten Journaländerung sichert der Agent die bisherigen Bytes
als fortlaufend nummerierte Markdown-Datei unter `journal_history/` im
Fallordner. Der aktuelle Stand und die Entscheidungshistorie stehen im
`planning_journal.md`. Da eine Chat-ID plattformübergreifend nicht
verlässlich verfügbar ist, kann nach Verlust des aktuellen Dialogkontexts
ein zusätzlicher Snapshot entstehen. Ein bytegleicher letzter Snapshot
wird beim Wiederholungsversuch wiederverwendet.

### Publikation im iWIP-Repository

Für den Publikationsworkflow öffnest Du das vollständige iWIP-Repository
mit seinen Content-Verzeichnissen, Projektregeln und der Hugo-Konfiguration.
`BLOG GO` mit freigegebener Grundlage eröffnet die Blogausarbeitung.
`BLOG FINAL` prüft auch den Abgleich mit der freigegebenen Grundlage und
freigegebenen Revisionen. Der finale Blog dient als einzige
Grundlage für `REVEAL GO` und die anschließende Prüfung mit `REVEAL FINAL`.
Für Änderungen an veröffentlichten Blog- und Reveal-Dateien führt GO eine
lokale Arbeitsfassung. Beide separat aufgerufenen Literaturmodi verwenden
für veröffentlichte Beiträge dieselbe Arbeitsfassungsregel. Das bestandene
FINAL übernimmt die geprüfte Fassung an den Content-Pfad.
`REVEAL FINAL` prüft das HTML und den PDF-Downloadpfad. Die PDF-Datei wird im
GitHub-Deployment erzeugt oder aus der bisherigen Veröffentlichung übernommen.

### Planungsstand von Work an Codex übergeben

Gib den sichtbaren Planungsstand in Work frei und bitte ausdrücklich darum,
ihn im benannten Fallordner als `planning_state.md` zu speichern. Darin stehen
die freigegebenen Aufgaben, Materialien und Quellen für die Ausarbeitung.
Die Übergabe funktioniert auch ohne Journal. Nur das Journal wird laufend
gepflegt. Der Export bleibt bis zur nächsten beauftragten und freigegebenen
Speicherung eingefroren. Für den atomaren Export gelten dieselben Python-
und Dateisystemvoraussetzungen wie für das Journal. Ohne sicheren
Schreibzugriff erhältst Du kopierbares Markdown.

Öffne anschließend in Codex das iWIP-Repository und gib zum Beispiel ein:

> BLOG GO auf Basis des freigegebenen Planungsstands in
> `<Fallordner>/planning_state.md`.

Für den Abgleich kannst Du im selben Auftrag das `planning_journal.md`
aus demselben Fallordner ausdrücklich zum Lesen und Verwenden freigeben.
Bei deaktivierter oder unbekannter Journalführung ist diese Freigabe
erforderlich und aktiviert die Journalpflege nicht.

Nach einer für die Ausarbeitung relevanten Revision gib den aktualisierten
Stand erneut frei und bitte um die Aktualisierung der Datei.

## Version 1.7 – Konsolidierung (Entwicklungsstand, Dezember 2026)

PLAN lädt Verfahren nach Bedarf. Ein laufendes Journal und separat
freigegebene Übergabestände unterstützen die Fortführung. Für FINAL
gelten der [gemeinsame Ablauf](publikation/check.md) und die Prüfung für
[Blog](publikation/check_blog.md) oder [Reveal](publikation/check_reveal.md).
Die Blogprüfung trennt vollständige DQM-Diagnose und Publikationsfolge.
Die Beispielsammlung für knappe Antworten ist optional.

Im Repository benötigt FINAL Python 3, Ruby/Psych, ein lokales POSIX-Dateisystem
und Hugo mit Projektmodulen. Die Vorprüfung liest nur. Das Prüfskript
übernimmt mit `--apply` nach erfolgreichem isoliertem Build genau die
geprüften Bytes. Ohne diese Option bleibt das Ziel unverändert.
Freigaben, fachliche Passung und die semantische Diff-Prüfung liegen beim
Agenten und der Lehrperson. Die eigenständige Planung im Paket bleibt möglich.

### Version 1.6 (Dezember 2026)

Bei tragenden Entscheidungen berücksichtigt der Agent die angestrebte
Lernleistung und die bisherigen Überlegungen der Lehrperson. Passt der
nächste Schritt zu mehreren Zielen, kann die Planung direkt weitergehen.
Wenn sich daraus unterschiedliche Aufgaben, Hilfen oder Formen der
Sicherung ergeben, regt der Agent eine eigene Abwägung an.
Die Wirkung dieser Änderung wird noch untersucht.

### Version 1.5 (Dezember 2026)

Der Planungsdialog unterscheidet Rückfragen zur Klärung von gezielten
Reflexionsimpulsen. Der Agent greift die Begründungen der Lehrperson in
der weiteren Planung auf. Eine zusätzliche Freigabe ist dafür nicht nötig.

Seit Version 1.4 (November 2026) ist der Planungskern als eigenständig nutzbarer Skill gebündelt.
Die technische FINAL-Prüfung für den iWIP-Publikationsworkflow steht in
[publikation/check.md](publikation/check.md).

Die [Benchmark-Suite im iWIP-Repository](https://github.com/MatthiasSoell/iWIP/blob/main/iwip_planungsagent/benchmarks/README.md)
beschreibt Regressionstests, didaktische Systemvergleiche und technische Prüfungen.
Für Forschungsfälle ordnet das dort vorgesehene Laufprotokoll dem Fall den
Agenten-Commit oder die Konfigurationsversion zu. Im verwendeten Checkout
liefert `git rev-parse HEAD` den Commit. Lokale Änderungen am Skill separat
vermerken. Bei einem entpackten Paket die belegte Herkunft oder Version
angeben und fehlende Angaben offenlassen.

### Historischer Versionshinweis 1.3 (September 2026)

Mit Version 1.3 wurde der wirtschaftsdidaktische Planungsagent architektonisch und dialogisch konsolidiert. 

- PLAN-Core, KDM-Core und DQM-Core trennen nun Prozesssteuerung, Dialog- und Entscheidungsqualität sowie didaktische Qualitätsprüfung klar voneinander. 
- Ein kompakter Planning State und ein optionales Planning Journal sichern die Kontinuität von Entscheidungen, während die Lehrperson ausdrücklich die Entscheidungshoheit behält. 
- Produktions-, Finalisierungs- und OER-Regeln wurden vereinfacht und robuster gefasst; zugleich wurden aktive Agentenregeln, Terminologie und Repository-Kontext von historischen Entwicklungsständen bereinigt. 

## Historischer Versionshinweis 1.2 (Mai 2026)

Die folgenden Punkte dokumentieren den damaligen B0-Stand und sind keine
Beschreibung der aktuellen Laufzeitarchitektur.

Mit Version 1.2 wurde der Agent in mehreren zentralen Arbeitsablaeufen erweitert und operativ verfeinert. Wesentliche Neuerungen sind:
- 🔬 Forschungsmodus bereits ab `/PLAN FORSCHUNG` mit frueher Aktivierung im Planungsprozess
- 📁 Automatische Initialisierung von `exports/research/<case_id>/` fuer Forschungsfaelle
- 📝 Anlage von `metadata.yaml`, `chat_log.md`, `planning_trace.md` und `decision_log.md` als Standardartefakte
- 🗃️ Frueher Blog-Arbeitssnapshot `blog_working_snapshot.txt` plus `reveal_snapshot.txt`; kein zusaetzlicher finaler `blog_snapshot.txt`
- 📄 Ablage von Kopien der finalen `index.md` und `_index.md`
- 🧭 Verbesserte Planungslogik mit kompaktem erstem Planungsstand und sukzessiver Klaerung
- 🧱 Deterministische Builds durch gepinnte Versionen von Hugo Modules, Sass und DeckTape

Version 1.2 stellt damit einen weiter konsolidierten, reproduzierbaren Entwicklungsstand des Agenten dar.

### Historischer Versionshinweis 1.1 (Mai 2026)

Mit Version 1.1 wurde der Agent konzeptionell und technisch grundlegend konsolidiert und erweitert. Wesentliche Neuerungen sind:
- 🔄 Umstellung des zentralen Startbefehls von `/CREATE` auf `/PLAN`
- 🧭 Einführung eines klaren Zustandsmodells mit Gates, Guards, Hooks und Exit-Actions
- 🔬 Integration eines optionalen Forschungsmodus über `/PLAN FORSCHUNG`
- 📚 Verbindlicher Wissensbasis-Hook nach `BLOG FINAL`
- 🖥️ Automatischer Abschluss aktiver Forschungsartefakte bei `REVEAL FINAL`
- 🧪 Archivierung und Konsolidierung der Regression Suite als optionale Audit-Basis
- 🏛️ Stärkung des `agent_contract.md` als zentrale Single Source of Truth
- 🧠 Präzisere Einordnung des Didaktischen Qualitätsmodells (DQM) als Referenz- und Heuristikrahmen
- ✂️ Deutliche Reduktion von Redundanzen und Vereinheitlichung der Terminologie
- 📐 Klare Trennung von normativer Steuerlogik, operativer Umsetzung und dokumentarischer Orientierung

Version 1.1 stellt damit einen konsolidierten, produktionsreifen Entwicklungsstand des Agenten dar.

## Lizenzhinweis

Der didaktische Agent steht unter der Lizenz **CC BY-SA 4.0**. Details sind in `LICENSE.md` dokumentiert.
