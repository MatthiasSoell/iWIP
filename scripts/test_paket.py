"""Remove individual loading paths from disposable, standalone packages."""

import shutil
import tempfile
import unittest
from pathlib import Path

from check_paket import check_package

PACKAGE = Path(__file__).resolve().parents[1] / ".agents/skills/iwip-planungsagent"


class PackageTests(unittest.TestCase):
    def test_missing_routes(self):
        with tempfile.TemporaryDirectory() as folder:
            package = shutil.copytree(PACKAGE, Path(folder).resolve() / PACKAGE.name)
            check_package(package)
            targets = ["publikation/" + name + ".md" for name in (
                "ablauf", "check", "check_blog", "check_reveal",
                "templates/blog_template", "templates/reveal_template",
                "content_emojis_blog", "content_emojis_reveal", "literatur")]
            targets.extend(["project_governance/content_emoji_policy.md",
                            "references/didaktisches_qualitaetsmodell.md"])
            for target in targets:
                source = package / ("core/plan_core.md" if target.endswith("/ablauf.md") else "publikation/ablauf.md")
                original = source.read_text()
                with self.subTest(target=target):
                    source.write_text(original.replace(f"`{target}`", "Kurzprüfung", 1))
                    try:
                        with self.assertRaisesRegex(ValueError, target):
                            check_package(package)
                    finally:
                        source.write_text(original)


if __name__ == "__main__":
    unittest.main()
