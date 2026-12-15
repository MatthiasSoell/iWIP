---
title: "Wie offen ist eigentlich meine Lehre?"
author: "Prof. Dr. Matthias Söll"
date: 2026-12-14
lastmod: 2026-12-14
draft: false
permalink: "/blog/oer/oer_kodex/"
description: >
  Ein Selbstversuch: Ich prüfe die elf Grundsätze des OER-Kodex an meiner eigenen Hochschullehre.
  Lehrende können anhand der Beispiele und der Kurzfassung ihre Entscheidungen zu Lizenzen, Zugang und Nachnutzung reflektieren.
summary: >
  Vom Hörsaal in Jena zum eigenen Lehreblog in Rostock – wie ich die elf Grundsätze unseres OER-Kodex an meiner eigenen Lehrpraxis erprobe und anpasse.
tags: [OER, OER-Kodex, Hochschullehre, Open Educational Practices, SciBlog iWIP, Lehrplanung]
categories: [OER, Lehre, Hochschuldidaktik]

oer:
  is_oer: true
  kind: "article"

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

  in_language:
    - "de"

  learning_resource_type:
    - id: "https://w3id.org/kim/hcrt/text"
      name: "Text"

  educational_level:
    - id: "https://w3id.org/kim/educationalLevel/level_A"
      name: "Hochschule"

  audience:
    - "Hochschullehrende"

  keywords:
    - "Open Educational Resources"
    - "OER-Kodex"
    - "Reflexion der Lehrpraxis"
    - "Offene Hochschullehre"
    - "Creative Commons"
    - "Nachnutzung von Lehrmaterialien"
    - "KI-gestützte Lehrplanung"
  time_required: "PT25M"

  about:
    - id: "https://w3id.org/kim/hochschulfaechersystematik/n270"
      name: "Berufs- und Wirtschaftspädagogik"
    - id: "https://w3id.org/kim/hochschulfaechersystematik/n181"
      name: "Wirtschaftspädagogik"
    - id: "https://w3id.org/kim/hochschulfaechersystematik/n33"
      name: "Erziehungswissenschaften"

  todos: []
---

<div class="top-toggle">
  <button id="md-copy-btn" title="Markdown kopieren (ohne Bilder)">📑</button>
  <button onclick="triggerPrint()" title="Blog speichern">📥</button>
  <button class="iwip_help_btn"
        type="button"
        aria-haspopup="dialog"
        aria-controls="iwip_help_overlay"
        aria-expanded="false"
        title="Hinweise zur Nutzung">
  ⓘ
  </button>
</div>

{{< oer-meta >}}

## Mein Weg zu freien Bildungsmaterialien und meinem persönlichen OER-Kodex

<span class="content-emoji">💭</span> **Wie hältst Du es eigentlich selbst mit dem Kodex, an dem Du mitgeschrieben hast?**

Für einen Podcast über die [Entwicklung unseres Kodex zur Arbeit mit offenen Bildungsmaterialien](https://www.co-woerk.de/oer-kodex-2/) wollte ich genau das herausfinden.

Wir haben den Kodex als **Reflexions- und Entscheidungshilfe** konzipiert. Zeit, ihn selbst auszuprobieren.

Dafür habe ich meinen [KI-Planungsagenten](/iWIP/blog/oer/blog_agent/) kurzerhand zweckentfremdet. Statt mit mir eine Lehrveranstaltung zu planen, sollte er mir diesmal als **kritischer Interviewpartner** zur Verfügung stehen.

Zunächst wollte ich erzählen, wie ich zu offenen Bildungsmaterialien gekommen bin. Anschließend haben wir die elf Grundsätze des Kodex im Dialog durchgearbeitet. Dabei sind wir jeweils ähnlich vorgegangen.

- <span class="content-emoji">📖</span> **Der Grundsatz** – Mein Planungsagent konfrontierte mich mit dem jeweiligen Grundsatz des gemeinsam entwickelten OER-Kodex.
- <span class="content-emoji">🪞</span> **Meine Reflexion** – Durch kritische Rückfragen unterstützte er mich dabei, meine bisherige Praxis zu reflektieren, Entscheidungen zu begründen und Widersprüche aufzudecken.
- <span class="content-emoji">🧭</span> **Mein Grundsatz** – Auf dieser Grundlage entwickelte er einen Vorschlag für die Formulierung meines persönlichen Grundsatzes, den wir anschließend gemeinsam diskutierten und gegebenenfalls überarbeiteten.

Auch bei der Strukturierung und sprachlichen Ausarbeitung dieses Beitrags hat mich mein Planungsagent unterstützt.

Wenn Du möchtest, begleite mich zunächst auf einer kleinen autobiografischen Reise. Du kannst aber auch direkt in die Reflexion der elf Grundsätze einsteigen oder einen Blick auf das Ergebnis werfen. Die Entscheidung überlasse ich ganz Dir. 😉

- <span class="content-emoji">🎓</span> [Mein Weg zu freien Bildungsmaterialien](#von-der-faszination-für-die-universität-zur-eigenen-offenen-lehre)
- <span class="content-emoji">🪞</span> [Meine Auseinandersetzung mit den elf Grundsätzen des OER-Kodex](#gliederung)
- <span class="content-emoji">🧭</span> [Mein persönlicher OER-Kodex zum Mitnehmen](#kurzfassung)

## Von der Faszination für die Universität zur eigenen offenen Lehre

<span class="content-emoji">🎓</span> Seit ich mich 2004 als Student an der Friedrich-Schiller-Universität Jena eingeschrieben habe, fasziniert mich die Universität als Institution. Ganz besonders faszinieren mich die **Freiheiten**, die mit ihr verbunden sind.

Die Vorstellung, dass ich ein Universitätsgebäude betreten, mich in einen Hörsaal setzen und einer Vorlesung zu einem Thema lauschen kann, das mich interessiert, finde ich bis heute großartig. Dass ich für den Erwerb eines akademischen Abschlusses bestimmte Voraussetzungen erfüllen und mich immatrikulieren muss, erscheint mir dabei durchaus nachvollziehbar.

Nach und nach stellten sich **erste Störgefühle** ein. Für einige Lehrveranstaltungen mussten wir Skripte erwerben, für andere führte der Weg in die nahe gelegene Buchhandlung, um mitunter recht teure Lehrbücher zu kaufen.

Während meiner wissenschaftlichen Qualifikationsphasen habe ich mich gegen solche Widersprüche kaum zur Wehr gesetzt. Im Austausch mit Kolleg:innen aus den Bereichen Open Science und Forschungsdaten begann mich eine Frage zu beschäftigen, die mich bis heute begleitet.

<span class="content-emoji">💭</span> Warum bezahlen wir für den Zugang zu wissenschaftlichen Erkenntnissen, deren Gewinnung wir als Gesellschaft bereits finanziert haben?

Die Idee der **Open Educational Resources (OER)** begeisterte mich entsprechend. Mit [Co-WOERK](https://www.co-woerk.de/), meinem ersten selbst eingeworbenen Projekt als Professor, erhielt ich schließlich die Gelegenheit, diese Entwicklung in der akademischen und beruflichen Bildung mitzugestalten.

**Einen kleinen Schönheitsfehler hatte die Sache allerdings.**

Ich beschäftigte mich intensiv mit den strategischen Voraussetzungen für die Verbreitung von OER. **Meine eigenen Lehrveranstaltungen veröffentlichte ich derweil weiterhin nicht als OER.**

Bereits vorbereitete Lehrveranstaltungen nachträglich für eine Veröffentlichung aufzubereiten, erschien mir ausgesprochen aufwändig und wenig kreativ.

Inspiriert durch meine Kollegin [Silvia Retzlaff](https://silviaretzlaff.de) und das Projekt [FOERBICO](https://oer.community) besann ich mich schließlich auf meine eigenen Anfänge in der digitalen Welt.

<span class="content-emoji">💻</span> Als Jugendlicher hatte ich mir HTML, CSS, PHP und den Umgang mit MySQL beigebracht. Zugegebenermaßen vorrangig, um eine **Clanseite für ein Onlinespiel** zu betreiben. <span class="content-emoji">😉</span>

Irgendwo hatte ich zudem einmal aufgeschnappt, dass dem Internet die Offenheit gewissermaßen in die DNA geschrieben sei.

Ich arbeitete mich in die Ressourcen von FOERBICO ein und begann, einen eigenen Blog aufzusetzen. Den Blog, auf dem Du gerade diesen Beitrag liest.

Und plötzlich wurde die Beschäftigung mit der Veröffentlichung meiner Lehrmaterialien für mich zu einer **ausgesprochen kreativen Angelegenheit**.

Inzwischen unterstützt mich ein selbst entwickelter KI-Agent bei der kritisch-diskursiven, fachdidaktischen [Planung meiner Lehrveranstaltungen](/iWIP/blog/oer/workflow_hochschullehre/). Aus meinen Blogbeiträgen entstehen weitgehend automatisiert die zugehörigen Präsentationen. Auch die Indizierung meiner Lehrmaterialien im [Open Educational Resources Search Index (OERSI)](https://oersi.org) erfolgt automatisiert.

Die Veröffentlichung meiner Lehre als OER ist damit zunehmend zu einem **selbstverständlichen Bestandteil meiner Lehrplanung** geworden.

<p class="grafic-title">Offene Türen – vom Hörsaal in Jena zum Lehreblog in Rostock</p>
{{< blog_image_overlay src="offene_tueren_zur_lehre.jpg" alt="Links betritt ein Student einen Hörsaal. Rechts öffnet er als Professor einer Frau mit Tablet die Tür zum Rostocker Stadthafen. Auf Buch, Laptop, Leinwand und Tablet ist der SciBlog iWIP zu sehen." id="iwip_oer_kodex_offene_tueren_overlay" >}}
<p class="bildquelle">Bildquelle: Eigene Darstellung (erstellt mit ChatGPT) · Lizenz: <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener noreferrer">CC BY-SA 4.0</a></p>

## Und wie offen ist meine Lehre eigentlich?

An meiner Universität erlebe ich die aktive OER-Community als überschaubar. Umso mehr reizte es mich, gemeinsam mit Kolleg:innen einen OER-Kodex zu entwickeln.

Neben der Arbeit an einer möglichen OER-Policy interessierte mich eine Frage, deren Beantwortung ich weitgehend selbst in der Hand habe.

<span class="content-emoji">💭</span> **Wie möchte ich persönlich mit offenen Bildungsmaterialien umgehen?**

Dabei interessiert mich auch, an welchen Stellen ich meinen eigenen Ansprüchen bislang nicht gerecht werde.

## Elf Grundsätze im Selbstversuch

Im Dezember 2024 fragten wir uns in den Projekten [Ombrella](https://www.mosbach.dhbw.de/ombrella/) und [Co-WOERK](https://www.co-woerk.de/), wie wir die institutionelle Perspektive von OER-Policys und Leitlinien um die persönliche ergänzen könnten. **Wie viel Orientierung kann ein Kodex geben, ohne den Einzelnen die Entscheidung abzunehmen?** Die Rückmeldungen aus Workshops und Gesprächen mit Kolleg:innen halfen uns, die Grundsätze über mehrere Fassungen hinweg weiterzuentwickeln.

<span class="content-emoji">📖</span> Die Überschriften und die jeweils mit **„Der Grundsatz“** gekennzeichneten Passagen stammen aus Buschler, S., Retzlaff, S., Philipp, S., Walter, N., Günther-Deimling, E. & Söll, M. (2026). *Kodex zur Arbeit mit offenen Bildungsmaterialien. Eine Reflexions- und Entscheidungshilfe für Einzelpersonen und Gruppen im Hochschulkontext*, S. 7–13 (redaktionelle Endfassung vom 09.11.2026, DOI laut Manuskript 10.18453/rosdok_id00005939). Ich habe jeweils die Ich-Form ausgewählt. Für diese Passagen gilt weiterhin [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

### Gliederung

1. [Offenheit von Beginn an](#g1)
2. [Institutionelle Rahmenbedingungen](#g2)
3. [Rechtliche Vorgaben und ethische Folgen](#g3)
4. [Zugänglichkeit, Inklusion und Diskriminierungssensibilität](#g4)
5. [Lizenzen und Freigaben](#g5)
6. [Dokumentation von Herkunft, Rechten und Bearbeitungen](#g6)
7. [Beiträge, Rollen und Verantwortlichkeiten](#g7)
8. [Würdigung von OER als Lehr-, Entwicklungs- und Transferleistung](#g8)
9. [Offene Veröffentlichung, Auffindbarkeit und Nachnutzung](#g9)
10. [Verlässliche Weiterarbeit mit OER](#g10)
11. [Offenheit in der Hochschulpraxis](#g11)

<span class="content-emoji">🧭</span> Direkt zur [Kurzfassung meines persönlichen OER-Kodex](#kurzfassung) am Ende des Beitrags.

## 1 | Ich denke Offenheit von Beginn an mit {#g1}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Bei der Planung von Lehr- und Lernmaterialien prüfe ich zunächst, ob geeignete OER bereits vorhanden sind und nachgenutzt oder angepasst werden können. Bei neuen Materialien kläre ich frühzeitig, ob und wie sie frei zugänglich und unter einer offenen Lizenz veröffentlicht werden können.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Wenn ich eine Lehrveranstaltung plane, beginne ich in aller Regel nicht bei null. Meist liegen bereits Vorarbeiten vor, die ich gemeinsam mit den zugrunde liegenden Quellen zunächst sichte. Anschließend recherchiere ich nach aktueller Literatur und weiteren Materialien.

Dabei suche ich auch auf OER-Portalen. Die Ausbeute im Bereich der Wirtschaftsdidaktik und Wirtschaftspädagogik ist nach meiner bisherigen Erfahrung überschaubar.

Entsprechend häufig greife ich auf Open-Access-Publikationen zurück. Allen voran auf die beiden Lehrbücher [„Wirtschaftsunterricht gestalten“ (7. Auflage, 2025) und „Einführung in die Berufs- und Wirtschaftspädagogik“ (4. Auflage, 2026)](https://www.wirtschaftsunterricht-gestalten.de/download) von Karl Wilbers sowie auf die zahlreichen Beiträge der Online-Zeitschrift [bwp@ Berufs- und Wirtschaftspädagogik – online](https://www.bwpat.de).

Gerade die Lehrbücher von Karl Wilbers verdeutlichen den **Unterschied zwischen Open Access und OER**. Ich kann sie kostenlos lesen. Die Lizenz [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.de) erlaubt mir nicht, bearbeitete Fassungen weiterzugeben.

Selbstverständlich empfehle ich meinen Studierenden auch Literatur, die in kostenpflichtigen Büchern, Sammelwerken oder wissenschaftlichen Zeitschriften erschienen ist. Dabei bemühe ich mich, die Publikationen so zu verlinken, dass sie möglichst leicht auffindbar sind.

**Leicht auffindbar bedeutet noch lange nicht frei zugänglich.**

Sollte ich auf die Auseinandersetzung mit einem für meine Disziplin grundlegenden Werk verzichten, weil es nicht frei zugänglich ist? Und wäre eine solche Entscheidung gegenüber meinen Studierenden überhaupt zu verantworten?

Bei meinen eigenen Materialien hat die Entscheidung für OER inzwischen Einfluss darauf, wie ich einen Gegenstand für die Lehre aufbereite. **Abbildungen erstelle ich überwiegend selbst.** Häufig möchte ich andere Zusammenhänge hervorheben als die Autor:innen der Vorlage.

Ähnlich verhält es sich mit Statistiken. Viele der Daten, die ich verwende, stellen die Statistischen Ämter des Bundes und der Länder unter freien Lizenzen bereit. Ich kann daraus gezielt auswählen, welche Daten ich wie visualisiere.

Die Entscheidung für OER führt mich damit immer wieder zu einer Frage zurück, die ich mir als Wirtschaftsdidaktiker ohnehin stellen sollte.

<span class="content-emoji">🎯</span> **Was genau möchte ich mit dieser Darstellung zeigen?**

Für die Planung, Aufbereitung und Veröffentlichung einer 90-minütigen Lehrveranstaltung investiere ich **mitunter bis zu sechs Stunden**. Dafür steht am Ende in aller Regel eine fachlich fundiert recherchierte, aktuelle und unter einer Creative-Commons-Lizenz veröffentlichte Lehrveranstaltung, auf die ich selbst und hoffentlich auch andere zurückgreifen können.

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich recherchiere bereits bei der Lehrplanung nach OER. Bei vergleichbarer fachlicher und didaktischer Eignung bevorzuge ich offen lizenzierte Materialien und frei zugängliche Literatur. Eigene Materialien plane ich so, dass ich sie möglichst offen veröffentlichen kann.
{{< /callout >}}

## 2 | Ich berücksichtige institutionelle Rahmenbedingungen {#g2}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Ich verschaffe mir vor der Nutzung, Erstellung oder Veröffentlichung von OER einen Überblick über relevante Vorgaben, strategische Ziele, Beratungsangebote und technische Infrastrukturen der eigenen Institution. Diese Rahmenbedingungen fließen in die Entscheidungen und den weiteren Arbeits- und Entwicklungsprozess mit ein.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Bevor ich meinen eigenen Blog aufgesetzt habe, habe ich mich intensiv mit den technischen Möglichkeiten meiner Universität auseinandergesetzt.

An der Universität Rostock stehen mir mit Stud.IP und ILIAS zwei Learning-Management-Systeme zur Verfügung. In Stud.IP habe ich für meine Lehrmaterialien keine Möglichkeit zur frei zugänglichen Veröffentlichung gefunden. In ILIAS erschien mir die Umsetzung für meine Zwecke ausgesprochen komplex.

Auch den universitätseigenen GitLab-Server habe ich in Betracht gezogen. Dort stand mir die für mein Vorhaben benötigte Funktion GitLab Pages nicht zur Verfügung.

So habe ich mich bewusst für eine externe Lösung mit **GitHub und GitHub Pages** entschieden. Stud.IP nutze ich in meiner Lehre übrigens weiterhin. Schließlich lassen sich die Inhalte meines Blogs problemlos in meine dortigen Lehrveranstaltungen einbinden.

Damit schließt sich für mich ein Stück weit der Kreis zu meinen eingangs geschilderten Erfahrungen als Student.

<span class="content-emoji">💭</span> **Warum sollte der Zugang zu meinen Lehrmaterialien davon abhängen, ob jemand in meine Lehrveranstaltung eingeschrieben ist?**

An der Universität Rostock gibt es ein universitätsweites [Leitbild für Studium und Lehre](https://www.hqe.uni-rostock.de/qualitaetshandbuch/qualitaetsentwicklung/leitbild-fuer-studium-und-lehre/). An meiner Fakultät haben wir ergänzend [Leitlinien für die Digitalisierung in Studium und Lehre](https://www.wsf.uni-rostock.de/fakultaetsstruktur/fakultaetsmanagement/leitlinien-fuer-digitalisierung-in-studium-und-lehre/) entwickelt.

Freie Bildungsmaterialien finden in beiden Dokumenten bislang **keine ausdrückliche Berücksichtigung**. Auch in dem Dokument, an dessen Entwicklung ich selbst mitgewirkt habe.

Mit ihrer [Open-Access-Erklärung](https://www.uni-rostock.de/universitaet/organisation/rechtsgrundlagen/leitlinien-und-empfehlungen/) hat sich die Universität Rostock bereits 2015 für den freien Zugang zu wissenschaftlichen Publikationen ausgesprochen. OER und weiterführende Fragen zu Open Science nehmen in den hochschulpolitischen Diskussionen, die ich erlebe, bislang vergleichsweise wenig Raum ein.

Ich engagiere mich dafür, dass sich dies ändert. Gleichzeitig liegt gerade darin für mich ein besonderer Reiz unseres Kodex.

**Ich muss nicht auf eine institutionelle OER-Policy warten, um meine eigene Lehre zu öffnen.**

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich prüfe, welche Vorgaben und Angebote meiner Universität für meine offene Lehre relevant sind. Wo mir geeignete Werkzeuge fehlen, suche ich nach Alternativen. Im Rahmen meiner Möglichkeiten gestalte ich die Bedingungen für offene Bildung an meiner Universität mit.
{{< /callout >}}

## 3 | Ich beachte rechtliche Vorgaben und ethische Folgen {#g3}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Ich nutze und veröffentliche nur Inhalte, für die die erforderlichen Rechte, Erlaubnisse oder gesetzlichen Nutzungsmöglichkeiten vorliegen. Zusätzlich berücksichtige ich mögliche Auswirkungen auf beteiligte und dargestellte Personen.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Im Zuge meiner Beschäftigung mit OER habe ich mich deutlich intensiver mit dem Urheberrecht auseinandergesetzt, als ich es zuvor getan hatte. Dies gilt insbesondere für die urheberrechtlichen Bestimmungen und **Lizenzbedingungen** der Materialien, die ich für meine Lehre verwende.

Die Veröffentlichung von Lehrmaterialien im Internet stellt dabei durchaus eine Herausforderung dar.

So darf ich beispielsweise eine urheberrechtlich geschützte Abbildung aus einem Fachbuch unter den Voraussetzungen des [§ 60a UrhG](https://www.gesetze-im-internet.de/urhg/__60a.html) vollständig in meiner Lehrveranstaltung zeigen und meinen Studierenden über Stud.IP zur Verfügung stellen. Dieselbe Abbildung darf ich jedoch nicht ohne Weiteres auf meinem öffentlich zugänglichen Blog veröffentlichen.

<span class="content-emoji">⚖️</span> **Ausgerechnet die Öffnung meiner Lehre schränkt damit meine Möglichkeiten ein, auf bestehende Bildungsmaterialien zurückzugreifen.**

Bei der Angabe meiner Quellen verfahre ich nach einem recht einfachen Grundsatz. Lieber einmal zu viel und zu ausführlich als einmal zu wenig. Auch den Einsatz generativer KI lege ich transparent offen.

Mir ist bewusst, dass eine ausführliche Quellenangabe **keine fehlenden Nutzungsrechte ersetzt**. Ebenso wenig möchte ich für mich in Anspruch nehmen, sämtliche urheberrechtlichen Fragen abschließend beurteilen zu können.

Ein gewisses Restrisiko bleibt.

Dieses schätze ich für meine bisherige Veröffentlichungspraxis als vergleichsweise gering ein und bin bereit, es in Kauf zu nehmen. Dafür ist mir der Mehrwert frei zugänglicher Lehrmaterialien zu groß.

Über das Urheberrecht hinaus beschäftigt mich eine Frage, sobald Studierende eigene Arbeiten einbringen.

<span class="content-emoji">💭</span> Wie frei fühlt sich jemand, mir **die Veröffentlichung einer Arbeit abzuschlagen**, wenn ich diese Arbeit anschließend noch benote?

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich prüfe vor der Veröffentlichung, welche Rechte und Lizenzen für meine Materialien gelten und welche Folgen die Veröffentlichung für andere haben kann. Bei Beiträgen von Studierenden achte ich besonders darauf, dass sie sich ohne Nachteile gegen eine Veröffentlichung entscheiden können.
{{< /callout >}}

## 4 | Ich gestalte OER zugänglich, inklusiv und diskriminierungssensibel {#g4}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Ich gestalte Inhalte, Sprache, Formate und technische Zugänge so, dass Menschen mit unterschiedlichen Voraussetzungen OER möglichst selbstständig nutzen und bearbeiten können. Unterschiedliche Perspektiven werden einbezogen; Stereotype oder ausgrenzende Darstellungen werden vermieden.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Dass meine Lehrmaterialien frei zugänglich sind, bedeutet noch lange nicht, dass sie für alle Menschen gleichermaßen zugänglich sind.

Wer meinen Blog liest, kann etwa die Schrift im Browser vergrößern oder zwischen einer hellen und einer dunklen Darstellung wechseln. Die Beiträge lassen sich im Markdown-Format kopieren und weiterverarbeiten. Wer möchte, kann sich beispielsweise mithilfe generativer KI komplexe Textpassagen sprachlich vereinfachen oder erläutern lassen.

Bei der sprachlichen Gestaltung meiner Lehrmaterialien, der Auswahl von Beispielen und der Erstellung von Abbildungen bemühe ich mich, unterschiedliche Lebenswirklichkeiten und Perspektiven zu berücksichtigen. Hinsichtlich der Sprache orientiere ich mich unter anderem an den [Hinweisen der Gleichstellungsbeauftragten der Universität Rostock](https://www.uni-rostock.de/universitaet/vertretungen-und-beauftragte/gleichstellungsbeauftragte-gba/gendergerechte-sprache-1/).

<span class="content-emoji">💭</span> Würde ich meine Lehrmaterialien deshalb als barrierefrei bezeichnen? Vermutlich eher als **barrierearm**.

Hinzu kommt, dass sich gesellschaftliche Vorstellungen, sprachliche Konventionen und Sensibilitäten verändern. Was mir heute als angemessen erscheint, kann morgen bereits Anlass für eine kritische Auseinandersetzung sein.

**Auch in dieser Hinsicht sind meine Lehrmaterialien vermutlich niemals fertig.**

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich gestalte meine Lehrmaterialien möglichst barrierearm. Ich verfolge gesellschaftliche Debatten und prüfe meine Sprache, Beispiele und Abbildungen immer wieder darauf, welche Perspektiven fehlen und welche Darstellungen Menschen ausgrenzen könnten.
{{< /callout >}}

## 5 | Ich wähle Lizenzen und Freigaben, die möglichst weitgehende Nachnutzung ermöglichen {#g5}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Nachdem die erforderlichen Rechte geklärt sind, wähle ich eine zum Materialtyp und zum angestrebten Nutzungsspielraum passende offene Lizenz oder Freigabe. Einschränkungen werden nur in gut begründeten Sonderfällen gewählt und ihre Folgen werden transparent gemacht.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Meine Lehrmaterialien veröffentliche ich in aller Regel unter der Lizenz [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de).

Aber warum nicht unter der noch offeneren Lizenz CC BY 4.0, die wir in unserem Kodex selbst als häufig geeignete Grundlage empfehlen?

Ich erinnere mich an Berichte über die Fotoplattform Flickr, die 2014 **rund 50 Millionen** frei lizenzierte Fotografien als kostenpflichtige Wandbilder anbot, ohne die betreffenden Fotograf:innen an den Einnahmen zu beteiligen. Nach Protesten [nahm Flickr die Bilder wieder aus dem Angebot](https://blog.flickr.net/en/2014/12/18/an-update-on-flickr-wall-art/).

Bei der Recherche für diesen Beitrag musste ich feststellen, dass laut [Creative Commons (2014)](https://creativecommons.org/2014/12/18/flickr-removes-cc-licensed-photos-from-wall-art-program/) sowohl unter CC BY als auch unter CC BY-SA veröffentlichte Fotografien betroffen waren.

So viel also zur Wirksamkeit meiner eigenen Lizenzentscheidung. <span class="content-emoji">😉</span>

Aber wie würde ich reagieren, wenn jemand morgen auf die Idee käme, meine frei lizenzierten Blogbeiträge zusammenzustellen und **als gedrucktes Lehrbuch zu verkaufen**?

Zugegebenermaßen fände ich das im ersten Moment vermutlich etwas bitter.

Andererseits frage ich mich, wer dieses Buch kaufen würde, wenn die Inhalte frei im Internet zugänglich sind und darüber hinaus die vielfältigen Nutzungsmöglichkeiten eines Browsers bieten.

Und wenn es jemandem gelingt, durch die Aufbereitung meiner Materialien für ein gedrucktes Lehrbuch **einen solchen Mehrwert** zu schaffen, dass Menschen bereit sind, dafür Geld auszugeben, dann hat diese Person offenbar eine Leistung erbracht, die sie sich meines Erachtens auch bezahlen lassen darf.

Grundsätzlich habe ich nichts gegen kommerzielle Geschäftsmodelle, auch im Bildungsbereich. Wenn ich meine eigenen Lehrmaterialien für qualitativ hochwertig halte, weshalb sollte ich dann etwas dagegen haben, dass sie auch in kommerziellen Bildungsangeboten eingesetzt werden? Mir ist es lieber, dass mit guten Bildungsmaterialien Geld verdient wird, als dass aus lizenzrechtlichen Gründen auf schlechtere zurückgegriffen wird.

<span class="content-emoji">💭</span> **Was möchte ich mit ShareAlike also erreichen?**

Wenn jemand meine Materialien bearbeitet und diese Bearbeitung veröffentlicht, sollen auch andere sie **unter denselben oder kompatiblen Lizenzbedingungen** weiternutzen können.

Für einzelne Bestandteile eines Beitrags können andere Bedingungen gelten. Wenn ich etwa eine fremde Abbildung verwende, deren Lizenz die kommerzielle Nutzung ausschließt, kennzeichne ich sie gesondert. Wer den Beitrag kommerziell nutzen möchte, kann die Abbildung dann beispielsweise ersetzen.

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich veröffentliche meine eigenen Lehrmaterialien grundsätzlich unter CC BY-SA 4.0. Damit ermögliche ich auch die kommerzielle Nutzung und halte veröffentlichte Bearbeitungen für die weitere Nachnutzung offen. Abweichende Bedingungen für einzelne Bestandteile kennzeichne ich gesondert.
{{< /callout >}}

## 6 | Ich dokumentiere Herkunft, Rechte und Bearbeitungen nachvollziehbar {#g6}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Ich kennzeichne eigene und nachgenutzte Bestandteile so, dass Urheberschaft, Herkunft, Lizenz, Lizenzumfang und Bearbeitungen eindeutig nachvollzogen werden können. Lizenzhinweise und wesentliche Metadaten bleiben dauerhaft mit dem Material verbunden. Beim Einsatz generativer KI dokumentiere ich Art und Umfang so, dass Nachnutzende erkennen können, welche Bestandteile damit erzeugt oder wesentlich bearbeitet wurden und welche Funktion die KI im Entstehungsprozess hatte.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Die Quellen meiner Abbildungen nenne ich in der Regel direkt im Beitrag. Das gilt auch, wenn ich eine Darstellung mithilfe generativer KI weiterentwickelt habe. Ergänzende Informationen hinterlege ich bei Bedarf als Kommentare in den zugrunde liegenden Markdown-Dateien.

Bei der Nachnutzung offen lizenzierter Materialien orientiere ich mich an der [TULLU-Regel](https://open-educational-resources.de/oer-tullu-regel/). Die fünf Buchstaben erinnern mich an **T**itel, **U**rheber:in, **L**izenz, **L**ink zur Lizenz und **U**rsprungsort.

Da ich diesbezüglich gerne mit gutem Beispiel vorangehen möchte, stelle ich meinen als OER veröffentlichten Blogbeiträgen eine Informationsbox voran. Dort findest Du unter anderem Angaben zur Urheberschaft und Lizenzierung. Einen **Zitiervorschlag** liefere ich gleich mit. Probier es oben auf dieser Seite einmal aus. Ein Klick genügt, um ihn zu kopieren.

Etwas schwieriger finde ich die Frage, wie detailliert ich den Einsatz generativer KI dokumentieren sollte.

Dass ich meine Lehrveranstaltungen im Dialog mit einem eigens entwickelten KI-Agenten plane, lege ich grundsätzlich offen. Auch bei der Erstellung und Bearbeitung von Abbildungen, Tabellen und vergleichbaren Materialien kennzeichne ich den Einsatz generativer KI.

<span class="content-emoji">💭</span> **Aber muss ich tatsächlich bei jedem Satz dokumentieren, ob ich ihn auf Anregung meines KI-Agenten umformuliert habe?**

Für mich habe ich diese Frage mit Nein beantwortet. Bei meiner Lehrplanung berät mich der Agent und hinterfragt meine Entscheidungen.

Bei diesem Beitrag hat er darüber hinaus **ganze Textpassagen** vorgeschlagen. Diesen Unterschied möchte ich für Dich nachvollziehbar machen. Die fachlichen und didaktischen Entscheidungen und die Verantwortung für die veröffentlichten Inhalte liegen bei mir.

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich orientiere mich bei der Nachnutzung an der TULLU-Regel und kennzeichne Bearbeitungen. Für meine eigenen Veröffentlichungen stelle ich Metadaten, Lizenzhinweise und Zitiervorschläge bereit. Ich mache sichtbar, wofür und in welchem Umfang ich generative KI einsetze.
{{< /callout >}}

## 7 | Ich mache Beiträge, Rollen und Verantwortlichkeiten sichtbar {#g7}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Ich kläre frühzeitig, wer auf welche Weise zur OER beiträgt, wie Personen benannt werden und wer Verantwortung für Veröffentlichung, Pflege und Kommunikation übernimmt. Inhaltliche, didaktische, gestalterische, technische, redaktionelle und weitere wesentliche Beiträge werden angemessen anerkannt.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Auch wenn es sich bei diesem Blog um meinen persönlichen Lehreblog handelt, entstehen die hier veröffentlichten Inhalte keineswegs ausschließlich an meinem Schreibtisch.

Wenn Kolleg:innen an der Entwicklung und Ausarbeitung eines Beitrags mitwirken, werden sie entsprechend als **Co-Autor:innen** aufgeführt. Ein Beispiel dafür ist der gemeinsam mit Silvia Retzlaff und Nancy Walter veröffentlichte Beitrag [„Die OER-Anreizmatrix im Praxistest – Co-WOERK Teamtreffen“](https://matthiassoell.github.io/iWIP/blog/oer/anreize/).

Etwas schwieriger gestaltet sich die Anerkennung von Ideen und Anregungen, die im kollegialen Austausch entstehen. Schließlich lebt wissenschaftliches Arbeiten gerade auch von diesem Austausch.

Wenn **wesentliche Ideen, Vorarbeiten oder Anregungen** auf andere Personen zurückgehen, versuche ich, dies nachvollziehbar zu machen.

<span class="content-emoji">🤝</span> Ein Beispiel dafür findet sich bereits in der Einleitung dieses Beitrags.

Ob Du diese Zeilen heute auf meinem eigenen Blog lesen könntest, wenn mich Silvia Retzlaff seinerzeit nicht dazu inspiriert hätte?

Wer weiß. <span class="content-emoji">😉</span>

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich vereinbare mit meinen Kolleg:innen, wie wir unsere Beiträge kenntlich machen und wer die Veröffentlichung und Pflege übernimmt. Neben gemeinsamer Autor:innenschaft würdige ich auch wesentliche Ideen, Vorarbeiten und Anregungen.
{{< /callout >}}

## 8 | Ich würdige OER als Lehr-, Entwicklungs- und Transferleistung {#g8}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Ich dokumentiere veröffentlichte OER als eigenständige Lehr-, Entwicklungs- oder Transferleistung. In der Zusammenarbeit mit anderen trage ich zu einem wertschätzenden Umgang mit dem eingebrachten Wissen, der eingesetzten Zeit und der übernommenen Verantwortung bei. Dabei wird auch die Bereitschaft gewürdigt, Wissen zu teilen, auf den Beiträgen anderer aufzubauen und eigene Arbeit für die Nutzung und Weiterentwicklung durch andere zu öffnen.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Die Entwicklung und Veröffentlichung freier Bildungsmaterialien ist mir persönlich sehr wichtig. Überhaupt wünsche ich mir, dass die Lehre im Verhältnis zu wissenschaftlichen Publikationen einen höheren Stellenwert für die Karriere von Wissenschaftler:innen erhält.

Dafür setze ich mich im Rahmen meiner Möglichkeiten ein, beispielsweise bei der Gewichtung entsprechender Leistungen in **Berufungsverfahren**.

<span class="content-emoji">💭</span> **Aber würde ich Nachwuchswissenschaftler:innen uneingeschränkt empfehlen, ebenso viel Zeit in die Entwicklung und Veröffentlichung freier Bildungsmaterialien zu investieren, wie ich es selbst tue?**

Vermutlich nicht.

Ich habe weiter oben beschrieben, dass ich mitunter bis zu sechs Stunden in die Vorbereitung und Veröffentlichung einer 90-minütigen Lehrveranstaltung investiere. Diese Zeit steht mir für andere Aufgaben, beispielsweise das Verfassen wissenschaftlicher Publikationen, nicht zur Verfügung.

Als Professor kann ich diese Entscheidung heute unter anderen Voraussetzungen treffen als während meiner eigenen wissenschaftlichen Qualifikationsphasen.

Solange sich die Rahmenbedingungen wissenschaftlicher Karrieren nur langsam verändern, müssen Nachwuchswissenschaftler:innen einen **individuellen Kompromiss** zwischen ihrem Engagement in Forschung und Lehre finden.

Dass dies ausgerechnet auch für die Fachdidaktiken gilt, in denen wir uns wissenschaftlich mit der Gestaltung von Lehr-Lern-Prozessen beschäftigen, finde ich durchaus bemerkenswert.

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich würdige die Entwicklung und Veröffentlichung von OER als eigenständige wissenschaftsbezogene Lehr-, Entwicklungs- und Transferleistung. Ich setze mich für eine stärkere Berücksichtigung dieser Leistungen in wissenschaftlichen Karrierewegen ein und berücksichtige zugleich die individuellen Qualifikationsziele und Rahmenbedingungen von Nachwuchswissenschaftler:innen.
{{< /callout >}}

## 9 | Ich veröffentliche OER offen, auffindbar und technisch nachnutzbar {#g9}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Ich veröffentliche OER an einem öffentlich zugänglichen, möglichst dauerhaft verfügbaren Ort. Die Materialien werden mit aussagekräftigen Metadaten versehen. Nach Möglichkeit werden persistente Identifikatoren, maschinenlesbare Lizenzangaben sowie offene und bearbeitbare Formate genutzt.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Spätestens an dieser Stelle kommt wohl wieder der Jugendliche in mir zum Vorschein, der seinerzeit mit Begeisterung an seiner Clanseite gebastelt hat. <span class="content-emoji">😉</span>

Bei der Entwicklung meines Blogs waren mir insbesondere vier Dinge wichtig.

- <span class="content-emoji">🌐</span> **Freier Zugang** – Meine Lehrmaterialien sollen ohne Registrierung oder institutionelle Zugehörigkeit zugänglich sein.
- <span class="content-emoji">📝</span> **Markdown** – Die zugrunde liegenden Inhalte sollen sich möglichst einfach kopieren, bearbeiten und weiterentwickeln lassen.
- <span class="content-emoji">🔎</span> **Auffindbarkeit** – Über die Anbindung an [OERSI](https://oersi.org) sollen auch Menschen meine Lehrmaterialien finden, die meinen Blog bislang nicht kennen.
- <span class="content-emoji">🖥️</span> **Präsentationsmodus** – Aus meinen Blogbeiträgen sollen sich möglichst unkompliziert Präsentationen für meine Lehrveranstaltungen ableiten lassen.

Mit GitHub und GitHub Pages bot sich dafür eine etablierte Entwicklungs- und Veröffentlichungsumgebung an. Dass ich ausgerechnet für die Veröffentlichung freier Bildungsmaterialien auf die Infrastruktur eines kommerziellen Unternehmens zurückgreife, entbehrt dabei nicht einer gewissen Ironie.

<span class="content-emoji">🌐</span> Ob ich dauerhaft dabei bleibe, weiß ich noch nicht. Wiederum inspiriert durch [FOERBICO](https://oer.community) und [Edufeed](https://edufeed.org) beschäftige ich mich derzeit mit der Frage, welche Möglichkeiten das **dezentrale Protokoll Nostr** für die Veröffentlichung und Verbreitung meiner Lehrmaterialien bietet.

Vielleicht hätte ich mir einiges an Arbeit ersparen können, wenn ich mich mit einer bestehenden technischen Lösung wie beispielsweise [LiaScript](https://liascript.github.io) zufriedengegeben hätte.

Überhaupt verdanke ich auch hier dem kollegialen Austausch einige Anregungen. Die Entwicklung meines eigenen KI-Planungsagenten wurde beispielsweise durch den Austausch mit meinem Kollegen [André Dietrich](https://liascript.github.io/authors/andre-dietrich/) über die Entwicklung des [LiaAgent](https://github.com/LiaScript/LiaAgent) inspiriert.

Aber ganz ehrlich?

**Die technische Weiterentwicklung meiner Plattform bereitet mir inzwischen ebenso viel Freude wie die Gestaltung meiner Lehre.**

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich veröffentliche meine Lehrmaterialien frei zugänglich und ohne Anmeldung. Die zugrunde liegenden Markdown-Dateien stelle ich zur Bearbeitung bereit. Mit aussagekräftigen Metadaten und der Anbindung an OERSI erleichtere ich die Suche über meinen Blog hinaus.
{{< /callout >}}

## 10 | Ich veröffentliche so, dass andere verlässlich weiterarbeiten können {#g10}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Vor der Veröffentlichung prüfe ich Inhalt, didaktische Passung und technische Funktion des Materials. Quellen, Ausgangsdateien, Version, Abhängigkeiten und bekannte Grenzen werden so dokumentiert, dass andere die OER einschätzen, anpassen und weiterentwickeln können.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Über GitHub lassen sich prinzipiell selbst kleinste Änderungen an meinen Lehrmaterialien nachvollziehen. Wer wissen möchte, wie weit eine meiner Lehrveranstaltungen didaktisch entwickelt ist, wird vermutlich wenig Freude daran haben, sich durch meine Änderungshistorie zu arbeiten.

Deshalb habe ich für meinen Blog eine eigene [Entwicklungslogik für Lehr-Lern-Einheiten](https://matthiassoell.github.io/iWIP/blog/doku/doku_tech/) entwickelt. Dabei unterscheide ich zwischen zwei Angaben.

<span class="content-emoji">🔢</span> **Die Version** gibt Auskunft über den Umfang der vorgenommenen Veränderungen. Während beispielsweise der Versionssprung von 1.0 auf 2.0 eine grundlegende didaktische Überarbeitung kennzeichnet, stehen kleinere Versionssprünge wie von 1.0 auf 1.1 für Ergänzungen, Präzisierungen oder kleinere didaktische Anpassungen.

<span class="content-emoji">🌱</span> **Der Reifegrad** beschreibt hingegen den Entwicklungsstand einer Lehr-Lern-Einheit.

<p class="grafic-title">Die vier Reifegrade im SciBlog iWIP</p>

| Reifegrad | Bedeutung |
|---|---|
| <span class="content-emoji">🟡</span> Entwurf | Die Einheit befindet sich noch im Aufbau. |
| <span class="content-emoji">🟠</span> In Erprobung | Die Einheit wird aktuell in der Lehre eingesetzt und weiterentwickelt. |
| <span class="content-emoji">🔵</span> Stabil | Die Einheit wurde mehrfach eingesetzt und ist zuverlässig nutzbar. |
| <span class="content-emoji">🟢</span> Didaktisch abgestimmt | Die Einheit ist didaktisch konsolidiert und reflektiert ausgearbeitet. |
<p class="bildquelle">Bildquelle: Eigene Darstellung nach meiner <a href="https://matthiassoell.github.io/iWIP/blog/doku/doku_tech/">Blogdokumentation</a> · Lizenz: <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener noreferrer">CC BY-SA 4.0</a></p>

Wichtig ist mir dabei, dass der Reifegrad **kein Qualitätsranking** darstellt. Eine Lehrveranstaltung, die sich gerade in der Erprobung befindet, kann durchaus hervorragend gelungen sein.

Im Blog stelle ich grundsätzlich die jeweils aktuelle Fassung zur Verfügung. Bei größeren Versionssprüngen kann ich mir perspektivisch vorstellen, auch frühere Fassungen gesondert zugänglich und zitierbar zu halten.

Bleibt die Frage, ob ich mit der Veröffentlichung meiner Lehrmaterialien zugleich die Verpflichtung eingehe, diese dauerhaft aktuell zu halten.

**Spätestens hier muss ich meine Begeisterung für OER ein wenig bremsen.**

Das würde ich vermutlich schlichtweg nicht schaffen. Ich nehme mir deshalb vor, meine Lehrmaterialien **bei jedem erneuten Einsatz zu überprüfen und zu aktualisieren**.

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich kennzeichne meine Lehrmaterialien mit einer Version und einem Reifegrad. Bei jedem erneuten Einsatz überprüfe und aktualisiere ich sie. Eine dauerhafte Aktualität sämtlicher Veröffentlichungen kann ich nicht gewährleisten.
{{< /callout >}}

## 11 | Ich lebe Offenheit als Teil verantwortungsvoller Hochschulpraxis {#g11}

{{< callout type="quote" >}}
<div style="text-align: left;">
<p><span class="content-emoji">📖</span> <strong>Der Grundsatz</strong></p>
<p>Im Rahmen meiner Rolle und Möglichkeiten entwickle ich mein Wissen zu OER, offenen Lizenzen, Formaten und Infrastrukturen weiter. Ich begründe Entscheidungen transparent und teile Erfahrungen mit anderen. In Lehrkontexten unterstütze ich Lernende und Kolleg:innen dabei, OER kompetent zu nutzen, zu bearbeiten und selbst zu erstellen.</p>
</div>
{{< /callout >}}

<span class="content-emoji">🪞</span> **Meine Reflexion**

Wenn ich mit Studierenden und Kolleg:innen über OER spreche, versuche ich, die Möglichkeiten hervorzuheben, die sich aus einer Öffnung der eigenen Lehre ergeben.

In der Forschung ist es für uns weitgehend selbstverständlich, **über Instituts- und Hochschulgrenzen hinweg** zusammenzuarbeiten, gemeinsam Forschungsprojekte zu beantragen und die Ergebnisse unserer Arbeit zu veröffentlichen.

<span class="content-emoji">💭</span> **Warum eigentlich nicht auch in der Lehre?**

Ich persönlich finde es ausgesprochen spannend zu sehen, wie Kolleg:innen an anderen Hochschulstandorten ihre Lehre gestalten. Welche Schwerpunkte setzen sie? Welche Zugänge wählen sie zu Gegenständen, mit denen auch ich mich in meiner Lehre beschäftige? Und was könnten wir möglicherweise gemeinsam entwickeln?

Gerade als Professor für Wirtschaftsdidaktik mit dem Schwerpunkt digitales Lehren und Lernen in der beruflichen Bildung sehe ich mich hier in einer besonderen Verantwortung.

Wie glaubwürdig bin ich eigentlich, wenn ich meinen Studierenden, von denen viele selbst einmal Lehrkräfte sein werden, die Vorzüge offener Bildungsmaterialien erläutere, meine eigenen Lehrmaterialien aber **ausschließlich hinter einem Login** zur Verfügung stelle?

Eine Frage, die ich mir rückblickend durchaus schon früher hätte stellen können.

{{< callout type="tipp" >}}
<span class="content-emoji">🧭</span> **Mein Grundsatz**

Ich verstehe Offenheit als Teil meines wissenschaftlichen und pädagogischen Selbstverständnisses. Ich gehe mit meiner eigenen Lehrpraxis beispielhaft voran, teile meine Erfahrungen und unterstütze Studierende und Kolleg:innen dabei, offene Bildungsmaterialien zu nutzen, weiterzuentwickeln und gemeinsam zu gestalten.
{{< /callout >}}

## Was ist eigentlich aus meiner Faszination für die Universität geworden?

Als ich mich 2004 an der Friedrich-Schiller-Universität Jena einschrieb, hätte ich vermutlich wenig mit dem Begriff Open Educational Resources anfangen können.

Die Vorstellung, dass Menschen eine Universität betreten, sich in einen Hörsaal setzen und etwas lernen können, einfach weil sie sich für einen Gegenstand interessieren, hat mich allerdings schon damals begeistert.

Daran hat sich bis heute wenig geändert.

Was sich verändert hat, ist **meine Rolle**. Heute bin ich derjenige, der vorne im Hörsaal steht. Und damit bin ich zumindest ein Stück weit auch derjenige, der darüber entscheidet, wem er seine Lehre zugänglich macht.

### Und was hat mir die Auseinandersetzung mit unserem OER-Kodex gebracht?

Zunächst einmal hat sie mir geholfen, viele meiner bisherigen Entscheidungen **bewusster wahrzunehmen, zu hinterfragen und zu begründen**.

Zwei Fragen beschäftigen mich seitdem intensiver als zuvor.

<span class="content-emoji">🗂️</span> **Was passiert mit den guten Ideen aus meinen früheren Lehrveranstaltungen?**

Wenn ich eine Lehrveranstaltung grundlegend überarbeite, bedeutet das schließlich nicht zwangsläufig, dass sämtliche bisherigen Überlegungen überholt sind. Vielleicht wäre es sinnvoll, ausgewählte ältere Fassungen **in einem Archiv** zugänglich zu halten. Auch die Entwicklung einer Lehrveranstaltung könnte für andere Lehrende durchaus interessant sein.

<span class="content-emoji">🌐</span> **Und was passiert mit meinem Blog, wenn es die Plattform, auf der ich ihn veröffentliche, irgendwann nicht mehr gibt?**

Unter diesem Gesichtspunkt hat das gute alte gedruckte Buch einen bemerkenswerten Vorteil. Einmal gedruckt und **auf zahlreiche Bibliotheken verteilt**, bestehen recht gute Chancen, dass das darin enthaltene Wissen auch noch Jahrzehnte später zugänglich ist.

Bei einem Blog, den ich ausschließlich bei einem einzelnen Anbieter veröffentliche, bin ich mir da weniger sicher.

Vielleicht liegt gerade darin eine der nächsten Herausforderungen für die Weiterentwicklung meines Blogs. Mit dem dezentralen Protokoll Nostr möchte ich mich jedenfalls intensiver auseinandersetzen.

Denn was nützt mir der freie Zugang zu Bildungsmaterialien, wenn es irgendwann nichts mehr gibt, worauf ich zugreifen kann?

### Mein persönlicher OER-Kodex

Ob ich meine elf persönlichen Grundsätze in einigen Jahren noch genauso formulieren würde? Vermutlich nicht. Vielleicht sollte ich auch meinen persönlichen OER-Kodex mit einer Versionsnummer und einem Reifegrad versehen.

**Version 1.0 – <span class="content-emoji">🟠</span> In Erprobung.**

Was allerdings bleiben dürfte, ist meine Überzeugung, dass **Bildung möglichst vielen Menschen offenstehen sollte**.

Und wenn Du gerade diesen Beitrag liest, ohne an der Universität Rostock eingeschrieben zu sein, dann freue ich mich, dass Du gewissermaßen in meinem Hörsaal Platz genommen hast.

---

<section class="document-card" id="kurzfassung">
<header>
<strong><span class="content-emoji">🧭</span> Mein persönlicher OER-Kodex</strong><br>
Matthias Söll · <time datetime="2026-12-14">14.12.2026</time>
</header>

Diese Kurzfassung kannst Du als Ausgangspunkt für Deinen eigenen Kodex nutzen. Welche Grundsätze würdest Du übernehmen, welche ändern und welche bewusst weglassen?

1. **Offenheit von Beginn an.** Ich recherchiere bereits bei der Lehrplanung nach OER. Bei vergleichbarer fachlicher und didaktischer Eignung bevorzuge ich offen lizenzierte Materialien und frei zugängliche Literatur. Eigene Materialien plane ich so, dass ich sie möglichst offen veröffentlichen kann.
2. **Institutionelle Rahmenbedingungen.** Ich prüfe, welche Vorgaben und Angebote meiner Universität für meine offene Lehre relevant sind. Wo mir geeignete Werkzeuge fehlen, suche ich nach Alternativen. Im Rahmen meiner Möglichkeiten gestalte ich die Bedingungen für offene Bildung an meiner Universität mit.
3. **Rechtliche Vorgaben und ethische Folgen.** Ich prüfe vor der Veröffentlichung, welche Rechte und Lizenzen für meine Materialien gelten und welche Folgen die Veröffentlichung für andere haben kann. Bei Beiträgen von Studierenden achte ich besonders darauf, dass sie sich ohne Nachteile gegen eine Veröffentlichung entscheiden können.
4. **Zugänglichkeit, Inklusion und Diskriminierungssensibilität.** Ich gestalte meine Lehrmaterialien möglichst barrierearm. Ich verfolge gesellschaftliche Debatten und prüfe meine Sprache, Beispiele und Abbildungen immer wieder darauf, welche Perspektiven fehlen und welche Darstellungen Menschen ausgrenzen könnten.
5. **Lizenzen und Freigaben.** Ich veröffentliche meine eigenen Lehrmaterialien grundsätzlich unter CC BY-SA 4.0. Damit ermögliche ich auch die kommerzielle Nutzung und halte veröffentlichte Bearbeitungen für die weitere Nachnutzung offen. Abweichende Bedingungen für einzelne Bestandteile kennzeichne ich gesondert.
6. **Dokumentation von Herkunft, Rechten und Bearbeitungen.** Ich orientiere mich bei der Nachnutzung an der TULLU-Regel und kennzeichne Bearbeitungen. Für meine eigenen Veröffentlichungen stelle ich Metadaten, Lizenzhinweise und Zitiervorschläge bereit. Ich mache sichtbar, wofür und in welchem Umfang ich generative KI einsetze.
7. **Beiträge, Rollen und Verantwortlichkeiten.** Ich vereinbare mit meinen Kolleg:innen, wie wir unsere Beiträge kenntlich machen und wer die Veröffentlichung und Pflege übernimmt. Neben gemeinsamer Autor:innenschaft würdige ich auch wesentliche Ideen, Vorarbeiten und Anregungen.
8. **Würdigung von OER als Lehr-, Entwicklungs- und Transferleistung.** Ich würdige die Entwicklung und Veröffentlichung von OER als eigenständige wissenschaftsbezogene Lehr-, Entwicklungs- und Transferleistung. Ich setze mich für eine stärkere Berücksichtigung dieser Leistungen in wissenschaftlichen Karrierewegen ein und berücksichtige zugleich die individuellen Qualifikationsziele und Rahmenbedingungen von Nachwuchswissenschaftler:innen.
9. **Offene Veröffentlichung, Auffindbarkeit und Nachnutzung.** Ich veröffentliche meine Lehrmaterialien frei zugänglich und ohne Anmeldung. Die zugrunde liegenden Markdown-Dateien stelle ich zur Bearbeitung bereit. Mit aussagekräftigen Metadaten und der Anbindung an OERSI erleichtere ich die Suche über meinen Blog hinaus.
10. **Verlässliche Weiterarbeit mit OER.** Ich kennzeichne meine Lehrmaterialien mit einer Version und einem Reifegrad. Bei jedem erneuten Einsatz überprüfe und aktualisiere ich sie. Eine dauerhafte Aktualität sämtlicher Veröffentlichungen kann ich nicht gewährleisten.
11. **Offenheit in der Hochschulpraxis.** Ich verstehe Offenheit als Teil meines wissenschaftlichen und pädagogischen Selbstverständnisses. Ich gehe mit meiner eigenen Lehrpraxis beispielhaft voran, teile meine Erfahrungen und unterstütze Studierende und Kolleg:innen dabei, offene Bildungsmaterialien zu nutzen, weiterzuentwickeln und gemeinsam zu gestalten.

Nach dem OER-Kodex von Buschler et al. (2026, DOI laut Manuskript 10.18453/rosdok_id00005939), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), für meine Lehrpraxis angepasst.

</section>
