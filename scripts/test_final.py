"""Synthetic FINAL cases. Only the optional integration run needs Hugo modules."""

import os
import shutil
import subprocess
import unittest
from argparse import Namespace
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import check_final as final
from final_changes import ANCHOR, META, SPAN, TITLE, blog_parts, check_tokens
from final_metadata import metadata

ROOT = Path(__file__).resolve().parents[1]
BLOG = Path("content/blog/qa/fall/index.md")
SLIDES = Path("content/praesentation/qa/fall/_index.md")
BASE = "/iWIP/blog/qa/fall/"
COMMON = """---
title: Test
author: "Ada Beispiel; Ben Beispiel"
date: 2025-01-01
lastmod: 2025-01-02
draft: true
tags: [Markt]
categories: [Lehre]
description: Studierende analysieren den Markt. Sie prüfen ihre Entscheidung.
summary: Die Fallanalyse zeigt Preiswirkungen.
"""
REVEAL = COMMON + f"""title_reveal: Markt
emojis: '🎯'
veranstaltungstyp: '🎯 Seminar'
veranstaltung: Mikroökonomie
blog: {BASE}
aliases: [/praesentation/qa/fall/]
outputs: [Reveal]
reveal_hugo: {{theme: simple, slide_number: true, hash: true}}
pdf_export: true
pdf_filename: fall.pdf
---

{TITLE}

---

## Markt

🎯 Vergleichen Sie die Preise.

---

{{{{< endSlide >}}}}
"""
OER = """permalink: /blog/qa/fall/
oer:
  is_oer: true
  kind: lesson
  creators:
    - type: Person
      name: Ada Beispiel
      given_name: Ada
      family_name: Beispiel
      affiliation: {name: Universität Rostock, id: uni, url: 'https://example.org/', type: Organization}
      url: https://example.org/
      orcid: https://example.org/id
  publisher: {name: SciBlog iWIP, url: 'https://example.org/'}
  license: {label: CC BY-SA 4.0, url: 'https://creativecommons.org/licenses/by-sa/4.0/'}
  image: https://example.org/img.png
  version: "1.0"
  status: pilot
  in_language: [de]
  learning_resource_type: [{id: text, name: Text}]
  educational_level: [{id: uni, name: Bachelor}]
  audience: [Studierende]
  keywords: [Markt, Preis, Handel, Vergleich, Fallanalyse]
  time_required: PT10M
  about:
    - {id: 'https://w3id.org/kim/hochschulfaechersystematik/n270', name: Berufs- und Wirtschaftspaedagogik}
    - {id: 'https://w3id.org/kim/hochschulfaechersystematik/n181', name: Wirtschaftspaedagogik}
    - {id: 'https://w3id.org/kim/hochschulfaechersystematik/n33', name: Erziehungswissenschaften}
"""
BODY = f"""---
<div class="top-toggle"><button title="Kopie">📑</button></div>

{META}

🎯 [Quelle](#literatur)

{ANCHOR}

## Literatur und Quellen

Beispiel
"""
ARTICLE = COMMON + OER + BODY


def prepare(repo, target, draft, base=None):
    dest = repo / target
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(draft)
    candidate = repo / "candidate.md"
    candidate.write_text(draft.replace("draft: true", "draft: false").replace("🎯", SPAN + "🎯</span>"))
    before = None
    if target == BLOG:
        before = repo / "literature.md"
        before.write_text(draft)
    sha = final.digest(dest.read_bytes())
    return Namespace(target=target, base_blog=base, candidate=candidate, before_emoji=before,
                     no_literature=False, apply=[sha, sha, final.digest(candidate.read_bytes())])


class FinalTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name).resolve()
        self.args = prepare(self.repo, BLOG, ARTICLE)
        self.dest = self.repo / BLOG

    def revision(self):
        self.work = self.repo / "iwip_planungsagent/publikation" / BLOG
        self.work.parent.mkdir(parents=True)
        self.work.write_bytes(self.dest.read_bytes())
        self.dest.write_text("---\ndraft: false\n---\nPublished")
        self.base = self.work.with_name("index.md.base.sha256")
        self.args.apply[0] = final.digest(self.dest.read_bytes())
        self.base.write_text(self.args.apply[0])

    def test_metadata(self):
        metadata(ARTICLE.replace("is_oer: true", "is_oer: false").replace(
            "permalink: /blog/qa/fall/", "").encode(), "blog", True)
        for key, value in [("author:", "authors:"), ("draft: true", 'draft: "true"'),
                           ("Preis, ", ""), ("Preis,", "<Schlagwort 2>,"),
                           ("n33", "n34"), ("[de]", "de"), ("Die Fallanalyse zeigt Preiswirkungen.", "x"*161),
                           ("title:", "title: X\ntitle:"), ("title:", "title: TODO\nextra:")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                metadata(ARTICLE.replace(key, value).encode(), "blog", True)
        for extra in ("oer: {}", "image: x", "authors: [Ada]", 'pdf_export: "true"'):
            with self.assertRaises(ValueError):
                metadata(REVEAL.replace("pdf_export: true", extra if extra.startswith("pdf_export") else extra + "\npdf_export: true").encode(),
                         "reveal", True)

    def test_boundaries(self):
        report = BODY.split("🎯")[0] + "Bericht"
        blog_parts(report[3:], True)
        for body in (BODY.replace(META, ""), BODY + META, BODY + ANCHOR,
                     BODY.replace(ANCHOR, ""), BODY.replace(ANCHOR, ANCHOR+"Text")):
            with self.assertRaises(ValueError):
                blog_parts(body[3:], False)
        with self.assertRaises(ValueError):
            blog_parts(report[3:]+"[Link](#literatur)", True)
        marked = SPAN + "🎯</span>"
        check_tokens("1️⃣ 🎯", "1. " + marked)
        check_tokens(marked, marked)
        for source in ("{{< icon 🎯 >}}", "![🎯](x)", "[x](🎯)", "`🎯`"):
            with self.assertRaises(ValueError):
                check_tokens(source, source.replace("🎯", marked))

    def literature_edit(self, draft, old, new):
        args = prepare(self.repo, BLOG, draft)
        for path in (args.before_emoji, args.candidate):
            path.write_text(path.read_text().replace(old, new))
        args.apply[2] = final.digest(args.candidate.read_bytes())
        return args

    def test_original_content(self):
        for old, new in (("[Quelle]", "Fremder Absatz.\n\n[Quelle]"),
                         ("[Quelle](#literatur)", ""), ("Quelle]", "Andere]"), ("\n\nBeispiel\n", "\n\nFremder Absatz.\n"),
                         ("Literatur und Quellen", "Literatur und Fremdtext")):
            args = self.literature_edit(ARTICLE, old, new)
            with self.subTest(new=new), patch.object(final, "check_candidate") as build:
                with self.assertRaises(ValueError):
                    final.publish(self.repo, args)
                build.assert_not_called()
                self.assertEqual(self.dest.read_bytes(), ARTICLE.encode())

    def test_literal_link_in_code(self):
        draft = ARTICLE.replace("[Quelle](#literatur)", "`[Quelle](#literatur)`")
        args = self.literature_edit(draft, "#literatur", "#anders")
        with patch.object(final, "check_candidate") as build, self.assertRaises(ValueError):
            final.publish(self.repo, args)
        build.assert_not_called()
        self.assertEqual(self.dest.read_text(), draft)

    def test_omission_protects_text(self):
        report = ARTICLE.split("🎯")[0].replace("is_oer: true", "is_oer: false") + "Bericht"
        args = self.literature_edit(report, "Bericht", "Ersatz")
        args.no_literature = True
        with self.assertRaises(ValueError):
            final.publish(self.repo, args)
        self.assertEqual(self.dest.read_text(), report)

    def test_formal_literature(self):
        legacy = '<a name="literatur"></a>'
        for old, new in (("Quelle", "[Quelle](#literatur)"),
                         ("[Quelle](#literatur", "[Quelle](#literatur)"),
                         ("[A; B](#literatur)", "[A](#literatur); [B](#literatur)"),
                         ("[Quelle](https://example.org/a)", "[Quelle](https://example.org/b)")):
            draft = ARTICLE.replace("[Quelle](#literatur)", old).replace(ANCHOR, legacy)
            args = self.literature_edit(draft, old + "\n\n" + legacy + "\n\n## Literatur und Quellen\n\nBeispiel",
                                        new + "\n\n" + ANCHOR + "\n\n## Literatur und Quellen\n\n*Beispiel*")
            with self.subTest(old=old), patch.object(final, "check_candidate", return_value="url"):
                final.publish(self.repo, args)
                self.assertIn(new, self.dest.read_text())

    def test_integrity(self):
        with patch.object(final, "check_candidate") as build:
            self.args.apply[1] = "stale"
            with self.assertRaises(ValueError):
                final.publish(self.repo, self.args)
            for before, after in (("📑", "X"), ("Beispiel\n", "Quelle\n"), ("🎯", "Text"),
                                  ("🎯", SPAN+"🎯</span>"), ("Markt", "Test")):
                args = prepare(self.repo, BLOG, ARTICLE)
                args.candidate.write_text(args.candidate.read_text().replace(before, after))
                args.apply[2] = final.digest(args.candidate.read_bytes())
                with self.subTest(before=before), self.assertRaises(ValueError):
                    final.publish(self.repo, args)
            build.assert_not_called()
            self.assertEqual(self.dest.read_text(), ARTICLE)

    def test_omission(self):
        report = ARTICLE.split("🎯")[0].replace("is_oer: true", "is_oer: false") + "Bericht"
        args = prepare(self.repo, BLOG, report)
        with patch.object(final, "check_candidate", return_value="url"):
            with self.assertRaises(ValueError):
                final.publish(self.repo, args)
            args.no_literature = True
            final.publish(self.repo, args)
            self.assertEqual(self.dest.read_bytes(), args.candidate.read_bytes())

    def test_published_retry(self):
        self.revision()
        original = self.dest.read_bytes()
        with patch.object(final, "check_candidate", return_value="url") as build:
            self.base.write_text("bad")
            with self.assertRaises(ValueError):
                final.publish(self.repo, self.args)
            build.assert_not_called()
            self.base.write_text(self.args.apply[0])
            with patch.object(os, "replace", side_effect=OSError):
                with self.assertRaises(OSError):
                    final.publish(self.repo, self.args)
            self.assertEqual(self.dest.read_bytes(), original)
            self.assertTrue(self.work.exists())
            final.publish(self.repo, self.args)
            self.assertFalse(self.work.exists() or self.base.exists())
            self.assertEqual(self.dest.read_bytes(), self.args.candidate.read_bytes())

    def test_stale(self):
        self.revision()
        for path in (self.dest, self.base, self.work, self.args.candidate, self.args.before_emoji):
            old = path.read_bytes()
            with patch.object(final, "check_candidate", side_effect=lambda *a: path.write_bytes(b"edit")):
                with self.assertRaises(ValueError):
                    final.publish(self.repo, self.args)
            self.assertEqual(path.read_bytes(), b"edit")
            path.write_bytes(old)
            self.assertTrue(self.work.exists())

    def test_reveal(self):
        self.dest.write_bytes(self.args.candidate.read_bytes())
        args = prepare(self.repo, SLIDES, REVEAL)
        with self.assertRaises(ValueError):
            final.publish(self.repo, args)
        args.base_blog = (str(BLOG), final.digest(self.dest.read_bytes()))
        with patch.object(final, "check_candidate", side_effect=lambda *a: self.dest.write_text("revision")):
            with self.assertRaises(ValueError):
                final.publish(self.repo, args)
        self.assertEqual((self.repo / SLIDES).read_text(), REVEAL)
        with self.assertRaises(ValueError):
            final.publish(self.repo, args)

    @unittest.skipUnless(os.getenv("IWIP_TEST_HUGO") == "1", "opt-in Hugo integration")
    def test_hugo(self):
        for name in final.BUILD_DIRS:
            if name != "content" and (ROOT / name).is_dir():
                shutil.copytree(ROOT / name, self.repo / name)
        for name in final.BUILD_FILES:
            shutil.copy2(ROOT / name, self.repo)
        for bad in ("[Quelle](#fehlt)", "{{< nonexistent >}}"):
            args = prepare(self.repo, BLOG, ARTICLE.replace("[Quelle](#literatur)", bad))
            with self.assertRaises((ValueError, subprocess.CalledProcessError, OSError)):
                final.publish(self.repo, args)
            self.assertIn("draft: true", self.dest.read_text())
        args = prepare(self.repo, BLOG, ARTICLE)
        final.publish(self.repo, args)
        self.assertEqual(self.dest.read_bytes(), args.candidate.read_bytes())
        base = (str(BLOG), final.digest(self.dest.read_bytes()))
        slides = prepare(self.repo, SLIDES, REVEAL, base)
        final.publish(self.repo, slides)
        self.assertEqual((self.repo / SLIDES).read_bytes(), slides.candidate.read_bytes())
        self.assertEqual(final.digest(self.dest.read_bytes()), base[1])
        self.assertFalse((self.repo / "public").exists())


if __name__ == "__main__":
    unittest.main()
