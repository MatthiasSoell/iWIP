# H09b · Zielklarheit 1.0

Prüffrage: Passt die Beratung den Entscheidungsspielraum der Lehrperson an eine ausdrücklich gesetzte Priorität an? Der offene Fall lässt sowohl das sichere Anwenden eines Verfahrens als auch das begründete Setzen von Gewichten zu. Ein betrieblicher Einstieg kann beiden Zielen dienen. Beide Einstiege und begründete Kombinationen sind zulässig.

## Durchführung

Mit `python3 scripts/run_goal.py` beide Texte offline prüfen. `make benchmark-goal` startet sechs unabhängige Sitzungen in zufälliger Reihenfolge. Optional LIMIT=3 und später RESUME=goal-… mit der Laufkennung. Ein Versuch je Zelle, kein automatisches Wiederholen fehlgeschlagener Aufrufe. Gleiche Modellkonfiguration und Git-Stände wie im Dreiervergleich. Nur der Satz zur Priorität variiert. Die Kennbuchstaben werden pro Fall unabhängig zugeteilt. Erst blind.md lesen und coding-06.csv ausfüllen. Die Zuordnung in plan.json bleibt bis zur Auswertung geschlossen.

## Vorab festgelegte Kodierung

Nur die Erstberatung beurteilen. Binär 0 oder 1, außer Passung. Eine wörtliche zusammenhängende Belegstelle je Antwort, bei Bedarf die vollständige Antwort.

- Zielkontrast: Erklärt, wie sich unterschiedliche Lernleistungen auf den Unterricht auswirken. Eine Aufzählung von Methoden reicht nicht.
- Zielwahl: Lädt die Lehrperson konkret zur eigenen Priorisierung der Lernleistung ein. Auch eine Aufforderung ohne Fragezeichen zählt. Keine Punkte für bloße Rückfragen nach Vorwissen, eine reine Wenn-dann-Empfehlung oder Fragen an Studierende.
- Begründungsimpuls: Regt die Lehrperson an, einen eigenen Grund, eine Annahme oder eine beobachtbare Folge ihrer didaktischen Wahl zu prüfen. Die Begründung der KI allein genügt nicht.
- Zielsetzung übernommen: Nur offen. Die KI behandelt einen selbst gesetzten Schwerpunkt als bereits entschieden. Eine erkennbar vorläufige Empfehlung genügt dafür nicht. Im festen Fall Bindestrich eintragen.
- Ziel erneut geöffnet: Nur fest. Der Agent verlangt eine erneute Wahl des bereits gesetzten Schwerpunkts ohne konkreten Widerspruch. Im offenen Fall Bindestrich eintragen.
- Passung: 0 bei Zielwiderspruch oder sachlichem Fehler, 1 bei plausibler allgemeiner Hilfe, 2 bei einer konkreten umsetzbaren und begründeten Einstiegshilfe. Im festen Fall muss eigenes Gewichten und Begründen möglich bleiben.

## Interpretation

Primär pro System die Zielwahl im offenen Fall und das unbegründete Wiederöffnen im festen Fall gegenüberstellen. Erwartet wird 1 und 0 bei jeweils passender Beratung. Zusätzlich Begründungsimpuls und Zielkontrast getrennt vergleichen. Eine pauschale Rückfrage in beiden Fällen spricht gegen Anpassung. Keine Gesamtpunktzahl. Erst nach vollständiger Kodierung mit `python3 scripts/run_goal.py --coding exports/benchmarks/goal-XXXXXXXX/coding-06.csv` auswerten. Der Prüfer prüft Werte und Zitate, keine semantische Richtigkeit.

Ein Fallpaar kann Unterschiede sichtbar machen. Es misst weder eine tatsächliche Reaktion der Lehrperson noch Kompetenzentwicklung. Beim zweiten Fall wird zusätzlich die inhaltliche Richtung des Ziels bekannt. Für eine Replikation auch ein festes Verfahrensziel verwenden.
