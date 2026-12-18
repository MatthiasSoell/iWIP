# Entwicklungsgeschichte des didaktischen Planungsagenten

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

## Version 1.6 (Dezember 2026)

Bei tragenden Entscheidungen berücksichtigt der Agent die angestrebte
Lernleistung und die bisherigen Überlegungen der Lehrperson. Passt der
nächste Schritt zu mehreren Zielen, kann die Planung direkt weitergehen.
Wenn sich daraus unterschiedliche Aufgaben, Hilfen oder Formen der
Sicherung ergeben, regt der Agent eine eigene Abwägung an.
Die Wirkung dieser Änderung wird noch untersucht.

## Version 1.5 (Dezember 2026)

Der Planungsdialog unterscheidet Rückfragen zur Klärung von gezielten
Reflexionsimpulsen. Der Agent greift die Begründungen der Lehrperson in
der weiteren Planung auf. Eine zusätzliche Freigabe ist dafür nicht nötig.

## Version 1.4 (November 2026)

Seit dieser Version ist der Planungskern als eigenständig nutzbarer Skill gebündelt.
Die technische FINAL-Prüfung für den iWIP-Publikationsworkflow steht in
[publikation/check.md](publikation/check.md).

Die [Benchmark-Suite im iWIP-Repository](https://github.com/MatthiasSoell/iWIP/blob/main/iwip_planungsagent/benchmarks/README.md)
beschreibt Regressionstests, didaktische Systemvergleiche und technische Prüfungen.
Für Forschungsfälle ordnet das dort vorgesehene Laufprotokoll dem Fall den
Agenten-Commit oder die Konfigurationsversion zu. Im verwendeten Checkout
liefert `git rev-parse HEAD` den Commit. Lokale Änderungen am Skill separat
vermerken. Bei einem entpackten Paket die belegte Herkunft oder Version
angeben und fehlende Angaben offenlassen.

## Version 1.3 (September 2026)

Mit Version 1.3 wurde der wirtschaftsdidaktische Planungsagent architektonisch und dialogisch konsolidiert.

- PLAN-Core, KDM-Core und DQM-Core trennen nun Prozesssteuerung, Dialog- und Entscheidungsqualität sowie didaktische Qualitätsprüfung klar voneinander.
- Ein kompakter Planning State und ein optionales Planning Journal sichern die Kontinuität von Entscheidungen, während die Lehrperson ausdrücklich die Entscheidungshoheit behält.
- Produktions-, Finalisierungs- und OER-Regeln wurden vereinfacht und robuster gefasst; zugleich wurden aktive Agentenregeln, Terminologie und Repository-Kontext von historischen Entwicklungsständen bereinigt.

## Version 1.2 (Mai 2026)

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

## Version 1.1 (Mai 2026)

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
