# Forschungsstand des iWIP-Planungsagenten 1.7

Stand 20.12.2026. Der annotierte Tag `iwip-planungsagent-v1.7-research` markiert
den evaluierten Commit `5176f7ee19ba416c19b3ae5987b28f9b29da02eb`.
Die Freigabe erfolgt mit dieser nachgelagerten Dokumentation. Die Bezeichnung
„Entwicklungsstand“ im [Skill](../../.agents/skills/iwip-planungsagent/README.md)
bleibt zur Wahrung der Byteidentität erhalten. Referenz ist der
[Forschungsstand 1.6](FORSCHUNGSSTAND_1.6.md) unter `iwip-planungsagent-v1.6-research`.

## Ziel und Architektur

Der Agent unterstützt Lehrpersonen bei der wirtschaftsdidaktischen Planung.
Er prüft die Passung von Zielen, Aufgaben und Ergebnissicherung und regt bei
folgenreichen Alternativen eine begründete Abwägung an. Die Lehrperson entscheidet.

Gegenüber 1.6 bündelt PLAN die Prozesssteuerung einschließlich der bisherigen
MASTER-Aufgaben. KDM steuert das Beratungsgespräch, der DQM-Kern die didaktische
Diagnose. Der Skill lädt Verfahren für Journal, Übergabe und Publikation nach
Bedarf. Pro Fall wird ein Journal mit aktuellem Stand und Ereignisverlauf
fortgeschrieben. Eine freigegebene Übergabe lässt sich separat einfrieren.
Der Schreibhelfer prüft Bezüge, verhindert doppelte Erledigungen und unterstützt
atomare Teilaktualisierungen. Blog und Reveal haben gemeinsame und spezifische
Abschlussprüfungen. FINAL prüft unter anderem Metadaten und geschützte Textteile
und übernimmt die geprüfte Fassung atomar.

## Technische und didaktische Pilotvalidierung

Die Versuche vom 18. und 19.12.2026 nutzten synthetische Fälle, Codex CLI
`0.179.0-alpha.5.1` und laut Konfiguration `gpt-6.2-sol` mit Reasoning `medium`.
Für die Paarvergleiche führte der [Runner](../../scripts/run_benchmarks.py)
jeweils zuerst 1.7 und dann 1.6 aus. Dasselbe Modell bewertete die Dialoge in
getrennten Sitzungen mit zufällig zugewiesenen Paarlabels anhand der
[Fallrubriken](README.md). Die Reihenfolge der Durchführung blieb fest.

| Instrument und Umfang | Aggregierter Befund |
|---|---|
| H04, H07, H08 mit vorgeladenen Kernen ohne Journal. Drei Serien mit je drei Paaren, 18 Dialoge à sieben Züge, 126 Züge insgesamt. | Fünf Paarurteile favorisierten 1.7, eines 1.6, drei ergaben Gleichstand. Am konsistentesten waren die Vorteile bei wirtschaftlichen Wirkungserklärungen in H07. Die Entscheidungshoheit blieb gewahrt. |
| H03 mit vorgeladenen Regeln und versionsgebundenem Journalhelfer. Zwei Paare, vier Verläufe mit je sechs Zügen und drei weiteren nach Sitzungswechsel, zwei Paarurteile. | Nach Struktur- und Protokollprüfung bestand einer von zwei Verläufen mit 1.7 und keiner mit 1.6. In allen vier Verläufen blieben spätere Revisionen, Wiederaufnahme und Archivierung nachvollziehbar. |
| Zehn Systemtests mit dem Paket 1.7 ohne Vorladen, 14 Antworten. Ein Test übernahm den Fallordner des Vorgängers. | Acht bestanden, zwei teilweise. Die gleichzeitige Führung von Journal und Übergabe blieb ungeprüft. Beim reinen Export war das Laden von KDM und DQM-Kern nicht belegt. |
| Journalstart A/B mit sieben gepaarten Eingaben in wechselnder Reihenfolge, 14 unabhängige Erstsitzungen ohne Folgezüge. | Beide Fassungen trafen alle sieben erwarteten Typfolgen und erfassten je vier belegte Ereignisse ohne zusätzliche oder fehlende Ereignisse. |

Im Kernvergleich sank die Zahl der Eingabetokens in allen neun Paaren,
insgesamt um 23,3 % (ungecacht um 40,4 %). Die Ausgabetokens stiegen um
9,5 %, darunter die Reasoning-Tokens um 14,8 %. Daraus lässt sich keine
entsprechende Ersparnis für den gesamten Arbeitsablauf ableiten.

**Deckeneffekt.** Alle 18 Dialoge erreichten im Dialogprofil die Höchstwertung,
14 auch beim Aufwand. Die Skalen differenzierten hier kaum. In der Didaktik
erreichte kein Dialog das Maximum. Kleine Fallzahlen, feste Eingaben und das
Fehlen einer unabhängigen Zweitkodierung begrenzen die Aussagekraft.
Weder Gleichwertigkeit noch Überlegenheit sind statistisch nachgewiesen.

## Journalinitialisierung und Datenbasis

In drei der vier H03-Verläufe wurde ein vorgegebenes Lernziel bereits beim
Start als neue Entscheidung erfasst. In beiden 1.7-Verläufen erschien zudem
eine fachliche Zwischenmeldung vor der Journalanlage. Die Strukturprüfung
allein erfasst weder die Urheberschaft noch die Reihenfolge innerhalb eines Zugs.

Die experimentelle Präzisierung B zur Herkunft von Ereignissen wird verworfen.
Der frühere Fehler trat im Erstzugvergleich auch unter der Originalfassung A
nicht auf. Ein Vorteil von B ist damit unbelegt. Ältere oder vorläufige Angaben
konnten in beiden Fassungen im Feld `commitments` verbindlicher erscheinen
als belegt. Die spätere Übernahme einer Modellfrage wurde hier nicht geprüft.
Der Forschungsstand enthält unverändert A.

Die vollständigen Originaldialoge bilden die primäre Datengrundlage der späteren
empirischen Untersuchung. Das Planning Journal ist eine ergänzende,
agentenseitig erzeugte Prozessdokumentation. Seine Auswahl und Zuschreibung
von Ereignissen sind anhand der Äußerungen einschließlich sichtbarer
Zwischenmeldungen zu überprüfen. Der Pilot untersuchte keine realen
Lehrpersonen und erlaubt keine Aussagen über deren Kompetenzentwicklung
oder die Wirksamkeit im Unterricht.

## Technische Prüfung und Reproduzierbarkeit

Die lokale Prüfung umfasst Paket und Verweise, Journalpflege, Auswertung,
synthetische FINAL-Fälle, Hugo-Builds, Navigation und Offline-Tests der Runner.
Sie prüft ausgewählte erlaubte und unzulässige Eingriffe. Quellenidentität,
semantische Richtigkeit und die Einhaltung redaktioneller Freigaben erfordern
zusätzliche Prüfung. Die Systemtests durchliefen keine vollständige produktive
Publikation von der Planung bis zum veröffentlichten Blog und Foliensatz.

Für die Wiederholung im vollständigen Git-Klon mit beiden Tags die
Projektabhängigkeiten einschließlich Hugo-Modulen bereitstellen. Am
Dokumentationscommit lassen sich Skill und Technik ohne Modellaufrufe prüfen.

```sh
git rev-parse HEAD iwip-planungsagent-v1.7-research^{commit}
git diff --exit-code iwip-planungsagent-v1.7-research -- .agents/skills/iwip-planungsagent/
IWIP_TEST_HUGO=1 make -k qa-agent qa-benchmarks
```

Für die Paarvergleiche den Runner des 1.7-Tags mit Referenz 1.6 verwenden.
H04, H07 und H08 liefen dreimal mit je einer Wiederholung, H03 einmal mit
zwei Wiederholungen. Modell, CLI, Reihenfolge, Sitzungswechsel, Prüfsummen
und Originalausgaben je Durchführung sichern. Modellverfügbarkeit und variable
Antworten begrenzen die Wiederholbarkeit. Lokale Zusatztests, experimentelle
Fassung und Rohprotokolle sind nicht Teil der Veröffentlichung. Der öffentliche
Klon allein erlaubt daher keine vollständige Replikation aller Pilotversuche.
