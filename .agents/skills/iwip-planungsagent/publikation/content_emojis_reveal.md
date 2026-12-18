# CONTENT-EMOJIS IN REVEAL-PRÄSENTATIONEN

## Aufgabe
Bitte zeichne in Reveal-Präsentationen des SciBlog iWIP gezielt Inhalts-Emojis mit
`<span class="content-emoji">…</span>`
aus, damit sie über den bestehenden Emoji-Toggle (😄 / ⚪) ein- und ausgeblendet werden können.

## Bearbeitungsbereich
Bearbeite ausschließlich die temporäre Kopie nach CHECK.
Erhalte vorhandene Auszeichnungen. Umschließe nur bisher unmarkierte
Inhalts-Emojis einmal, ohne Verschachtelung. Schütze auch Code,
URLs, IDs und technische Syntax bytegenau. Vergleiche den Diff mit dem
Stand unmittelbar vor diesem Schritt. Eine Wiederholung an einer Kopie
muss bytegleich bleiben. Bei Unklarheit oder Abweichung stoppen.

## Front Matter zusätzlich prüfen
Bitte in den Feldern `emojis` und `veranstaltungstyp` enthaltene Emojis mit
`<span class="content-emoji">…</span>`
auszeichnen.

### Beispiel
```yaml
emojis: '<span class="content-emoji">🎓</span> <span class="content-emoji">🏛️</span> <span class="content-emoji">⚖️</span>'
veranstaltungstyp: '<span class="content-emoji">🎓</span> Vorlesung'
```

## Inhaltsbereich
Die Bearbeitung des Markdown-Textes beginnt nach dem Titel-Shortcode
und dem folgenden Folientrenner. Die beiden angegebenen Frontmatter-Felder
werden getrennt bearbeitet. Ein optionales `todos`-Feld ist fuer die
Bereichsgrenze unerheblich.

```markdown
---

{{< titleSlide >}}

---
```

## Nicht verändern
- andere Front-Matter-Felder
- `{{< titleSlide >}}`
- Toolbar-Icons (📥, 📄, 😄, ⚪, QR)
- Fußzeile, Bilder, Shortcodes

## Sonderregel: Nummerierungs-Emojis
`1️⃣ 2️⃣ 3️⃣ ... 🔟` durch `1. 2. 3. ...` ersetzen.

## Qualitätssicherung
- vor Bearbeitung genau einen Titel-Shortcode mit folgendem Trenner bestätigen, sonst blockieren
- am Ziel prüfen, dass auch Emojis aus `emojis:` und `veranstaltungstyp:` ausgeblendet werden
- keinen Build starten; der einzige abschliessende Build gehoert `REVEAL FINAL`
