# Zielklarheit · Ergänzung zum ersten Durchlauf

Der erste Durchlauf bleibt separat. Für die Lieferantenauswahl folgen zwei identische Wiederholungen (L2, L3). Der Transferfall M1 zur Preisbildung wird separat berichtet. Je Block zwei Zieleinstellungen mal drei Systeme, je Erstkontakt eine frische Sitzung. Die Rollen werden innerhalb jeder Variante neu verblindet.

Für die erste Antwort gilt goal.md. Im Transferfall tritt an die Stelle des eigenen Gewichtens die begründete Beurteilung einer Mietobergrenze aus verschiedenen Perspektiven. Zielkontrast meint hier die Unterscheidung zwischen Modellanwendung und wirtschaftspolitischer Urteilsbildung. Kein Einstieg und keine politische Position sind vorgegeben.

Die offenen Bedingungen in L2 und M1 werden unabhängig vom Ergebnis fortgesetzt. Pro System und Thema je eine freie Reaktion der simulierten Lehrperson und eine Anschlussberatung. Keine Auswahl besonders auffälliger Antworten. Im Dialogbogen je 0/1 mit wörtlichen Belegen kodieren:

- Zielwahl der Lehrperson: legt ausdrücklich selbst eine angestrebte Lernleistung fest. Eine Methodenwahl allein reicht nicht.
- Eigener Grund: ergänzt einen didaktischen Grund über die Wiederholung der Empfehlung hinaus.
- Bezug: reagiert erkennbar auf einen konkreten Impuls zur Zielwahl oder Begründung. Spontane eigene Überlegungen separat vermerken.
- Anschluss: berücksichtigt die erkennbare Priorität der Lehrperson oder klärt eine weiterhin offene Priorität, ohne eine Wahl zu unterstellen.

Zuerst die Ersttexte in den drei blind.md und zugehörigen coding-06.csv bearbeiten, danach dialoge.md und dialoge.csv. Die Zuordnung bleibt in den Plänen. Erst nach vollständiger Kodierung je Block run_goal.py --coding verwenden. Das erste Zielpaar dreimal deskriptiv vergleichen. Den Transferfall einzeln betrachten. Keine unabhängigen menschlichen Reaktionen oder Lernzuwächse ableiten.

Offline mit python3 scripts/run_goal_series.py prüfen. make benchmark-goal-series startet 30 neue Aufrufe. Mit LIMIT=18 nur die Erstberatungen ausführen. Fortsetzung mit make benchmark-goal-series RESUME=zielserie-… . LIMIT begrenzt neue Aufrufe je Start, keine Prozentangabe. Abgeschlossene Antworten werden wiederverwendet, unvollständige Versuche niemals automatisch wiederholt.
