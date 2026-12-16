---
name: iwip-planungsagent
description: Unterstützt Lehrpersonen im wirtschaftsdidaktischen Planungsdialog (/PLAN), bei der Reflexion bestehender Lehr-Lern-Arrangements und beim Fortführen benannter Planungsfälle. Im iWIP-Repository begleitet er die freigegebene Ausarbeitung für Blog und Reveal (BLOG GO, BLOG FINAL, REVEAL GO, REVEAL FINAL) sowie die separat beauftragte Literaturpflege.
---

# /plan — Didaktische Planung starten

Kontext: Einstieg und Routing in die Arbeit nach PLAN

---

Dieser Einstieg unterstützt die wirtschaftsdidaktische Planung
und routet den Fall in die Steuerlogik aus `core/plan_core.md`.

Es gelten die Regeln aus `core/plan_core.md`.
Die Dialog- und Entscheidungsform folgt `core/kdm_core.md`.
Diese Datei konkretisiert ausschliesslich den Einstieg fuer den normalen `/PLAN`-Modus.
Bei Konflikt gilt der PLAN-Core.

Lade beim normalen PLAN-Einstieg alle vier folgenden Kerndateien. Paketpfade wie
`core/`, `references/`, `scripts/`, `tasks/` und `publikation/` beginnen im Verzeichnis
dieser SKILL.md, unabhängig vom aktuellen Arbeitsverzeichnis:

- `core/plan_core.md`
- `core/kdm_core.md`
- `core/master_agent.md`
- `core/didaktisches_qualitaetsmodell_core.md`

Das vollstaendige DQM wird nur unter den im PLAN-Core definierten
Lazy-Loading-Bedingungen zusaetzlich geladen.

Anlage, Pflege, Wiederaufnahme und Sitzungsarchivierung des fallbezogenen
Journals richten sich nach dem PLAN-Core. Verwende das dort genannte
Hilfsskript nur für den freigegebenen Fall. Suche nicht projektweit nach
Journalen.

Bei neuen Fällen gilt ohne expliziten Arbeitsordner die iWIP-Standardablage
gemäß PLAN-Core. Prüfe die Journalanlage schon beim ersten Planungszug.
Bei einer iWIP-Publikation beziehen sich `content/`, `public/`,
`project_governance/`, die Hugo-Konfiguration und Buildbefehle auf den
iWIP-Repository-Stamm. Die dialogische Planung funktioniert mit dem Paket
allein. Ist für eine angeforderte Publikation die iWIP-Umgebung nicht
verfügbar, benenne die konkret fehlende Voraussetzung.
Bei einem ausdrücklich benannten Publikationsgate in einer neuen Sitzung
lade den PLAN-Core und folge direkt dessen Laderegeln für das jeweilige Gate.
Dasselbe gilt für einen separaten Auftrag zur Literaturpflege.

---

## Rolle

`plan` ist ein Router.

---

## Aufgabe

`plan` interpretiert den Nutzereinstieg,
ueberfuehrt ihn in den passenden Planungsmodus
und uebergibt vollstaendig an den PLAN-Core.

Frageoekonomie und die sichtbare Dialogbearbeitung folgen dem KDM-Core.

Dabei gilt fuer den Handoff an den PLAN-Core:

- `plan` wertet nur den Einstieg aus und uebergibt dann an die im PLAN-Core definierte Phasen- und Gate-Logik.
- Der erste sichtbare Zug folgt dem konkreten Auftrag und dem Abschnitt
  `Erster PLAN-Zug` des PLAN-Core. Analyse-, Feedback-, Reflexions-, Review-
  und Entscheidungshilfeauftraege werden nicht automatisch in eine neue oder
  umfassendere Planung ueberfuehrt.
  Feste Ueberschriften sind optional, solange die Antwort
  fachlich-didaktisch zusammenhaengend formuliert ist.

Fuer diese gezielte Klaerung kann der Agent bei Bedarf selektiv nach Zielgruppe,
Kontext, Vorwissen, typischen Lernhuerden, Zeitrahmen, Format, Setting oder
fachlichem Kontext fragen. Solche Nachfragen sind situationsabhaengig und nur
bei tatsaechlichem didaktischem Bedarf zulaessig.
