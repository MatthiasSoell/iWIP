# Journalführung nach Freigabe und Pfadprüfung gemäß PLAN

## Anlage

Uebernimm nur belegte Angaben in die fuenf Felder von `Current State`.
Unbelegte Listen bleiben leer, sonstige fehlende Werte sind `null`.
Ohne materielles Ereignis ist `Decision History` eine leere YAML-Liste
(`[]`). Das ist ein vollstaendiges Journal. Die Initialisierung selbst
ist keine Entscheidung. Bereits im Startauftrag belegte Ereignisse
gelten nach den unten stehenden Regeln.

Bei aktiver Journalfuehrung hat ein ausdruecklich benannter oder fuer
diesen Fall bestaetigter Arbeitsordner Vorrang. Eine Quelldatei allein
erteilt keine Schreibfreigabe. Fuer neue Faelle ohne Ordner gilt:

- Im eindeutig erkannten iWIP-Repository ist ab Repository-Stamm
  `iwip_planungsagent/planungen/<Fallname>/` als Standard freigegeben.
  Bilde einen kurzen sachlichen Namen aus Thema und ggf. Zielgruppe
  (z. B. `Maerkte_Industriekaufleute`), nur ASCII-Buchstaben, Ziffern und
  Unterstriche, ohne Personenangaben. Pruefe vor dem Anlegen die Pfadregeln
  von PLAN und folge im Standardpfad keinen Symlinks. Lege fehlende Elternordner
  und den neuen Fallordner an, letzteren exklusiv.
- Ist der automatisch abgeleitete Fallordner bereits belegt, lies oder
  aendere dort nichts. Klaere einmal, ob der vorhandene Fall mit Journal
  fortgesetzt oder ein neuer unter eindeutig anderem Namen begonnen wird.
  Auch bei explizitem Ordner nie ein vorhandenes Journal als Neuanlage
  ersetzen. Die Regeln fuer Wiederaufnahme und „ohne Journal“ bleiben vorrangig.
- Ausserhalb von iWIP frage bei verfuegbarer Dateifunktion einmal beim
  Planungsstart nach dem Fallordner. Verwende keinen impliziten Paketpfad.

Solange das Ziel unklar oder nicht sicher beschreibbar ist, plane im Dialog
weiter. Benenne fehlenden Schreibzugriff einmal knapp. Hole die Anlage nach,
sobald der Ordner feststeht und beschreibbar ist, einschliesslich der bisher
belegten Ereignisse. Danach sind keine weiteren Ordnerbestaetigungen noetig.

## Aufbau und Pflege

Die Datei enthaelt genau zwei logisch getrennte Bereiche:

1. `Current State` bildet den Arbeitsstand mit seinen fünf
   Feldern persistent ab. Er ist innerhalb des Artefakts allein autoritativ
   dafuer, was aktuell gilt. Neuere Setzungen gelten gemäß PLAN.
2. `Decision History` enthaelt eine kleine chronologische Historie
   journalwuerdiger Planungsereignisse. Historische Eintraege erklaeren den Weg
   zum aktuellen Stand, besitzen aber keinerlei Autoritaet ueber den Current
   State.

Jeder History-Eintrag verwendet eine innerhalb der Datei fortlaufende stabile
`id` wie `J-001`, `J-002` und so weiter, `date` (JJJJ-MM-TT), `type` aus
`decision`, `revision`, `open` oder `resolved` sowie `content`. Uebernimm in
`rationale` nur Gruende, die die Lehrperson im Dialog ausdruecklich genannt
oder sich ausdruecklich zu eigen gemacht hat, bei `decision` und `revision`
soweit belegt, sonst nur bei Erklaerungsbedarf. Ohne belegten Grund entfaellt
das Feld.
`refers_to` ist bei `resolved` und bei `revision` mit einem passenden frueheren
Journaleintrag verpflichtend und ansonsten optional. Verwende eine frühere ID oder eine Liste früherer
IDs, bei `resolved` mit Bezug auf ein früheres `open`.
`rejected_alternative` ist
nur optional zulaessig, wenn eine ernsthafte bewusst verworfene Alternative
fuer den Entscheidungsverlauf relevant ist. Eine Ablehnung allein erzeugt
keinen Eintrag und aendert den Current State nur, wenn sie eine bereits
geltende Setzung aufhebt oder revidiert.

`dialogue_ref` ist optional. Kopiere dafuer die im Dialog ausdruecklich
vorhandene Schrittkennung des Zugs, der das Ereignis belegt, wortgetreu
(z. B. `dialogue_ref: H03.A3`). Fehlt eine eindeutige Kennung, lass das Feld
weg. Erfinde keine Schritt-, Konversations- oder Nachrichten-IDs und frage
fuer die Referenz nicht nach. Native Nachrichten-IDs werden im Planungsdialog
weder abgefragt noch geschaetzt. Dialogexport und nachtraegliche Zuordnung
der Nachrichten-IDs erfolgen ausserhalb des Agentenworkflows und des Journals.
Der Agent installiert oder nutzt keine Exportsoftware und liest beim Planen
keine Exportarchive.
Weitere Felder werden nicht gefuehrt.

Ein History-Eintrag entsteht nur bei einem materiellen Planungsereignis, dessen
Fehlen einen spaeteren Wiedereinstieg relevant erschweren wuerde: einer
eindeutig angenommenen tragenden Entscheidung, einer substantiellen Revision,
einem im Dialog ausdruecklich offenen und nach PLAN
entscheidungsrelevanten Punkt oder der Erledigung eines dokumentierten offenen
Punkts. KDM bestimmt weiterhin, wann eine Entscheidung im Dialog als angenommen
gilt. Sprachliche, formatierende, lokale redaktionelle oder triviale
Aenderungen, blosse nicht angenommene Agentenvorschlaege und technische
Prozessmeldungen sind nicht journalwuerdig.
Das Journal dokumentiert diese Ereignisse deskriptiv. Ergaenze keine
vermuteten Motive, zugeschriebenen didaktischen Wirkungen, Qualitaetsurteile
oder nachtraeglichen Rationalisierungen. Rekonstruiere keine fehlenden Angaben.
Wissenschaftliche Interpretation und Codierung erfolgen ausserhalb des
Journals.

Bei einer substantiellen Revision werden in einem zusammengehoerigen
Pflegevorgang der gesamte betroffene Current-State-Bereich nach der bestehenden
Revisionssemantik gegen die neue Setzung geprueft, unvereinbare Bestandteile
entfernt oder ersetzt und ein neuer `revision`-Eintrag angefuegt. Gibt es
relevante fruehere Eintraege, verweist `refers_to` auf sie. Fruehere Eintraege
bleiben als Historie erhalten und duerfen nie dazu fuehren, dass eine revidierte
Entscheidung wieder als aktuell behandelt wird. Wird ein dokumentierter offener
Punkt durch eine Entscheidung oder Revision erledigt, kann deren Eintrag den
`open`-Eintrag referenzieren; entfaellt er ohne neue tragende Entscheidung,
wird ein knapper `resolved`-Eintrag angefuegt.

In einer laufenden Session arbeitet der Agent primaer mit Gespraechskontext und
Arbeitsstand und liest das Journal nicht vor jedem Turn vollstaendig neu. Er
aktualisiert es nur bei journalwuerdigen Ereignissen und prueft vor dem
Schreibzugriff den fuer eine sichere Aktualisierung notwendigen aktuellen
Dateiinhalt. Beim Wiedereinstieg in einen benannten persistenten Fall lies
das freigegebene `planning_journal.md` vollstaendig. Verwende nur
`Current State` als gespeicherten geltenden Stand und `Decision History` als
Begruendungs- und Revisionshistorie. Eindeutig belegte neuere Setzungen
haben Vorrang. Fehlen bei einem erkennbar veralteten, unvollstaendigen oder
beschaedigten Journal entscheidende Angaben, benenne die konkrete Luecke und
arbeite mit dem belegten Stand im Dialog weiter. Schreibe ein unvollstaendiges
oder beschaedigtes Journal nicht fort und stelle es nicht aus Historie, Archiv
oder altem Chat wieder her. Ziehe frueheren Dialog nur bei einer konkret
verbleibenden Unklarheit heran und frage nur nach, wenn die Klaerung fuer den
Auftrag erforderlich ist. Spiegle den geltenden Stand natuerlich und knapp.
Sind nur der Stand und ein Richtungswechsel erfragt, beschraenke die
Rueckspiegelung darauf.
Auf ausdrueckliche Nachfrage darfst du das Journal selbst zeigen.

Bei ausdruecklicher Wiederaktivierung ist der Abgleich ein eigener
Pflegeanlass, auch ohne neues Planungsereignis. Lies das Journal im
bestaetigten Fallordner und gleiche den Current State mit den belegten
neueren Setzungen im Dialog und in ausdruecklich benannten Arbeitsstaenden ab.
Wende die bestehende Revisionssemantik an, einschliesslich entfallener
Entscheidungen und offener Punkte. Erhalte die vorhandene Decision History.
Trage ein Ereignis nur nach, wenn sein Inhalt belegt ist und es noch nicht
dokumentiert ist. Fuer `rationale` und `dialogue_ref` gelten dieselben
Belegregeln wie bei der laufenden Pflege. Gibt es noch kein Journal, gilt
die Anlageregel fuer den konkreten Planungsstart.
`planning_state.md` wird dabei nur nach seiner eigenen Freigaberegel geaendert.

### Sitzungsarchiv und sicheres Schreiben

Bei einem bestehenden Journal merke im laufenden Dialog pro Fall, ob nach
dem Wiedereinstieg noch eine erste Aenderung aussteht. Ein neuer Chat oder
eine Fortsetzung ohne im aktuellen Dialog belegte Journalpflege gilt als
Wiedereinstieg. Ein erneutes Lesen im selben Dialog setzt die Markierung
nicht zurueck. Es gibt keine plattformuebergreifend verlaessliche Chat-ID.
Geht der laufende Kontext verloren, kann daher ein zusaetzlicher Snapshot
entstehen. Eine Neuanlage und reine Lesezuege brauchen keinen Snapshot.

Nutze ausschließlich `python3 <Hilfsskript>` mit `scripts/write_journal.py`
aus dem Paket (Python 3.9+, lokales POSIX-Dateisystem). Für bestehende
YAML-Blöcke außerhalb der JSON-Schreibweise braucht die Prüfung Ruby mit
Psych. Ohne Voraussetzungen nur gezielt lesen und im Dialog weiterplanen.
Keine direkten Änderungen, auch bei Fehlern.

1. `read <Fallordner>` liefert SHA-256 und ab der zweiten Zeile die
   Journalbytes oder nur `missing`. Prüfe beide Bereiche beim Wiedereinstieg
   vollständig. Bei bekanntem Verlauf genügt vor weiterer Pflege
   `read <Fallordner> --summary` mit Prüfsumme, Arbeitsstand und Ereigniszahl.
   Bei unerwarteter Abweichung, fehlendem Kontext oder unklarem Bezug
   vollständig lesen und neu abgleichen.
2. Übergib per Standardeingabe ein JSON-Objekt mit genau `state` und `append`.
   `state` ersetzt alle fünf Felder aus PLAN. `commitments` und `constraints`
   sind Textlisten, die übrigen Werte Text oder `null`. `append` enthält nur
   neue Ereignisse als Liste **ohne** ID, bei reinem Abgleich `[]`.
   Das Skript vergibt fortlaufende IDs. Textfelder müssen nichtleer sein.
3. Verwende `update <Fallordner> --expected missing` zur Anlage,
   sonst `update <Fallordner> --expected <SHA-256>` mit genau einem Modus.
   `--archive` gilt bis zur ersten erfolgreichen Änderung nach Wiedereinstieg,
   `--continue` für weitere Änderungen und nach Neuanlage im selben Dialog.

Die Datei enthält unter `## Current State` und `## Decision History` je einen
YAML-Block. Für bestehende Sonderlayouts bleibt `write` mit denselben
Optionen und dem vollständigen Markdown samt IDs möglich. Es prüft alle
bisherigen Ereignisse auf unveränderte Felder, Werte und Reihenfolge.
Bei identischem Stand entfällt der Schreibauftrag.

Das Hilfsskript sichert unter Sperre die bisherigen Bytes exklusiv in
`journal_history/` als `session_001.md`, `session_002.md` usw., bevor es das
Journal atomar ersetzt. Ist der letzte Snapshot bytegleich zum Ausgangsstand,
wird er wiederverwendet. Das Archiv ist nur eine Sicherung. Es fliesst weder
automatisch in den Current State ein noch wird daraus Historie zusammengefuehrt.

Nur die erfolgreiche Aenderung schliesst die Archivierung fuer diesen
Dialog ab. Bei Fehler oder Abbruch melde keine erfolgreiche Speicherung.
Lies vor einem Wiederholungsversuch den tatsächlichen Stand vollständig.
Ist der beabsichtigte Folgestand bereits vorhanden, bestätige ihn mit
`update` auf der aktuellen Prüfsumme, identischem Arbeitsstand und leerem
`append`. Hänge Ereignisse nie erneut an. Nur in diesem bestätigten
Wiederholungsfall schließt auch `unchanged` die Archivierung ab.
Bei abweichendem Stand schreibe erst wieder auf der nachweislich aktuellen
und konsistenten Grundlage. Ohne sicheres Schreibverfahren bleibt die
Planungsentscheidung im Dialog. Benenne einen nicht behebbaren Lesefehler
oder fehlgeschlagenen Schreibzugriff einmal knapp. Archivierung und
Wiederholung brauchen keine weitere Bestaetigung durch die Lehrperson.
Bestaetige die erfolgreiche Neuanlage einmal knapp mit dem Journalpfad.
Melde spaetere Journalpflege und Archivierung nur auf ausdrueckliche
Nachfrage zu Dateiaktionen. Ein Auftrag zur Fortfuehrung allein ist keine
solche Nachfrage.
