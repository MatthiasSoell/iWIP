# CHECK – gemeinsamer FINAL-Ablauf

PLAN entscheidet über Auftrag, Gatefolge und Freigaben. Für Grundlage,
Arbeitsfassung und Pflichtdateien gilt `publikation/ablauf.md`. CHECK
bestimmt Prüfablauf, Freigabefolgen und Ausgabe, das jeweilige Template
die Artefaktform und den Verbindlichkeitsgrad der Gestaltung.
Ein Template erteilt keine Freigabe und kann keinen Prüfschritt aufheben.

## 1. Vorprüfung ohne Build und ohne Änderungen

Bestimme Ziel, Entwurf und konkrete Freigabe auch beim Neueinstieg.
Bei fehlender Voraussetzung stoppen, bei Unklarheit einmal gezielt fragen.
Ein veröffentlichtes Ziel braucht die gespiegelte Arbeitsfassung mit
Basisprüfsumme. Prüfe den tatsächlichen Entwurf mit `draft: true`.
Nutze vom Repository-Stamm aus genau die passende Zeile. Ziel und Blog
sind repo-relative Content-Pfade, der Blog-Hash stammt aus der Freigabe.

```sh
python3 scripts/check_final.py "$ziel" --preflight
python3 scripts/check_final.py "$ziel" --preflight --base-blog "$blog" "$blog_sha"
```

Halte beide ausgegebenen SHA-256-Werte für Ziel und Entwurf fest.
Vergleiche sie mit den tatsächlich fachlich geprüften Bytes.
Prüfe vollständig nach der geladenen Blog- oder Reveal-Prüfung und
dem zugehörigen Template, einschließlich aller Pflichtabschnitte,
Frontmatter-Felder, Datentypen, verbotenen Schlüssel, Pfade, Visualisierungen,
Quellenzeilen und Lizenzen. Prüfe auch inhaltliche Passung, plausible
Datumsangaben, Typografie, Umlaute, einheitliche Ansprache, Begriffe und Ton.
Keine Platzhalter, leeren Pflichtwerte oder sichtbare Planungs-, Scaffold-
oder Agentenanweisungen. Prüfe die Verständlichkeit ohne Farbe, Emojis
oder Bildwahrnehmung, Alternativtexte, Überschriften, Tabellenköpfe und
Bezeichnungen. Benenne konkrete Einschränkungen.

Prüfe semantische Emoji-Verwendung im sichtbaren Hauptkörper nach
Projektpolicy. Klar verfehlte Mindestabdeckung oder Verteilung sowie
fehlende oder deutlich abweichende Gesamtdauer beim organisatorischen
Ablaufplan sind Warnungen. Prüfe die Soft-Heuristiken des Templates auf
Orientierung, Dichte und Priorität. Sie ergeben allein nur Hinweise bei
Status OK und rechtfertigen keine automatischen Umschreibungen.

## 2. Bearbeitung nur an temporären Kopien

Erst nach bestandener Vorprüfung den geprüften Entwurf bytegleich außerhalb
der Hugo-Quellen kopieren. Beim Blog zuerst rein formal `LITERATUR GO`
ohne Recherche ausführen. Den Diff auf erlaubte Literatur- und Linkänderungen
prüfen und dieses Zwischenergebnis als eigene Datei aufbewahren. Darauf
aufbauend beim Blog, bei Reveal direkt auf der Entwurfskopie das geladene
Emoji-Verfahren anwenden. Keine Builds. Prüfe vor jeder Änderung die Grenzen,
danach den Diff einschließlich geschützter Bytes und die Wiederholbarkeit.
Keine Nummerierungs-Emojis im bearbeitbaren Inhalt oder verschachtelten
Emoji-Spans. Prüfe alle erst jetzt herzustellenden Merkmale. Ändere nur
in der Endfassung zuletzt `draft: true` zu `draft: false`. Ermittle deren
SHA-256 und ändere sie danach nicht mehr.

## 3. Technische Prüfung und Übernahme

Nur bei eindeutigem FINAL-Auftrag und ohne Blocker die passende Zeile
aus dem Repository-Stamm ausführen. Kopien mit absoluten Pfaden angeben.
Beim Blog ausschließlich bei bestätigtem zulässigem Entfall des
Literaturabschnitts zusätzlich `--no-literature` anhängen.

```sh
python3 scripts/check_final.py "$ziel" "$ende" --before-emoji "$nach_literatur" --apply "$ziel_sha" "$entwurf_sha" "$ende_sha"
python3 scripts/check_final.py "$ziel" "$ende" --base-blog "$blog" "$blog_sha" --apply "$ziel_sha" "$entwurf_sha" "$ende_sha"
```

Das Skript prüft Metadaten und Änderungsgrenzen, setzt die Endbytes in
eine temporäre Projektkopie ein und baut einmal mit `hugo --minify` in
ein leeres temporäres Ziel. Prüfumfang sind die gerenderte Zielseite,
lokale Inhaltslinks, Buttons, Material und HTML-Fragmente einschließlich
`#literatur`, bei OER der kanonische Permalink, bei Reveal Blogbezug,
Alias, PDF-Konfiguration und Downloadpfad. Reveal-Hashes wie `#/2/1`
steuert Reveal. Die Deployment-Prüfung betrifft die tatsächliche PDF-Datei,
die Repository-QA die gemeinsame Navigation. Beauftragte oder fachlich
erforderliche externe Links vorher gezielt prüfen, wenn verfügbar mit
Lychee. Ausgebliebene Prüfungen kenntlich machen. Fehlendes Lychee allein
blockiert nicht, nachgewiesene relevante Linkfehler blockieren.

Unmittelbar vor atomarem Ersatz vergleicht das Skript Ziel, Arbeitsfassung,
Basisdatei, temporäre Dateien und ggf. freigegebenen Blog erneut. Es übernimmt
nur die geprüften Bytes und entfernt erst danach unveränderte Arbeitskopien
samt Basisdatei. Kein manueller Ersatz oder zweiter Routinebuild.
Bei Fehler vor Ersatz keine Freigabe. Bei unklarer Rückmeldung zuerst
Ziel-Hash mit End- und Ausgangshash vergleichen. Bei bereits erfolgtem
Ersatz verbliebene Arbeitsdateien auf Änderungen prüfen, Konflikte melden,
keinesfalls blind erneut schreiben oder löschen. Sonst Ursache klären,
Korrekturen am zulässigen Entwurf vornehmen und ab Vorprüfung fortsetzen.
Bei geänderter Grundlage die Freigabe erneut klären.

## Bewertung und Ausgabe

- `BLOCKER` verhindert die Übernahme bei verletzter Pflicht, fehlender
  Freigabe, Integritäts-, Build- oder Linkfehler oder begründetem
  didaktischem Freigabehindernis. Nenne Befund, Auswirkung und nötige Korrektur.
- `WARNUNG` kennzeichnet relevante Einschränkungen ohne Freigabehindernis.
  Sonst `OK`. Spezifische Abstufungen gehen der allgemeinen Regel vor.
- Gib die Blöcke des jeweiligen Prüfpfads direkt und vollständig aus.
  Zeige Freigabelage, Handlungsbedarf und verbleibende Unsicherheit knapp.
  Keine Prozessberichte, grünen Einzelprüfungen, Pfade oder technischen
  Nachläufe außer bei Handlungsbedarf oder Nachfrage.
- Schließe mit **Zusammenfassung** in der Reihenfolge Stand, Ergebnis,
  Offen, Blocker, Nächster Schritt. Kein weiterer Statusblock.
