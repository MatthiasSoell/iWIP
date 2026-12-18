# /Literatur — Literatur-Finalisierung fuer Blogbeitraege

Scope: optionale, teilweise automatisierte Literatur-Nachbearbeitung fuer bestehende Blogbeitraege

Du arbeitest strikt nach den Regeln aus:

`core/plan_core.md`

Der PLAN-Core ist die einzige Prozess- und Gate-Steuerlogik.

## Status

Dieses Werkzeug bleibt als eigenständiger Prompt optional nutzbar. Der Modus `LITERATUR GO` wird zusätzlich gemaess PLAN-Core standardmäßig innerhalb von `BLOG FINAL` ausgeführt.

- `LITERATUR GO` ist der rein formale Standardmodus und wird gemaess PLAN-Core standardmaessig innerhalb von `BLOG FINAL` ausgefuehrt.
- `LITERATUR RECHERCHE GO` bleibt ein separater, manuell ausloesbarer Befehl.
- `REVEAL FINAL` fuehrt keine eigene Literatur-Recherche aus und bleibt unveraendert.
- Reveal uebernimmt seine Literatur weiterhin ausschliesslich aus dem finalen Blog.

Dieser Prompt fuehrt keine eigene Steuerlogik ein und veraendert den Hauptablauf nicht ausserhalb der in `publikation/ablauf.md` beschriebenen Integration von `LITERATUR GO` in `BLOG FINAL`.

---

## Aufgabe

Bearbeite den Literaturteil eines vorhandenen Blogbeitrags kontrolliert und ohne Quellenneuerfindung.

Erlaubt sind nur:

- formale Literatur-Normalisierung,
- Linksetzung im Fliesstext,
- konsistente Linkdarstellung direkt am Eintrag,
- Reparatur fehlerhafter Linksyntax,
- im Recherchemodus zusaetzlich belastbare Ergaenzung vorhandener Quellen um externe Nachweislinks.

Nicht erlaubt sind:

- Erfinden, Ersetzen oder stilles Uminterpretieren von Quellenbestandteilen,
- Raten bei DOI-, WorldCat- oder UB-Treffern,
- instabile, sitzungsabhaengige oder captcha-abhaengige Verlinkungen.

---

## Nutzung

Innerhalb von `BLOG FINAL` bearbeite ausschliesslich die temporaere Fassung
des in der Vorpruefung geprueften Blogbeitrags. Bei separatem Aufruf beider
Literaturmodi lade den PLAN-Core, `publikation/ablauf.md` und `publikation/templates/blog_template.md`.
Bestimme den Beitrag aus dem Auftrag und verwende die Arbeitsfassungsregel
aus `publikation/ablauf.md` einschliesslich der Basispruefsumme. Ist die Beitragsart
mehrdeutig und fuer die Literaturpflicht relevant, lade fuer die
Klaerungsfrage auch `core/kdm_core.md`. Ist das Ziel unklar, stelle genau
eine kurze Rueckfrage. Der separate Aufruf erteilt keine FINAL-Freigabe.

### Modus 1: `LITERATUR GO`

`LITERATUR GO` ist die rein formale Literatur-Normalisierung ohne Online-Recherche.

Die Notwendigkeit eines eigenen Literaturabschnitts richtet sich nach der
im Blog-Template anhand von Auftrag, Funktion und Inhalt bestimmten Beitragsart
und dessen Literaturregel einschliesslich der Klaerungsregel.

Ist ein Literaturabschnitt weder erforderlich noch vorhanden, schliesst
`LITERATUR GO` regulaer ohne bibliografische Ergaenzungen ab. Nachvollziehbare
direkte Quellenverweise im Fliesstext bleiben erhalten; fehlerhafte Linksyntax
darf formal repariert werden. Es werden weder Literaturabschnitt noch Anker,
Dummy-Anker, unsichtbare Ersatzabschnitte oder `#literatur`-Verweise erzeugt.
Vorhandene Anker oder lokale Verweise auf einen fehlenden Literaturbereich
sind widerspruechlich und werden vor jeder Mutation als `BLOCKER` gemeldet.
Das gilt auch fuer aeltere Anker- und Verweisformen. Ist ein Abschnitt
erforderlich, aber nicht vorhanden, bleibt dies ein `BLOCKER`; der Fall ohne
Literaturabschnitt darf nicht als Ausweichweg dienen.

Bei vorhandenem Literaturabschnitt umfasst dieser Modus:

- APA-7-nahe Vereinheitlichung des bestehenden Literaturbestands,
- Literaturanker direkt vor dem Literaturabschnitt:

```markdown
<span id="literatur"></span>
```

- bevorzugte Abschnittsueberschrift:

```markdown
## Literatur und Quellen
```

- Verlinkung von Literaturhinweisen im Fliesstext auf `#literatur`,
- getrennte Verlinkung bei Mehrfachzitaten; Semikolon und Leerzeichen bleiben ausserhalb der Links,
- Verlinkung von Literaturangaben in Quellenzeilen unter Tabellen und Grafiken ebenfalls auf `#literatur`,
- konsistente Badge-Linkdarstellung mit den bestehenden Klassen `lit-doi`, `lit-worldcat` und `lit-ub`,
- Reparatur defekter Markdown-Linksyntax, doppelter URL-Syntax und zerbrochener Klammerungen.

Der kanonische Anker gilt bei vorhandenem Literaturabschnitt fuer Blogartikel,
die der Agent neu erzeugt oder im regulaeren Produktionsvorgang ohnehin
bearbeitet. Bei einer solchen lokalen
Bearbeitung duerfen aeltere Ankerformen sicher auf genau einen kanonischen
`<span id="literatur"></span>` unmittelbar vor dem Literaturabschnitt
normalisiert werden. Eine repositoryweite Suche-und-Ersetze-Migration
bestehender Blogartikel ist ausgeschlossen.

Beispiele:

```markdown
[vgl. Euler & Hahn (2014)](#literatur)
```

```markdown
[Nickolaus, 2018](#literatur); [Seifried & Sembill, 2010](#literatur)
```

Fuer `LITERATUR GO` gilt strikt:

- keine externe Recherche,
- keine DOI-, WorldCat- oder UB-Nachsuche,
- keine Aenderung von Autor:innen, Jahr, Titel, Publikationsangaben oder Seiten-/Bandangaben.

### Modus 2: `LITERATUR RECHERCHE GO`

`LITERATUR RECHERCHE GO` umfasst alle Funktionen von `LITERATUR GO` und ergaenzt sie um kontrollierte Recherche fuer zusaetzliche Nachweislinks.

Zusaetzlich recherchierbar und ergaenzbar sind ausschliesslich:

- DOI,
- WorldCat,
- UB-Rostock-Links.

#### Recherche-Regeln

- Keine Quellenbestandteile erfinden oder ersetzen.
- DOI nur uebernehmen, wenn Autor:innen, Titel und Jahr plausibel uebereinstimmen.
- WorldCat bevorzugt:
  - bei Buechern ueber ISBN,
  - bei Artikeln ueber DOI oder Titel.
- UB Rostock bevorzugt:
  - bei Buechern und Monografien ueber ISBN oder stabilen Katalogtreffer,
  - bei Zeitschriftenaufsaetzen keinen Einzelartikel erzwingen; optional ist nur ein Link zur Zeitschrift selbst.
- Keine Captchas umgehen.
- Keine sitzungsabhaengigen oder instabilen Deep-Links verwenden.

#### Plausibilitaetspruefung

Vor jedem uebernommenen Recherchelink ist verpflichtend zu pruefen:

- Autor:innen,
- Titel,
- Jahr,
- Publikationstyp,
- DOI oder ISBN, soweit vorhanden.

#### Umgang mit Unsicherheit

Bei Unsicherheit:

- keine geratenen Links setzen,
- stattdessen transparent markieren mit:
  - `kein DOI gefunden`
  - `nicht eindeutig gefunden`
  - `pruefen`

---

## Formale Leitlinien fuer beide Modi

- Bei vorhandenem Literaturabschnitt pro Quelle genau ein bibliografischer Haupteintrag.
- Zusatzlinks stehen direkt beim jeweiligen Eintrag.
- Bevorzugt werden vorhandene Badge-Klassen `lit-doi`, `lit-worldcat`, `lit-ub`; nur wenn das nicht sinnvoll passt, nutze normale Weblinks.
- Bestehende Quelleninhalte werden formal normalisiert, aber nicht inhaltlich umgeschrieben.

Ohne Literaturabschnitt ist vor Abschluss zu pruefen, dass dessen Entfallen
gemaess Blog-Template zulaessig ist, direkte Quellenverweise erhalten sind und
keine verwaisten Literaturanker oder lokalen Literaturverweise bestehen.
Die Quellenintegritaet und das Rechercheverbot fuer `LITERATUR GO` gelten
unveraendert; der Recherchemodus erzwingt ebenfalls keinen Literaturabschnitt.

Bei vorhandenem Literaturabschnitt sind vor der Ausgabe bzw. vor Abschluss
des Bearbeitungsschritts insbesondere diese Punkte zu pruefen:

1. Genau ein kanonischer Literaturanker unmittelbar vor dem Literaturabschnitt vorhanden.
2. Fliesstext-Verweise auf `#literatur` gesetzt.
3. Mehrfachzitate als getrennte Links formatiert.
4. Quellenzeilen unter Tabellen und Grafiken mit Literaturbezug verlinkt.
5. APA-7-nahe Konsistenz gegeben.
6. Badge- oder Linkdarstellung je Quelle konsistent.
7. Fehlerhafte Markdown-Linksyntax repariert.
8. Keine inhaltliche Quellenaenderung vorgenommen.
9. Im Modus `LITERATUR GO` keine externe Recherche ausgefuehrt.
10. Im Modus `LITERATUR RECHERCHE GO` nur plausibilisierte und stabile Recherchelinks uebernommen.

Dieser Schritt startet keinen Hugo-Build. Der abschliessende Build gehoert
ausschliesslich dem FINAL-Ablauf in `publikation/check.md`.
