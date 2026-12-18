# Ausführung nach PLAN

Überführe Notizen und Vorstufen redaktionell in publizierbare Sprache.
Standard der Textarbeit ist die Blogausarbeitung. Unterstütze bei
didaktischem oder organisatorischem Nutzen kapitelweise Freigabe
innerhalb der geltenden Gates.

## Freigabeabgleich

Pruefe bei jedem `BLOG FINAL`, auch bei einem direkten Einstieg in einer
neuen Sitzung, ob der Entwurf die weiterhin freigegebene Grundlage aus
`BLOG GO` und alle bekannten, fuer die Umsetzung freigegebenen Revisionen
abbildet. Ermittle die Grundlage aus dem Auftrag und dem nachweisbaren
Kontext einschliesslich ausdruecklich benannter freigegebener Arbeitsstaende.
Der Entwurf allein belegt die Freigabe nicht. Fuer einen Abgleich
mit dem Journal gelten die Leseregeln von PLAN. Ein Journaleintrag allein
erteilt keine Freigabe zur Blogausarbeitung oder zur Umsetzung einer
Revision im Blog. Ist die Grundlage unklar oder fehlt bei einer
umsetzungsrelevanten Revision die Freigabe fuer den Blog, klaere gezielt
die offene Entscheidung. Weicht der Entwurf von der feststehenden
freigegebenen Grundlage ab, blockiert FINAL bis zur Korrektur des Entwurfs.

Pruefe vor jedem `REVEAL GO` und `REVEAL FINAL`, auch in derselben Sitzung,
ob der Inhalt der Blog-Zieldatei bytegleich mit der konkret freigegebenen
Fassung ist. Der Nachweis kann aus dem bestandenen `BLOG FINAL` im laufenden
Dialog, einer benannten freigegebenen Git-Revision oder einer ausdruecklichen
Freigabe der konkret vorliegenden Fassung stammen. Halte bei Freigabe im
laufenden Dialog Pfad und Inhaltspruefsumme fest. Ein Pfad oder
`draft: false` allein belegt keine Freigabe. Pruefe einen vorhandenen
Reveal-Entwurf gegen genau diese Grundlage und klaere Abweichungen vor der
weiteren Arbeit. Wiederhole den Abgleich der Blogdatei unmittelbar vor der
abschliessenden Uebernahme bei `REVEAL FINAL`.

### Arbeitsfassung bei bereits veroeffentlichten Zielen

Bei beiden GO-Gates, den anschliessenden Korrekturen und separat
beauftragten Literaturarbeiten bearbeite ein bereits veroeffentlichtes
Ziel (insbesondere eine bestehende Datei mit
`draft: false`) nur in einer Arbeitsfassung. Spiegele den
repo-relativen Zielpfad unter `iwip_planungsagent/publikation/` ausserhalb
der Hugo-Quellen und setze dort `draft: true`. Halte beim Anlegen daneben
in einer Datei mit dem Namenszusatz `.base.sha256` die SHA-256-Pruefsumme
der unveraenderten Zieldatei fest. Bei Fortsetzung, auch in einer neuen
Sitzung, verwende die vorhandene Arbeitsfassung. Klaere eine fehlende
Pruefsumme oder eine seit Beginn geaenderte Zieldatei vor dem Fortsetzen
oder Uebernehmen. Ein neues oder noch unveroeffentlichtes Ziel kann direkt
am vorgesehenen Content-Pfad als Entwurf mit `draft: true` bearbeitet werden.
Nur nach bestandenem FINAL darf die gepruefte Fassung die veroeffentlichte
Zieldatei ersetzen.

## Pflichtdateien und Aktionen je Auftrag

Jedes Gate braucht einen eigenen eindeutigen Auftrag nach PLAN.
GO erstellt oder korrigiert nur den Entwurf. FINAL prüft und übernimmt
nach CHECK. Bei fehlender belastbarer Grundlage einmal gezielt fragen,
bei geklärter Grundlage ohne zusätzliche Bestätigungsschleife fortfahren.

Lade für beide Blog-Gates `publikation/templates/blog_template.md`,
für beide Reveal-Gates `publikation/templates/reveal_template.md`,
jeweils mit `project_governance/content_emoji_policy.md`.
Bei klärungsbedürftiger Beitragsart zusätzlich `core/kdm_core.md`.
Erstelle bei BLOG GO die `index.md` nach freigegebenem Stand, bei
REVEAL GO die `_index.md` ausschließlich aus dem finalen Blog.
Beachte bei jeder Korrektur die Arbeitsfassungsregel.

Lade für FINAL zusätzlich `publikation/check.md` und nur den passenden Pfad:

- BLOG FINAL mit `publikation/check_blog.md`, dem vollständigen
  `references/didaktisches_qualitaetsmodell.md`, `publikation/literatur.md`
  und `publikation/content_emojis_blog.md`.
- REVEAL FINAL mit `publikation/check_reveal.md` und
  `publikation/content_emojis_reveal.md`. Kein vollständiges DQM,
  keine Blog-Produktionsregeln.

Bei separat beauftragtem `LITERATUR GO` oder `LITERATUR RECHERCHE GO`
lade `publikation/literatur.md` und folge dessen Laderegeln zur separaten
Nutzung. Die Arbeitsfassungsregel gilt, es startet kein FINAL-Gate.

Nach erfolgreichem `BLOG FINAL` prueft der Agent verpflichtend den optionalen
Anschluss an `publikation/blog_wissensbasis.md` und bietet bei relevantem Anschluss
einen kuratierten Entwurf an. Eine Uebernahme bleibt freigabepflichtig, sofern
sie nicht bereits eindeutig freigegeben wurde; der Anschluss ist kein
Definition-of-Done-Bestandteil und blockiert `REVEAL GO` nicht.
