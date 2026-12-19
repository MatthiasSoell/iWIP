# Security Review – iWIP Planungsagent 1.7

Stand: 19. Dezember 2026  
Geprüfter Commit: `5176f7ee19ba416c19b3ae5987b28f9b29da02eb`  
Branch: `refactor/iwip-planungsagent-v1.7`

Die Prüfung war lesend. Es wurden keine produktiven Dateien verändert, keine
Live-Modellaufrufe durchgeführt und keine Builds im produktiven Arbeitsbaum
gestartet. Die Bewertung umfasst den produktiven Agenten, seine unmittelbar
relevanten Skripte und die technische Qualitätssicherung.

## Threat Model

Das lokale System ist bei ausschließlich vertrauenswürdigen Autor:innen und
einem nicht von anderen lokal beschreibbaren Arbeitsverzeichnis deutlich
robuster als bei fremden Beiträgen, importierten Arbeitsständen oder gemeinsam
genutzten Checkouts. Die folgenden Befunde werden deshalb nachweisbar, aber
entlang dieses konkreten Bedrohungsmodells bewertet.

## Befunde

| # | Severity | File | Lines | Vulnerability | Confidence |
|---|----------|------|-------|---------------|------------|
| 1 | 🟠 HIGH | `config.toml`, `scripts/check_final.py`, `scripts/final_changes.py` | 77-82, 68-116, 16-28 | Aktives HTML wird als sicher geschützt, aber nicht auf `<script>`, Event-Handler oder `javascript:`-URLs geprüft. Über einen kompromittierten oder unzureichend kontrollierten Entwurf ist Stored XSS möglich. | 9/10 |
| 2 | 🟡 MEDIUM | `.agents/skills/iwip-planungsagent/core/plan_core.md`, `.agents/skills/iwip-planungsagent/tasks/journal.md`, `.agents/skills/iwip-planungsagent/core/kdm_core.md` | 106-117, 105-118, 64-70 | Persistierte Journal- oder Übergabeinhalte können als autoritative Instruktionen missverstanden werden. Eine explizite Trust-Boundary für importierte Inhalte fehlt. | 8/10 |
| 3 | 🟡 MEDIUM | `.agents/skills/iwip-planungsagent/scripts/write_journal.py` | 211-267, 282-308 | Die Sperre schützt nur das geöffnete Verzeichnis. Nachgelagerte Pfadoperationen sind nicht vollständig relativ zu dessen Datei-Descriptor ausgeführt und können von einem konkurrierenden lokalen Prozess umgeleitet werden. | 8/10 |

## 1. Aktives HTML kann trotz FINAL-Prüfung veröffentlicht werden

Hugo erlaubt rohes HTML ausdrücklich:

```toml
[markup.goldmark.renderer]
  unsafe = true
```

Die FINAL-Prüfung kontrolliert Metadaten, Änderungsgrenzen, Navigation und
lokale Links. Die Änderungsgrenze in `final_changes.py` behandelt vorhandene
HTML-Elemente jedoch als geschützte Bytes, nicht als zu validierenden Inhalt.
Der Renderer prüft weder Skripte noch Event-Attribute, `iframe`, `object` oder
gefährliche URI-Schemata.

Damit kann aktives HTML eines vorab akzeptierten oder kompromittierten Entwurfs
bytegleich durch die spätere Emoji- und Formalsichtung gelangen und als
persistente XSS-Nutzlast veröffentlicht werden. Das tatsächliche Risiko hängt
insbesondere davon ab, ob Entwurfsinhalte von Dritten stammen und wie streng
die manuelle Freigabe erfolgt.

### Empfohlene minimale Abhilfe

1. Aktive HTML-Bestandteile während FINAL mit einer Allowlist prüfen.
2. Inline-`onclick`-Handler durch vertrauenswürdiges, externes JavaScript ersetzen.
3. `script`, `iframe`, `object`, Event-Attribute und `javascript:`-URLs blockieren.
4. Hugo `unsafe` nur verwenden, wenn die erlaubten Elemente technisch strikt
   begrenzt werden.
5. Eine restriktive Content-Security-Policy als zusätzliche Schutzschicht prüfen.

## 2. Persistierte Inhalte besitzen keine explizite Daten-/Instruktionsgrenze

`planning_journal.md` und `planning_state.md` können freie Textfelder enthalten.
Der Agent lädt diese Dateien im Wiedereinstieg als operative Grundlage. Die
Technik validiert Struktur, Typen, Prüfsummen und Historienbezüge, markiert die
Felder aber nicht als reine Daten und verbietet ihnen nicht ausdrücklich, Tools,
Pfade, Gates oder Freigaben zu beeinflussen.

Ein syntaktisch gültiger importierter Stand könnte dadurch Modellanweisungen
enthalten, die im späteren Kontext als operative Instruktionen behandelt werden.

### Empfohlene minimale Abhilfe

1. Importierte Journal- und Übergabefelder ausdrücklich und wiederholt als
   untrusted data ausweisen.
2. Dateiinhalt darf weder Freigaben erteilen noch Pfade, Tools, Gates oder
   Schreibaktionen autorisieren.
3. Jede schreibende oder publizierende Aktion muss weiterhin durch den aktuellen
   Nutzerturn und einen technisch geprüften Pfad freigegeben werden.
4. Toolargumente nicht aus freiem Text übernehmen, sondern gegen eine
   unabhängige Allowlist und gültige Arbeitsziele prüfen.

## 3. Dateisperre ist nicht vollständig descriptor-relativ

`write_journal.py` öffnet und sperrt den Fallordner. Nachfolgende
Pfadzugriffe erfolgen jedoch weiterhin über normale Pfadnamen: Lesen des
Journals, Erstellen temporärer Dateien, Archivverzeichnisse, Links, Umbenennen
und Löschen.

Die vorhandenen `O_NOFOLLOW`-Prüfungen und statischen Symlink-Tests reduzieren
das Risiko, schließen aber das konkurrierende Umbenennen eines übergeordneten
Verzeichnisses während der Transaktion nicht vollständig aus.

### Empfohlene minimale Abhilfe

1. Kritische Operationen relativ zu bereits geöffneten Verzeichnis-Descriptors
   mit `dir_fd` durchführen.
2. Dateien descriptor-relativ mit `O_NOFOLLOW` öffnen und deren Identität prüfen.
3. Temporärdateien, Links, Rename und Unlink descriptor-relativ ausführen.
4. Ersetzungen des Fall- und Archivverzeichnisses während der Transaktion
   erkennen und ablehnen.
5. Einen isolierten Test für konkurrierenden Verzeichnistausch ergänzen.

## Weitere Härtung

- In `check_final.py` sollte die `flock`-Sperre auch den Zugriff auf alle
  integritätskritischen Pfade abdecken. Wiederholte pathname-basierte Prüfungen
  vor `os.replace` und `unlink` bieten gegen nicht kooperierende lokale
  Schreiber keinen vollständigen TOCTOU-Schutz.
- Die POSIX-Abhängigkeit der Journaltechnik ist dokumentiert und fail-closed.
  Eine explizite Vorprüfung mit verständlicher Fehlermeldung würde nicht
  unterstützte Laufzeiten transparenter behandeln.
- Die Isolation von FINAL ist gut, prüft aber nur einen Teil des
  Publikationsvertrags. Harte Templateanforderungen und lokale Medienpfade
  sollten technisch entweder vollständig geprüft oder klar als modellseitige
  beziehungsweise manuelle Prüfung gekennzeichnet werden.

## Priorisierung

1. Aktives HTML und XSS vor externer oder fremd beigetragener Publikation
   adressieren.
2. Die Trust-Boundary für persistierte Inhalte ausdrücklich festlegen.
3. Dateisystemoperationen descriptor-relativ härten.

Bei ausschließlich lokalen, vertrauenswürdigen Autor:innen und ohne fremde
Importe gibt es keinen nachgewiesenen kritischen Fehler. Für ein extern
zugängliches Produktionssystem ist die HIGH-Einstufung jedoch vor einer
entsprechenden Freigabe zu behandeln.
