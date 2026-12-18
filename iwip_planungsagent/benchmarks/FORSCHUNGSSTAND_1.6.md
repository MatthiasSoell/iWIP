# Forschungsstand des iWIP-Planungsagenten 1.6

Stand 18.12.2026. Der annotierte Tag `iwip-planungsagent-v1.6-research` markiert den
produktiven Skill unter `.agents/skills/iwip-planungsagent/` im Commit
`fb83091492529f44fb967558f3672df54edd44fb`. Für die vollständigen Prüfwerkzeuge
den separaten Abschlusscommit mit dieser Datei verwenden. Bei einer Wiederholung
dessen Commit-ID und den Agentenstand getrennt protokollieren.

| Agent | Commit | Funktion laut [Versionshinweisen](../../.agents/skills/iwip-planungsagent/README.md) |
|---|---|---|
| 1.4 | `9fffcca` | Eigenständig nutzbarer Planungskern mit Journalführung ab Planungsbeginn. |
| 1.5 | `7b016b5` | Trennt Klärungsfragen von Reflexionsimpulsen und greift Gründe der Lehrperson auf. |
| 1.6 | `fb83091` | Regt eine Abwägung an, wenn Prioritäten zu unterschiedlichen Aufgaben, Hilfen oder Sicherungen führen. Bei einem gemeinsamen nächsten Schritt kann die Planung direkt weitergehen. |

## Prüfgegenstände und Vergleichsbedingungen

Die [Benchmark-Suite](README.md) hat eine eigene Versionsfolge. Der Tag
`benchmark-v1.0` bezeichnet den früheren Stand. [Freeze 1.4](freeze-1.4.sha256)
sichert 35 Dateien der acht H-Fälle einschließlich Runner und H03-Prüfer.
Die [Beratungspiloten](feedback/README.md) liegen außerhalb dieses Freeze.

| Instrument | Gegenstand und Vergleich |
|---|---|
| T03, T04, H01, H03 | Journalstart, reine Analyse ohne Planungsauftrag, begrenzte HTML-Ausgabe und Wiederaufnahme aus dem Journal. |
| H01–H04, H07, H08 | Zusätzlich Revision, Lieferantenauswahl, Zielklärung und Ziel-Mittel-Spannungen. Der Paarvergleich umfasst H04, H07 und H08. |
| H09a, H09b | Erste Seminarplanung mit 8 bzw. 20 vorgegebenen Zügen. Dynamische Variante mit sechs simulierten Beiträgen. Der Reflexionspilot erfasst eigene Abwägungen und die Anschlussberatung. |
| Feedback und offene Einstiege | Kritische Erstberatung mit und ohne die vier iWIP-Kerndateien beim gleichen Basismodell. Diese Baseline gilt auch für die H09-Paarvergleiche. |
| Triad, [Zielklarheit](feedback/goal.md), [Serie](feedback/goal-series.md) | Basismodell, 1.4 und 1.5. Eigene Wahl und Begründung, offene oder gesetzte Priorität, zwei Wiederholungen und Transfer auf Preisbildung. |
| [R16](feedback/r16.md) | Basismodell, 1.5 und 1.6 in sechs Fällen. Wahl und Begründung, Annahmenprüfung, Anpassung und unnötige Interventionen getrennt kodieren. Optional folgen Dialoge zu R1 und R3. |
| [R16-Replikation](feedback/r16-replikation.md) | Nach dem Pilot ausgewählte Fälle R1 und R5. Je zwei neue Erstberatungen pro Fall und System, insgesamt zwölf Sitzungen ohne Folgezüge. Pilot separat halten. |

## Wiederholung aus dem Projektstamm

Vollständige Git-Historie mit den genannten Commits und Tags, Python 3.9 oder
neuer, Make und Ruby bereitstellen. Die Gruppen `tech` und `all` benötigen
zusätzlich die Hugo-Buildumgebung. Lokal ohne Modellzugriff prüfen:

```sh
git rev-parse HEAD iwip-planungsagent-v1.6-research^{commit}
git diff --exit-code iwip-planungsagent-v1.6-research -- .agents/skills/iwip-planungsagent/
python3 scripts/audit_benchmarks.py --freeze-only
make qa-prompts qa-benchmarks
python3 scripts/test_check_h03_journal.py
```

Die folgenden Beispiele starten **Live-Aufrufe** über eine angemeldete Codex-CLI.
Einzeln nach Untersuchungsfrage auswählen. Die Skripte fordern standardmäßig
`gpt-6.2-sol` mit Reasoning `medium` an. R16 prüft den lokalen 1.6-Kern und
den aus Git geladenen 1.5-Kern anhand festgelegter Hashwerte.

```sh
make benchmark-tech
make benchmark-compare REPETITIONS=1
make feedback-pilot
make benchmark-h09b-reflection TURNS=4
make benchmark-triad LIMIT=3
make benchmark-goal
make benchmark-goal-series LIMIT=30
make benchmark-r16 LIMIT=18
make benchmark-r16-replikation LIMIT=12
```

Für Fortsetzungen die jeweilige Laufkennung mit `RESUME` angeben.
R16 mit `DIALOG=1` im selben Lauf um die Dialogphase ergänzen.
`feedback-open` benötigt das kompatible lokale F2-Antwortpaar aus
`feedback-3hipiqnx`. Ein Git-Klon allein reicht dafür nicht aus.
Modellverfügbarkeit, Änderungen am Dienst, zufällige Reihenfolgen und variable
Antworten begrenzen die Wiederholbarkeit. CLI-Version, Einstellungen,
Laufplan und Originalausgaben je Durchführung separat aufbewahren.

## Daten und Aussagegrenzen

Die versionierten Instrumente dienen der Entwicklung und technischen sowie
didaktischen Evaluation. Laufdaten unter `exports/benchmarks/`, die lokale
Pilotanalyse unter `audit_1_4/` und Arbeitsstände unter
`iwip_planungsagent/entwicklung/` bleiben außerhalb des Abschlusscommits.
Die Prüfsummen sichern die Instrumente. Lokale Resultate erfordern eine eigene Sicherung.

Simulierte Lehrpersonen erlauben keine unmittelbaren Rückschlüsse auf reale
Reflexionsprozesse oder die Entwicklung professioneller Planungskompetenz.
Primärdaten der empirischen Untersuchung sind die originalen Chatverläufe.
Das Journal ergänzt sie als strukturierte Dokumentation. Bereits die Auswahl
dokumentationswürdiger Entscheidungen durch den Agenten ist eine semantische
Selektion. Wissenschaftliche Interpretationen erfolgen außerhalb des produktiven
Planungsagenten. Empirische Rohdaten bleiben getrennt von den Prüfwerkzeugen.
