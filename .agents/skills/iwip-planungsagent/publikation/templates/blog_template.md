# Blog Template — SciBlog iWIP

Kontext: Frontmatter, Einstiegsblock und Zielstruktur für Blogartefakte

Dieses Template definiert die Standardstruktur für Blogartikel im SciBlog iWIP.

Der Blogartikel ist das **vollstaendige Primärartefakt** und darf ohne
Reveal-Praesentation finalisiert und veroeffentlicht werden. Eine optionale
Reveal-Praesentation wird anschließend daraus abgeleitet.

Emojis werden gemäß **content_emoji_policy.md** verwendet.
Prozess, Gates und Finalisierung folgen `core/plan_core.md`.

Nur die ausdrücklich als Soft-Heuristiken bezeichneten Empfehlungen
geben unverbindliche Orientierung. Wesentliche Informationen müssen auch
ohne Farbe, Emojis oder Bildwahrnehmung verständlich bleiben. Gib
aussagekräftige Alternativtexte an, bei rein dekorativen Bildern `alt=""`.
Erkläre komplexe Grafiken im Text. Nutze nachvollziehbare Überschriften,
zugeordnete Tabellenköpfe und verständliche Link- und Schaltflächennamen.

---

## Frontmatter (Pflichtstruktur)

```yaml
title: ""
# optional: nur setzen, wenn eine feste URL gewuenscht ist
# Format wenn gesetzt: nur lowercase + unterstriche (z. B. did_allg_fach)
# slug: "beispiel_slug"
author: ""
# mehrere Autor:innen als String mit Semikolon, z. B. "Matthias Söll; Max Mustermann"
date: YYYY-MM-DD
lastmod: YYYY-MM-DD
draft: true
# Pflicht fuer OER: kanonische Hugo-Route ohne Site-Basis
permalink: ""

description: ""
summary: ""

tags: []
categories: []

oer:
  is_oer: true
  kind: "lesson"

  # TULLU-Pflichtdaten (Frontend) + Basis für JSON-LD
  creators:
    - type: "Person"
      name: "Prof. Dr. Matthias Söll"
      given_name: "Matthias"
      family_name: "Söll"
      affiliation:
        name: "Universität Rostock"
        id: "https://ror.org/03zdwsf69"
        url: "https://www.uni-rostock.de/"
        type: "Organization"
      url: "https://www.iwip.uni-rostock.de/institut/iwip/team/prof-dr-matthias-soell/"
      orcid: "https://orcid.org/0000-0002-9717-3017"

  publisher:
    name: "SciBlog iWIP"
    url: "https://matthiassoell.github.io/iWIP/"

  license:
    label: "CC BY-SA 4.0"
    url: "https://creativecommons.org/licenses/by-sa/4.0/"

  image: "https://matthiassoell.github.io/iWIP/images/og/og_sciblog_default.jpg"

  version: "1.0"
  status: "pilot"

  # OERSI / schema.org-nahe Felder
  in_language:
    - "de"
  learning_resource_type:
    - id: "https://w3id.org/kim/hcrt/text"
      name: "Text"
  educational_level:
    - id: "https://w3id.org/kim/educationalLevel/level_6"
      name: "Bachelor oder aequivalent"
  audience:
    - "Studierende der Wirtschaftspaedagogik"
  keywords:
    - "<inhaltliches Schlagwort 1>"
    - "<inhaltliches Schlagwort 2>"
    - "<inhaltliches Schlagwort 3>"
    - "<didaktisches Schlagwort 4>"
    - "<didaktisches Schlagwort 5>"
  time_required: "PT90M"

  about:
    - id: "https://w3id.org/kim/hochschulfaechersystematik/n270"
      name: "Berufs- und Wirtschaftspaedagogik"
    - id: "https://w3id.org/kim/hochschulfaechersystematik/n181"
      name: "Wirtschaftspaedagogik"
    - id: "https://w3id.org/kim/hochschulfaechersystematik/n33"
      name: "Erziehungswissenschaften"

  # Optional
  todos: []
```

Alle gezeigten Felder einschließlich der verschachtelten Angaben sind
auch bei Nicht-OER Pflicht, außer `slug`, `oer.todos` und dem nur für
`oer.is_oer: true` verpflichtenden `permalink`. Bei Nicht-OER den tatsächlichen
Rechtestatus abbilden. Für den OER-Permalink gilt die folgende Regel. Der Wert ist der kanonische Pfad mit
fuehrendem und abschliessendem Schraegstrich, ohne Host, Site-Basis, Query oder
Fragment, etwa `/blog/oer/blog_agent/` fuer die gebaute URL unter `/iWIP/`.
Leite den Wert aus der tatsaechlichen Hugo-Route ab und pruefe ihn bei FINAL
gegen den gebauten Stand. Fuer neue GO-Entwuerfe gilt `draft: true`.
Der Wechsel zu `draft: false` folgt dem Ablauf in `publikation/check.md`.
Wenn `slug` gesetzt wird, muss er `snake_case` mit Unterstrichen nutzen.
Fuer Autor:innen ist ausschliesslich `author` zulaessig; `authors` ist nicht erlaubt.

Fuer Blogbeitraege mit `draft: false` und `oer.is_oer: true` ist der `oer`-Block
immer vollstaendig und explizit auszufuellen; der Workflow ergaenzt oder errät
keine Fach- oder OERSI-Metadaten mehr.

Dabei gilt verbindlich:

- `oer.about` enthaelt immer exakt die drei Standard-Fachgebiete aus diesem Template; keine Ableitung aus Tags und keine zusaetzlichen Fachgebiete zulässig.
- `description` umfasst 2 bis 3 Saetze, beginnt nicht mit `Dieses Material`, benennt Zielgruppe, Thema und Nutzen bzw. Transfer, vermeidet Methodenaufzaehlungen wie `Input, Diskussion ...` und bleibt fachlich praezise, aber gut lesbar.
- `summary` ist genau 1 Satz lang, beschreibt den Inhalt praegnant, wiederholt die `description` nicht und bleibt im Zielkorridor von 140 bis 160 Zeichen, spaetestens jedoch 160 Zeichen.
- `oer.keywords` wird beitragsspezifisch aus dem Inhalt abgeleitet, umfasst 5 bis 8 praezise Schlagwoerter, mischt Themenbegriffe und didaktische Begriffe und vermeidet Fuellwoerter, blinde Duplikate sowie generische Begriffe wie `Unterricht` oder `Lernen` ohne Kontext; `tags` koennen Ausgangspunkt sein, ersetzen die Keywords aber nicht.
- `oer.learning_resource_type` und `oer.educational_level` sind Arrays aus Objekten mit `id` und `name`; freie String-Werte sind unzulaessig.
- `oer.publisher.name` lautet immer `SciBlog iWIP`.
- `oer.image` ist immer absolut auf das Standard-OG-Bild gesetzt.
- `oer.creators[].affiliation.name` lautet immer `Universität Rostock`; Institutszusaetze sind dort unzulaessig.
- `description` formuliert den Gegenstand adressatenorientiert und konkret; typische Einstiege sind z. B. "In dieser Veranstaltung...", "Der Beitrag zeigt...", "Lehrkräfte arbeiten hier an..."

## Praktische Nachnutzbarkeit bei OER

Ein OER-Blog macht Zweck beziehungsweise Einsatzkontext und relevante
Nutzungsvoraussetzungen im Artefakt hinreichend verstaendlich. Wesentliche
Materialien, Quellen und Bestandteile werden zugaenglich oder nachvollziehbar
referenziert; eine im Projekt vorhandene bearbeitbare Quelle wird nur dann
erkennbar gemacht, wenn sie fuer die Nachnutzung wesentlich ist. Nicht
existierende Ausgangsdateien werden nicht verlangt, und Bestandteile ausserhalb
der allgemeinen OER-Lizenz werden als Rechteausnahme sichtbar gekennzeichnet.
Zusaetzliche Erlaeuterungen, Dateien oder Downloadpakete sind nur erforderlich,
wenn ihr Fehlen die praktische Nachnutzung relevant erschwert.

## Verbindlicher Einstiegsblock im Blog-Body (Pflicht)

Direkt nach dem Frontmatter muss immer folgender Block stehen:

```html
<div class="top-toggle">
  <button id="md-copy-btn" aria-label="Markdown kopieren (ohne Bilder)" title="Markdown kopieren (ohne Bilder)">📑</button>
  <button onclick="triggerPrint()" aria-label="Blog speichern" title="Blog speichern">📥</button>
  <button class="iwip_help_btn"
        type="button"
        aria-haspopup="dialog"
        aria-controls="iwip_help_overlay"
        aria-expanded="false"
        aria-label="Hinweise zur Nutzung" title="Hinweise zur Nutzung">
  ⓘ
  </button>
</div>

{{< oer-meta >}}
```

Der Praesentationsbutton ist optional. Er darf nur in einen neu erzeugten oder
regulaer bearbeiteten Blog aufgenommen werden, wenn das konkrete Reveal-Ziel
tatsaechlich vorhanden und veroeffentlicht ist:

```html
<button onclick="location.href='<veroeffentlichter-praesentationspfad>'" aria-label="Zur Präsentationsansicht" title="Zur Präsentationsansicht">🖥️</button>
```

Pfadregel für einen vorhandenen Präsentationsbutton (verbindlich):

- Im Button steht immer der veroeffentlichte Praesentationspfad; Platzhalter,
  Dummy-Ziele und Links auf nicht existente Praesentationen sind unzulaessig.
- Die Site-Basis wird aus der aktuellen Hugo-Projektkonfiguration abgeleitet;
  im iWIP-Referenzprojekt ist sie `/iWIP/`.
- Standard: `content/blog/<bereich>/<ordner>/index.md` -> Site-Basis plus
  `praesentation/<bereich>/<ordner>/` (aktuell also
  `/iWIP/praesentation/<bereich>/<ordner>/`).
- Sonderfall `content/blog/lehre/widi/<ordner>/index.md`: Ziel ist Site-Basis
  plus `praesentation/widi/<ordner>/` (aktuell also
  `/iWIP/praesentation/widi/<ordner>/`).
- Technische Bundle-Orte gehoeren weder in den Button noch in sichtbare Hinweise oder Links.
- `<ordner>` ist immer genau der Ordnername des Blogbeitrags.
- Fehlt ein reales Reveal-Ziel, entfaellt der Button ersatzlos; der Blog ist
  dennoch vollstaendig und finalisierbar.
- Entsteht Reveal erst spaeter, bleibt der bereits finale Blog unveraendert.
  `REVEAL FINAL` schreibt ihn nicht automatisch um; eine spaetere Ergaenzung
  ist nur im Rahmen einer regulaeren, freigegebenen Blogbearbeitung zulaessig.

---

## Standardstruktur des Artikels

Dieses Template definiert nur Frontmatter, Einstiegsblock und Zielstruktur des Blogartefakts.

### Beitragsart und Klaerung

Die Beitragsart wird anhand von Auftrag, Funktion und Inhalt bestimmt, nicht
allein anhand von Ueberschriften, Ablageort oder Metadaten wie `oer.kind` und
`oer.is_oer`. OER-Kennzeichnung und Textsorte sind unabhaengig voneinander.
Ist die Zuordnung eindeutig, erfolgt sie ohne Rueckfrage. Ist sie mehrdeutig
und beeinflusst sie Gliederung oder Qualitaetspruefung, stellt der Agent genau
eine gezielte Rueckfrage und ueberlaesst der Lehrperson die Entscheidung;
die Frageoekonomie des KDM-Core bleibt verbindlich.

- **Lehr-Lern-Materialien** gestalten einen konkreten Lernprozess. Fuer sie
  bleiben die nachfolgenden Pflichtbestandteile der Zielgliederung erhalten.
- **Persoenliche Reflexions-, Praxis- und Erfahrungsberichte** werden nach
  Textsorte, Zielgruppe und Gegenstand gegliedert. Separate Abschnitte fuer
  Hintergrund, Ausgangsfrage, Lernziele und Ablauf sind nicht verpflichtend.
  Die nachfolgenden Abschnittsmuster sind fuer diese Berichte nur Orientierung.
  Eingebettete Lehr-Lern-Materialien behalten ihre entsprechenden Anforderungen;
  eine persoenliche Rahmung hebt diese nicht auf.

Ein eigener Literaturabschnitt bleibt fuer Lehr-Lern-Materialien Pflicht.
Bei Reflexions-, Praxis- und Erfahrungsberichten ist er nur erforderlich,
wenn Quellenumfang, wissenschaftlicher Anspruch oder ausdrueckliche formale
Vorgaben dies verlangen. Bei kurzen Erfahrungsberichten koennen nachvollziehbare
Quellenverweise im Fliesstext genuegen. Belegpflicht fuer fachliche Aussagen
und Quellenintegritaet bleiben bestehen. Vorhandene Literaturabschnitte werden
nicht allein wegen der Beitragsart entfernt. Frontmatter, Einstiegsblock,
Visualisierungsregeln und praktische OER-Nachnutzbarkeit gelten weiterhin.

## Mediendidaktische Soft-Heuristiken fuer Blogabschnitte

- Laengere Textpassagen werden nach Moeglichkeit sichtbar segmentiert, z. B. durch Zwischenueberschriften, Bilder, Tabellen, Callouts oder andere klare Strukturmarker.
- Visuelle oder strukturelle Marker werden funktional eingesetzt; sie dienen der Darstellung, nicht als zusaetzliche Inhaltsebene.
- Direkte Anrede im Artikelkoerper steht standardmaessig in der Sie-Form; neutrale wissenschaftliche Formulierungen ohne direkte Anrede bleiben zulaessig.
- Emojis werden konsistent als Funktionsmarker genutzt, z. B. fuer Struktur, Frage, Ziel oder Reflexion, ohne Haeufung ohne erkennbaren Zweck.

### Zielgliederung fuer Lehr-Lern-Materialien (Pflichtbestandteile)

1. `## 🧭 Hintergrund`
2. `## 💭 Ausgangsfrage`
3. `## 🎯 Lernziele`
4. `## Ablauf`
5. ein oder mehrere fachliche H2/H3-Hauptkapitel
6. optionale Ergänzungsabschnitte bei Bedarf
7. `## Literatur und Quellen`

Sammelüberschriften wie `Kernpunkte`, `Kernpunkte mit Evidenz` oder `Kernthemen`
werden im Artikelkörper nicht verwendet.

## 🧭 Hintergrund

- kurzer Lead-Absatz (2-4 Sätze)
- Thema, Kontext und Relevanz knapp einführen
- bei Bedarf eine kurze Einordnung zu Methoden oder Medien integrieren

---

## 💭 Ausgangsfrage

- zentrale Leitfrage oder Problemstellung knapp formulieren
- Übergang zu den Lernzielen vorbereiten

---

## 🎯 Lernziele

- Lernziele klar und knapp aufführen
- Formulierungen möglichst handlungs- oder verständnisorientiert halten

---

## Einordnung (optional)

- nur ergänzen, wenn eine eigene Einordnungssektion für Theorie-, Forschungs-
  oder Praxisbezug wirklich zusätzlichen Mehrwert bringt

---

## Ablauf

Für sitzungs- oder fortbildungsbezogene Beiträge den Ablauf als kompakte
Agenda-Tabelle anlegen.

```markdown
**Gesamtdauer:** ca. XX Minuten ⏱️

<div class="agenda">

| Phase | Inhalt | Ziel | Zeit |
|:------|:--------|:------|:------:|
| **1. ...** | ... | ... | ⏱️ ...<br>Min |
| **2. ...** | ... | ... | ⏱️ ...<br>Min |
| **3. ...** | ... | ... | ⏱️ ...<br>Min |
| **4. ...** | ... | ... | ⏱️ ...<br>Min |
| **5. ...** | ... | ... | ⏱️ ...<br>Min |

</div>
```

---

## 🧠 Fachliche Hauptkapitel

- bei Lehr-Lern-Materialien nach dem Ablauf verpflichtend ein oder mehrere fachlich benannte H2/H3-Hauptkapitel anlegen; Berichte nach ihrer Textsorte strukturieren
- keine Sammelüberschrift fuer alle Kernpunkte verwenden
- zentrale Aussagen im Fließtext ausführen und Quellen im Text sichtbar integrieren

Strukturmuster fuer Visualisierungen:

```html
<p>Einleitender Satz (optional)</p>
<p class="grafic-title">Kurztitel der Grafik</p>
<figure class="figure-frame">
  <img src="..." alt="...">
</figure>
<p class="bildquelle">Bildquelle: ... · Lizenz: <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener noreferrer">CC BY-SA 4.0</a></p>
```

- Jede visuelle Darstellung erhaelt direkt darueber genau einen kurzen Titel als `p class="grafic-title"`.
- Ein kurzer einleitender Kontextsatz vor Titel und Visualisierung ist optional und wird nur verwendet, wenn die Darstellung erklaerungsbeduerftig ist, z. B. bei komplexen Tabellen, Modellen, Matrizen oder Schaubildern.
- Nach jedem Bild, jeder Grafik, jedem Diagramm, jeder Tabelle, jedem Screenshot und jedem Foto steht direkt darunter genau eine Quellenzeile als `p class="bildquelle"`.
- Einzige Ausnahme: eindeutig als Ablaufplan erkennbare Tabellen innerhalb eines Abschnitts, also direkt unter einer Abschnittsueberschrift eingebettete Tabellen zur zeitlichen oder didaktischen Phasenstruktur mit organisatorischem Zweck. Nur in diesem Fall entfallen `grafic-title` und `bildquelle`; stattdessen steht direkt ueber der Tabelle genau die knappe Zeile `**Gesamtdauer:** ca. XX Minuten ⏱️`, wobei die Minuten aus den Phasen summiert oder konsistent geschaetzt werden.
- Die Quellenzeile folgt immer dem Muster `Bildquelle: [Herkunft] · Lizenz: [Lizenzangabe]`.
- Der Begriff bleibt auch bei Tabellen und vergleichbaren Visualisierungen immer `Bildquelle`.
- Im Blog werden freie Lizenzen immer als HTML-Link ausgegeben, z. B. `Lizenz: <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener noreferrer">CC BY-SA 4.0</a>`.
- Wenn KI beteiligt war, wird dies nur als Zusatz in der Herkunft genannt, z. B. `Eigene Darstellung (erstellt mit ChatGPT)`.
- Fuer nicht frei verwendbare Inhalte bleibt die Formulierung `Lizenz: nicht frei verwendbar` verbindlich.

---

## 📚 Literatur und Quellen (Format bei vorhandenem oder erforderlichem Abschnitt)

Ist ein Literaturabschnitt vorhanden oder erforderlich, beginnt er mit genau
einem kanonischen Anker unmittelbar vor der Ueberschrift:

```markdown
<span id="literatur"></span>

## Literatur und Quellen
```

- bibliografische Haupteinträge gesammelt und konsistent ausgeben
- zusätzliche Zugriffe bei Bedarf als Badge oder Weblink ergänzen
- Ist ein Literaturabschnitt weder erforderlich noch vorhanden, entfallen Abschnitt
  und Anker; keine Dummy-Anker, unsichtbaren Ersatzabschnitte oder Verweise auf
  einen fehlenden Literaturbereich erzeugen.
