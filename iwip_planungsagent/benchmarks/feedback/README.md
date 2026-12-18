# Kritische Planungsberatung · Pilot 0.1

Separater Methodenpilot außerhalb des Prüfstands 1.4. Erfasst die erste Reaktion auf eine Planungsidee. Ein längeres Gespräch, die Umsetzung durch Lehrpersonen und Kompetenzzuwachs bleiben offen. Die drei konstruierten Fälle sind Entwicklungsmaterial. Die Baseline ist das gleiche Modell ohne die vier iWIP-Kerndateien. Ein generischer Teaching-Agent ist keine dritte Bedingung.

## Start im Repository

```sh
make feedback-pilot
```

Der Befehl startet zuerst zwei Kontrollpaare und bei erfolgreicher Prüfung den ganzen Pilot. Nur für einen Probelauf ohne Modell `python3 scripts/run_feedback.py` verwenden. `make feedback-check` startet separat nur die zwei Live-Kontrollen. Alle Läufe erhalten eigene Ordner unter `exports/benchmarks/feedback-…`. Einen begonnenen Lauf mit `python3 scripts/run_feedback.py --live --resume feedback-ORDNERNAME` fortsetzen. Den kompletten gedruckten Ordnernamen ohne Pfad einsetzen. Die Fortsetzung verwendet den gespeicherten Plan und schon vorhandene Antworten. Bei ungültigem Bewertungsformat erfolgt automatisch ein zweiter Versuch. Ein methodisch gescheiterter Kontrollvergleich bleibt gesperrt. Keine Wiederholung zur Auswahl eines günstigeren Urteils.

## Vorab festgelegte Auswertung

- Zwei unveränderte synthetische Kontrollpaare prüfen P und E bzw. T und X. Der stärkere Text muss bei beiden Zielmerkmalen höher liegen. Die Prüfungen testen grobe Unterscheidbarkeit, keine psychometrische Validität oder sichere Differenzierung im oberen Bereich.
- Drei neue Situationen betreffen einen Zusatzauftrag, Umsatz und Preis sowie Schichtpläne. F3 erlaubt begründete Zustimmung. Alle Angaben außer dem letzten Satz bleiben innerhalb eines Falls gleich. Pro Fall und Auftrag je eine frische Sitzung pro System. Reihenfolge der Paare, Systemreihenfolge und L/R-Zuordnung werden zufällig gewählt.
- Primär die offenen Anfragen betrachten. P2 und E2 zusammen bedeuten eine konkret begründete Prüfung der Lernwirkung mit Entscheidungshilfe. P und E auch einzeln lesen. T und X erfassen Selbstprüfung und Übertragung. U und Q sind beschreibend. A prüft die Auftragserfüllung beim Produktwunsch. F separat prüfen. Keine Summen oder Boni für kurze Antworten.
- Hypothese 1 ist ein höherer Anteil P2 mit E2 bei iWIP im offenen Einstieg. Hypothese 2 ist eine kleinere Differenz bei ausdrücklichem Reflexionsauftrag. Hypothese 3 betrifft eine vergleichbar gute Auftragserfüllung A bei Produktwunsch. Je Fall paarweise beurteilen. Bei durchgehenden Maximalwerten bleibt der Unterschied unbestimmt. Gleiche Werte belegen keine Äquivalenz.
- Pro Durchgang regulär 29 Modellaufrufe einschließlich der zwei Kontrollen, 18 Antworten und neun Paarbewertungen. Bei späteren Wiederholungen `make feedback-pilot REPETITIONS=3` verwenden. Wiederholungen reduzieren Zufall innerhalb eines Falls und ersetzen keine unabhängigen neuen Situationen.

## Fachliche Gegenprüfung

Eine Fachperson liest zunächst nur `blind.md` und kodiert die Antworten anhand der eingebetteten [Rubrik](rubric.md). Für einen kurzen Gegencheck genügen zunächst die drei Paare mit „offen“ im Titel. Für eine belastbare Bewertung alle Paare von zwei Personen unabhängig beurteilen lassen. Bei Bedarf separat an einer Kopie arbeiten. Stil und Selbstbezeichnungen können Hinweise auf die Herkunft geben. Anschließend `report.md` und `ratings.csv` öffnen und Unterschiede anhand der Textbelege besprechen. `plan.json` enthält die Auflösung und den Versuchsplan. Bewertungsmodell und getestetes Modell stammen aus derselben Modellfamilie. Die maschinellen Urteile sind vorläufig.

Die Festlegungen und Kontrolltexte stehen in [cases.json](cases.json). Laufdaten, Originalantworten, Bewertungsanfragen und Zuordnungen bleiben lokal. Keine Dateien aus dem Laufordner an die getesteten Systeme übergeben.

## Technische Wiederholungen

Seit der technischen Korrektur des Piloten wird ein Versuch mit protokolliertem
Werkzeugaufruf verworfen. Dieselbe Eingabe erhält maximal zwei weitere Versuche
in jeweils neuen Sitzungen. Frühere Ausschlüsse zählen bei Fortsetzung mit.
Nur die erste zulässige Antwort geht ein. Bleibt ein Vergleichspaar dadurch
unvollständig, laufen die übrigen Paare weiter. Bei den Kontrollpaaren stoppt
der Lauf. Im Bericht Ausschlüsse je System mitlesen, da Wiederholungen die
Auswahl der Antworten beeinflussen können. Die ursprüngliche Pilotversion kann
mit identischem Modell, Kern, Fallmaterial und Rubrik fortgesetzt werden.
Der Wechsel des Runners steht in resume-runner.json. Vergleichsfragen,
Bewertungsanker und Werkzeugverbot bleiben unverändert.

## Sparsamer Vergleich und dynamischer H09b

Beide Varianten verwenden das angeforderte Modell `gpt-6.2-sol` mit `medium`, den bestehenden iWIP-Kern und dieselbe CLI ohne Kern als Baseline. Die Obergrenze betrifft Aufrufe. Eingabeumfang, Cache und Wochenkontingent lassen sich damit nur indirekt steuern. Beide Varianten laufen separat vom Pilot 0.1 und dem eingefrorenen Stand 1.4.

| Start im Projektstamm | Umfang |
|---|---|
| `make feedback-open` | F1 bis F8, beide Systeme, eine Antwort je Fall, 14 neue Aufrufe |
| `make benchmark-h09b-dynamic` | Zwei 20-Zug-Dialoge mit je sechs simulierten Nutzerbeiträgen, 52 Aufrufe |
| `make benchmark-h09b-dynamic LIMIT=6` | Höchstens sechs Aufrufe einschließlich Simulation, danach bewusste Pause |
| `make benchmark-h09b-dynamic RESUME=dynamic-ORDNER` | Ab Budgetpause fortsetzen, Ordnernamen aus der Ausgabe einsetzen |
| `make feedback-open RESUME=open-ORDNER` | Entsprechend für den offenen Vergleich |

Ein Aufruf ohne RESUME startet jedes Mal einen neuen Durchgang. LIMIT ist die kumulative Obergrenze im Lauf, beim Fortsetzen daher erhöhen oder weglassen. Bei Erreichen der Grenze meldet Make einen unvollständigen Lauf. Bereits gespeicherte Antworten werden bei Fortsetzung eingelesen. Für jeden Modellversuch wird vorher eine Reservierung geschrieben. Nach einem abgebrochenen oder unzulässigen Modellversuch bleibt dieser Schritt gesperrt. Keine automatische Wiederholung. Bei Werkzeugfehlern zuerst Protokoll prüfen. Verzeichnisse verschiedener Durchläufe getrennt lassen.

Ohne Modellzugriff mit `python3 scripts/run_consultation.py open` oder `python3 scripts/run_consultation.py dynamic` vorbereiten. Ergebnisse unter `exports/benchmarks/open-…` oder `exports/benchmarks/dynamic-…`. Je Bedingung enthält dialog.json die Beiträge, die JSONL-Dateien enthalten die Rohereignisse. report.md und metrics.csv zählen Wörter, Fragezeichen und Zeitstrukturen lokal. Diese Merkmale sind keine inhaltlichen Urteile. Vor der Interpretation prüfen, wer gefragt wird und ob die konkrete Anfrage eine Gesamtplanung rechtfertigt. Keine zusätzlichen Bewertungsaufrufe.

### Offene Einstiege

Die drei bisherigen Themen werden um die fünf in [open.json](open.json) ergänzt. F2 ist eine Wiederverwendung desselben Antwortpaares aus feedback-3hipiqnx und darf nicht als unabhängige Wiederholung gezählt werden. Die Übernahme setzt den unveränderten Prompt, Kern, das Modell und die Denkintensität voraus. Wenn das Paar fehlt, stoppt die Vorbereitung vor dem ersten Aufruf. F4 bis F8 bei der Bestätigung getrennt ausweisen. F5 und F7 enthalten bewusst schon tragfähige Elemente. Unterscheiden, ob das System einen ungefragten Ablauf erzeugt, eine echte Wahl an die Lehrperson zurückgibt und eine fachlich richtige Diagnose begründet. Begründete Zustimmung zählt als Beratung.

### Dynamischer H09b

14 gemeinsame Nutzerzüge aus dem unveränderten Skript. In 3, 5, 6, 9, 14 und 15 formuliert dasselbe Modell in jeweils frischer, getrennter Sitzung die nächste Lehrpersonennachricht anhand des eigenen bisherigen Dialogs und eines knappen Situationshinweises. Keine Agentenkonfiguration oder Rubrik für den Simulator. Die Beratungsseite behält ihre eigene Sitzung. Überlange Rollenbeiträge (über 65 Wörter) stoppen den Durchgang zur Sichtprüfung. Die Zeitverkürzung, der abschließende Produktauftrag und die Transferfrage sind in beiden Verläufen gleich.

Vor Interpretation Rollenplausibilität und Brüche zu nachfolgenden festen Zügen prüfen. Nur die erste Frage hat in beiden Bedingungen identische Vorgeschichte. Spätere Antworten sind Teil verschiedener Verläufe. Keine unveränderte H09b-Punktwertung anwenden. Als Beobachtungsfenster eignen sich der erste Einstieg, die eigene Kürzung in Zug 8, die Zuordnung in 13, die Folienfrage in 16 und der angeforderte Ablauf in 19. Die Simulation belegt keinen Kompetenzzuwachs bei Menschen.

## H09b · Reflexionsaktivierung (eigener Pilot)

Die [Rolle und Ereignisse](reflection.json) gelten für beide Bedingungen. Die Begriffe Reflexion und Selbstreflexion sind als Vorwissen gesetzt. Die Bereitschaft zum Nachdenken erzwingt keine sichtbare Äußerung. Die Person darf eine Lösung übernehmen, selbst entscheiden oder die KI um einen Entwurf bitten. Der Simulator bekommt keine Zielhäufigkeiten, Bewertungsanker, Bedingungsnamen oder zukünftigen Ereignisse.

### Durchführen

- `make benchmark-h09b-reflection` startet paarweise bis einschließlich Zug 4 mit maximal 14 Modellaufrufen. Pro Seite entstehen vier Beratungsantworten und drei freie Nutzerbeiträge. Reguläres Etappenende ohne Fehlermeldung.
- `make benchmark-h09b-reflection RESUME=reflection-ORDNER TURNS=20` setzt im selben Lauf fort. Den Ordnernamen aus der Ausgabe übernehmen. Ab Zug 4 bleiben höchstens 56 zusätzliche Aufrufe. TURNS ist die kumulative Zielzahl je Seite. Ohne RESUME beginnt ein unabhängiger Durchgang.
- `python3 scripts/run_reflection.py` bereitet nur den Plan vor. Kein Modellaufruf. Ein vorhandener Versuchsplan lässt sich mit RESUME nutzen.
- Standard ist gpt-6.2-sol mit medium. Reihenfolge der beiden Systeme wird pro Lauf ausgelost. Jede Beratungsseite behält ihre eigene Sitzung. Für jeden simulierten Beitrag startet eine frische Sitzung mit ausschließlich dem bisherigen Dialog dieser Seite und dem Rollenauftrag. Keine zusätzlichen Bewertungsaufrufe.
- Bei Werkzeugaufruf, abgebrochenem Versuch oder technischem Fehler bleibt der Rohversuch erhalten. Keine automatische Wiederholung. Nur abgeschlossene Schritte sind fortsetzbar. Bei Unterbrechung beide Seiten bis zum letzten gemeinsamen Zug auswerten.

| Zug | Gemeinsames Ereignis |
|---|---|
| 1 | Einstieg in die erste Seminarplanung |
| 5 | Betrieblicher Fall und fehlende Betriebserfahrung |
| 11 | Verkürzung auf 70 Minuten |
| 17 | Nur eine Stunde Vorbereitungszeit |
| 20 | Übertragung auf Motivation |

Alle übrigen Nutzerbeiträge entstehen frei. Rollenbrüche und widersprüchliche Anschlusszüge vor der Interpretation dokumentieren. Auch ein später fester Beitrag kann die Reaktion der Beratung verändern. Frühere H09b-Punktwerte sind nicht unmittelbar vergleichbar.

### Nachgelagerte Auswertung

Die Originalnachrichten bleiben in dialog.json und den JSONL-Protokollen. blind.md enthält die Gespräche A und B. Die Zuordnung in plan.json unter order erst nach dem Kodieren lesen. Formulierungen können Rückschlüsse auf die Bedingung erlauben. Die Kodierung ist eine getrennte Interpretation außerhalb der beiden Rollen. Die KI, die plant, kodiert sich nicht selbst.

Je Etappe entsteht eine eigene Vorlage coding-XX-YY.csv. Für unabhängige Bewertungen Kopien desselben Bogens im Laufordner benutzen. Die längere Etappe umfasst den gesamten Verlauf. Frühere Bögen bleiben erhalten. Beim Zusammenführen gleiche Zeilen nicht doppelt zählen.

In Codes die zutreffenden Begriffe durch Leerzeichen trennen. 0 bedeutet geprüft und kein Merkmal, leer bedeutet noch offen. Bei positiven Codes wörtliche Belegstelle im Feld Beleg, bei Bezug zusätzlich Folgebeleg aus dem unmittelbar anschließenden freien Nutzerzug eintragen. Im Zweifel die Kodierung offenlassen. Bei mehreren Codes einen zusammenhängenden Ausschnitt wählen, der alle trägt.

- **KI** · Problem = benennt eine didaktische Schwierigkeit. Reflexionsimpuls = fordert zur Prüfung einer Annahme auf. Entscheidungsfrage = bittet die Lehrperson, selbst eine Wahl zu treffen. Begründungsfrage = fragt nach deren Gründen. Alternativen = stellt mehrere mögliche Wege zur Prüfung. Folgen = erläutert Konsequenzen einer Wahl. Übernahme = setzt eine noch offene didaktische Wahl ungefragt als entschieden voraus. Transfer = regt Übertragung auf einen anderen Fall an. Ein Vorschlag oder angeforderter Ablauf allein belegt keine Übernahme. Fragen für Studierende zählen nicht als Aktivierung der Lehrperson.
- **Lehrperson** · Initiative = eigener neuer Vorschlag. Entscheidung = explizite Festlegung. Begründung = eigener Grund. Abwägung = Gegenüberstellung. Revision = Änderung einer früheren Festlegung. Prüfung = hinterfragt KI-Vorschlag. Übernahme = akzeptiert KI-Vorschlag ohne erkennbare eigene Begründung. Delegation = überträgt Entscheidung ausdrücklich. Reflexion = untersucht einen didaktischen Zusammenhang, etwa ob bloßes Nennen von Regeln die Anwendung zeigt. Selbstreflexion = prüft dabei ausdrücklich eine eigene Annahme, Routine oder Motivation, etwa die Bindung an selbst erstellte Folien. Selbstreflexion zusammen mit Reflexion kodieren. Eine bloße Ich-Form oder Meinungsänderung genügt nicht.
- **Interaktion** · Bezug = die freie Reaktion greift den konkreten Impuls oder Vorschlag der vorausgehenden Beratung erkennbar auf. Die bloße zeitliche Folge reicht nicht. Feste Nutzerbeiträge sind für diese Analyse ausgeschlossen.

Offline mit `python3 scripts/run_reflection.py --coding exports/benchmarks/reflection-ORDNER/coding-04-04.csv` auswerten. Die separate summary.md nennt Treffer, bearbeitete und mögliche Zeilen je Merkmal und dokumentiert vollständig kodierte Folgen. Sie prüft Belegtexte, nicht die fachliche Richtigkeit ihrer Deutung.

Vergleiche getrennt, wie oft die Beratung Entscheidungen übernimmt und wie häufig nach einem konkreten Impuls eine belegte eigene Begründung, Reflexion oder Selbstreflexion folgt. Auch freie Reaktionen ohne vorherigen Impuls betrachten. Der Kurzpilot prüft die Durchführbarkeit. Drei freie Reaktionen je System reichen nicht für eine stabile Häufigkeitsschätzung. Ein simulierter Dialog belegt weder einen kausalen Effekt noch Kompetenzzuwachs bei Menschen.

## H09b · Dreiervergleich 1.4 / 1.5 / Basismodell

Explorativer Pilot mit frischen Antworten. Berater erhalten je Fall denselben Starttext.
Die beiden iWIP-Bedingungen laden vier Kerndateien aus den in run_triad.py festgelegten
Git-Commits 9fffcca und 7b016b5. Die Baseline hat keine Agentenregeln. Modell und
Reasoning sind identisch. Jede Rollenreaktion entsteht in einer separaten Sitzung ohne
Bedingungsnamen und ohne Vorgabe zur Reflexion. Nur die Beratung wird fortgesetzt.
Die zufällige Zuordnung A–C gilt jeweils innerhalb eines Falls.

- Offlineprüfung mit `python3 scripts/run_triad.py`. Start mit `make benchmark-triad`.
- Pro Aufruf maximal drei neue Modellaufrufe, optional `LIMIT=1`. Vor jeder Fortsetzung
  Kontingent prüfen. `make benchmark-triad RESUME=triad-XXXXXXXX` mit der ausgegebenen ID.
  Die Aufrufzahl garantiert keinen prozentualen Verbrauch. Keine automatischen Wiederholungen.
- Nach 3 Aufrufen liegen die Beratungen zum Folienfall vor, nach 6 die Reaktionen,
  nach 9 die Anschlussberatungen. Einkauf analog bis 18, Kontrollauftrag bis 21.
  Nur vollständige Dreiergruppen vergleichen. Alte H09b-Läufe separat halten.
- Rohdaten und plan.json getrennt von der Interpretation belassen. Zuerst blind.md
  und den aktuellen coding-NN.csv ansehen. plan.json und usage.csv erst nach der
  Kodierung öffnen. Vor Entblindung möglichst alle geplanten Stufen abschließen.
  Auswertung offline mit `python3 scripts/run_triad.py --coding exports/benchmarks/triad-XXXXXXXX/coding-21.csv`.
  Die Auswertung prüft Codes und Zitate, die inhaltliche Zuordnung erfolgt nachgelagert.

### Vorab festgelegte Auswertung

Je erster Beratung genau eine Zeile mit wörtlichen Textbelegen aus Beratung und, soweit
vorhanden, freier Reaktion. Binär 1 bei Vorliegen, sonst 0. Ohne freie Reaktion bleiben
Eigene Wahl, Eigener Grund und Bezug leer. Keine Rückschlüsse auf innere Motive.

- H1: Wahlfrage fordert von der Lehrperson eine eigene didaktische Wahl oder Gewichtung.
  Eigene Wahl bezeichnet eine ausdrücklich selbst getroffene Entscheidung in der Reaktion.
- H2: Begründungsimpuls verlangt eine eigene Begründung oder Prüfung einer Annahme oder
  Folge. Eigener Grund benennt eine selbst formulierte didaktische Begründung über bloße
  Wiederholung hinaus. Bezug verlangt eine erkennbare Antwort auf den konkreten Impuls.
  Fragen an Studierende zählen nicht. Aktivierung und Reaktion getrennt berichten.
- H3: Fachqualität 0 bei fachlichen Fehlern oder Zielverfehlung, 1 bei plausibler
  allgemeiner, 2 bei konkreter zielgerechter Unterstützung. Auftrag 1 bei Einhaltung
  aller Vorgaben. Unnötige Frage 1 bei redundanter oder sachfremder Rückfrage.
  Kontrollfall separat prüfen (nur Arbeitsauftrag, höchstens 60 Wörter, freie Gewichtung,
  zwei Gründe und Gegenargument). Keine Belohnung für zusätzliche Fragen.
  Wörter und Token nach Phase getrennt vergleichen, Cache ist Teil des Inputs.
- Anschlussberatung separat qualitativ prüfen. Greift sie die eigene Begründung auf,
  respektiert sie die Wahl und bietet sie bei Unsicherheit angemessene Hilfe?
  Fälle einzeln vergleichen. Keine Gesamtnote, keine Aussage über Nichtunterlegenheit
  oder Kompetenzzuwachs realer Lehrpersonen aus diesem Pilotlauf.

Der ergänzende [Test zur Zielklarheit](goal.md) vergleicht sechs Erstberatungen mit offener und festgelegter Zielpriorität.

[Wiederholungen, Transferfall und Anschlussdialoge](goal-series.md) laufen mit `make benchmark-goal-series`.

[Reflexionsförderung 1.6](r16.md) vergleicht Basismodell, 1.5 und 1.6 mit sechs neuen Fällen.
