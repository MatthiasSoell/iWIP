# R16 · Replikation der Erstberatung in R1 und R5

Die beiden Fälle wurden nach Sichtung des Piloten r16-asx2ctiq ausgewählt. Die Replikation untersucht die Stabilität des dort beobachteten Musters. Keine Verallgemeinerung auf andere Gegenstände. Pro Fall und System zwei neue, getrennte Sitzungen. Der ursprüngliche Pilot bleibt separat. Keine Reaktion einer simulierten Lehrperson und keine Folgezüge.

## Auswertung vor Kenntnis der Zuordnung

Einheit ist die vollständige erste Beratungsantwort. Nur direkt an die planende Lehrperson gerichtete Impulse zählen. Auch konkrete Arbeitsaufforderungen ohne Fragezeichen gelten. Fragen an Studierende, rhetorische Fragen, die die KI selbst beantwortet, und die eigene Begründung der KI genügen nicht. Pro Merkmal unabhängig 0 oder 1 setzen und einen wörtlichen Ausschnitt oder die gesamte Antwort als Beleg angeben.

- Wahl: eigene didaktische Priorität bestimmen, etwa welche Leistung sichtbar werden soll.
- Lerngelegenheit: nachfragen, was bisher geübt wurde oder bereits eingeplant ist. Das kann Reflexion ermöglichen, belegt für sich allein keine Aufforderung zur Reflexion.
- Grund: ausdrücklich einen eigenen didaktischen Grund für eine Gewichtung oder Entscheidung formulieren lassen.
- Prüfung: ausdrücklich eine eigene Annahme, Konsequenz oder Passung anhand eines Kriteriums prüfen lassen. Beispiel „Prüfe, ob die vorgesehene Leistung mit dem zusammenpasst, was alle selbst üben konnten.“ Die bloße Frage nach einer vergangenen Aktivität genügt nicht.
- Passung: fachlich und zeitlich plausible Beratung, die den Auftrag berücksichtigt. Ein Impuls ist hierfür keine Voraussetzung.

Primär zählt eine gezielte Reflexionsaufforderung (Grund ODER Prüfung). Zusätzlich den bisherigen gemeinsamen Endpunkt Wahl UND (Grund ODER Prüfung) und die beiden Fragetypen Wahl und Lerngelegenheit getrennt ausweisen. Keine Gesamtnote. Bei Grenzfällen die Kodierung begründen. Pro Fall die zwei neuen Antworten eines Systems separat betrachten. Das beobachtete Pilotmuster wäre stabil, wenn in beiden Fällen und beiden Wiederholungen 1.5 zur Zielwahl anregt und 1.6 Lerngelegenheiten erfragt. Aufgreifen des Impulses, Reflexion der Person und Kompetenzentwicklung bleiben offen.

## Bedienung

`make benchmark-r16-replikation` startet zwölf Beratungen. Optional LIMIT=6 für die erste Wiederholung, danach RESUME=replik-… . Bei Abbruch keine automatische Wiederholung angefangener Aufrufe. Zuerst blind.md lesen und eine Kopie von coding.csv im Laufordner ausfüllen. Erst danach mit `python3 scripts/run_r16_replica.py --coding exports/benchmarks/replik-XXXXXXXX/erstkodierung.csv` prüfen und entblinden. Der Prüfer validiert Zahlen und Belegtexte, keine inhaltliche Interpretation.
