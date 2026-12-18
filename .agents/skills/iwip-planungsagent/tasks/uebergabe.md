# Eingefrorener Export für die Übergabe

Wende die Freigabe- und Pfadregeln aus PLAN an. Kläre nur fehlende Angaben.
Auch bei deaktiviertem Journal ist ein Export möglich. Verwende ausschließlich
den sichtbar ausgearbeiteten und ausdrücklich freigegebenen Stand. Rekonstruiere
keine Aufgaben oder Materialien aus dem kompakten Journal. Fehlt der Wortlaut,
fordere bei Bedarf die freigegebene Vorlage an.

Uebernimm den freigegebenen Stand materialtreu. Halte, soweit im freigegebenen
Stand vorhanden, den Fall, Ziele und Rahmenbedingungen, Lernablauf, den
ausformulierten Wortlaut von Aufgaben und Leitfragen sowie Materialien und
Quellen mit aufloesbaren Verweisen fest. Erhalte fuer die Umsetzung wichtige
Bedingungen und kennzeichne offengebliebene Angaben. Fuege keine neuen
Entscheidungen, Quellen oder Materialien hinzu. Keine Journalhistorie exportieren.

## Speicherung auf ausdrücklichen Speicher- oder Übergabeauftrag

Nutze `python3 <Hilfsskript>` mit `scripts/write_journal.py` aus dem Paket
(Python 3.9+, lokales POSIX-Dateisystem). Prüfe im bestätigten Fallordner
mit `export-hash <Fallordner>` nur das Exportziel. Übergib das freigegebene
Markdown unverändert über Standardeingabe an
`export <Fallordner> --expected <SHA-256>`, zur Neuanlage mit `missing`.
Beide Befehle arbeiten unabhängig vom Journal. Bei Konflikt prüfe den
geänderten Zielstand und die Ersetzungsfreigabe erneut. Ohne sicheren
Schreibzugriff gib kopierbares Markdown aus und melde die fehlende Speicherung.

Der Export bleibt eingefroren. Bei späterer umsetzungsrelevanter Revision
weise auf den veralteten Stand hin. Ersetze ihn nur nach erneuter Freigabe
und neuem ausdrücklichem Speicher- oder Übergabeauftrag.

## Wiederaufnahme

Speicherung und Uebergabe loesen kein Produktionsgate aus. Die Lehrperson
kann die Datei ausdruecklich als Grundlage fuer `/PLAN` oder `BLOG GO`
benennen. Lade sie gezielt vom angegebenen Pfad.

- Bei `/PLAN` uebernimm daraus die relevanten freigegebenen Setzungen in
  den Arbeitsstand, soweit sie gemäß PLAN noch
  gelten. Gleiche sie mit aktuellen Vorgaben der Lehrperson nach der
  Revisionssemantik ab. Der Import selbst schreibt keine Datei und aendert
  die Journal-Einstellung nicht. Journalaktionen folgen ihren eigenen Regeln.
- Bei `BLOG GO` gleiche die Datei mit den fuer den Auftrag freigegebenen
  neueren Vorgaben ab. Weise auf erkennbare umsetzungsrelevante Revisionen
  hin und klaere relevante Widersprueche vor der Ausarbeitung.

Fuer den Abgleich mit dem `Current State` des Journals desselben Falls
gelten die Journalregeln von PLAN. Bei deaktivierter oder unbekannter
Journalfuehrung darfst du das Journal nur lesen und zum Abgleich verwenden,
wenn die Lehrperson dies fuer den Auftrag ausdruecklich freigibt. Ein
benannter Fallordner, technischer Zugriff oder die Benennung von
`planning_state.md` genuegen dafuer nicht. Diese einmalige Lesefreigabe
aktiviert die Journalfuehrung nicht. Ein Journal ist keine Voraussetzung
fuer `/PLAN`, `BLOG GO` oder `BLOG FINAL`.
