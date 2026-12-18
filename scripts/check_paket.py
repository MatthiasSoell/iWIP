"""Prüft Skill-Metadaten und lokale Dateiverweise ohne Modellaufruf."""

import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


def check_frontmatter(entry, package_name):
    frontmatter = re.match(r"\A---\n(.+?)\n---\n\s*\S", entry, re.DOTALL)
    if not frontmatter:
        raise ValueError("SKILL.md braucht YAML-Frontmatter und einen Inhalt.")

    # Ruby/Psych ist im Repository bereits für die OERSI-Metadaten im Einsatz.
    result = subprocess.run(
        [
            "ruby", "-ryaml", "-rjson", "-e",
            "source = STDIN.read; node = YAML.parse(source).root; "
            "abort 'Expected YAML mapping' unless node.is_a?(Psych::Nodes::Mapping); "
            "keys = node.children.each_slice(2).map { |key, _| key.value }; "
            "abort 'Duplicate YAML keys' unless keys.uniq == keys; "
            "puts JSON.generate(YAML.safe_load(source))",
        ],
        input=frontmatter[1], text=True, capture_output=True, check=True,
    )
    fields = json.loads(result.stdout)
    name = fields.get("name")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Ungültiger Skill-Name im Frontmatter.")
    if len(name) > 64 or name != package_name:
        raise ValueError("Der Skill-Name muss zum Paketordner passen und darf höchstens 64 Zeichen haben.")
    description = fields.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("Die Skill-Beschreibung muss ein Text mit 1 bis 1024 Zeichen sein.")


def check_target(root, name, document, directory_allowed=False):
    target = (root / name).resolve()
    if not target.is_relative_to(root) or not (
        target.is_file() or (directory_allowed and target.is_dir())
    ):
        raise ValueError(f"{document}: fehlendes oder ungültiges Ziel {name}")


def check_sources(package):
    references = package / "references"
    dqm = (references / "didaktisches_qualitaetsmodell.md").read_text(encoding="utf-8")
    index = (references / "blog_literaturbasis.md").read_text(encoding="utf-8")
    entries = dqm.partition("\n## Literatur\n")[2].strip().split("\n\n")
    keys = []
    for entry in entries:
        match = re.match(r"(.+?) \((\d{4})\)\. \S", entry)
        if not match:
            raise ValueError(f"Unvollständiger DQM-Beleg: {entry[:60]}")
        authors, year = match.groups()
        # Körperschaften, Einzelautor, Zweierteam oder Kurzform mit et al.
        names = re.findall(r"(?:^|, (?:& )?)([^,]+), [A-Z]\.", authors)
        if not names:
            label = authors.rstrip(".")
        elif len(names) > 2:
            label = names[0] + " et al."
        else:
            label = " & ".join(names)
        keys.append(f"{label} ({year})")
    curated = re.findall(r"^### (.+)$", index.partition("\n## 5.")[0], re.MULTILINE)
    if not curated or len(set(keys)) != len(keys) or sorted(keys) != sorted(curated):
        raise ValueError(f"Quellenkennungen doppelt oder abweichend: {set(keys) ^ set(curated)}")


def check_package(package, repository=None):
    entry = (package / "SKILL.md").read_text(encoding="utf-8")
    check_frontmatter(entry, package.name)
    plan = "core/plan_core.md"
    if f"`{plan}`" not in entry:
        raise ValueError("Der SKILL-Einstieg muss PLAN laden.")
    for filename in ["README.md", "LICENSE.md", plan, "scripts/write_journal.py"]:
        check_target(package, filename, package / "SKILL.md")

    routing = (package / plan).read_text(encoding="utf-8")
    cores = re.findall(r"^- `(core/[^/\n`]+\.md)`$", routing, re.MULTILINE)
    if sorted(cores) != ["core/didaktisches_qualitaetsmodell_core.md", "core/kdm_core.md"]:
        raise ValueError("PLAN muss für den Dialog KDM und DQM einzeln laden.")
    for component in ("tasks/journal.md", "tasks/uebergabe.md",
                      "tasks/external_handoff.md", "publikation/ablauf.md"):
        if f"`{component}`" not in routing:
            raise ValueError(f"Fehlender Ladeweg in PLAN: {component}")
    workflow = (package / "publikation/ablauf.md").read_text(encoding="utf-8")
    for component in ("publikation/check.md", "publikation/templates/blog_template.md",
                      "publikation/templates/reveal_template.md", "project_governance/content_emoji_policy.md"):
        if f"`{component}`" not in workflow:
            raise ValueError(f"Fehlender Ladeweg im Ablauf: {component}")
    for kind in ("blog", "reveal"):
        branch = re.search(rf"(?m)^[-*] {kind.upper()} FINAL\b.*(?:\n[ \t]+.*)*", workflow)
        required = [f"publikation/check_{kind}.md", f"publikation/content_emojis_{kind}.md"]
        if kind == "blog":
            required.extend(["publikation/literatur.md", "references/didaktisches_qualitaetsmodell.md"])
        for component in required:
            if not branch or f"`{component}`" not in branch[0]:
                raise ValueError(f"Fehlender Ladeweg für {kind} FINAL: {component}")
    if repository is not None:
        check_target(repository, "scripts/check_final.py", package / "SKILL.md")

    for document in package.rglob("*.md"):
        contents = document.read_text(encoding="utf-8")
        for name in re.findall(r"`([^ `\n<>]+/[^ `\n<>]+\.md)`", contents):
            if name.startswith(("content/", "project_governance/")):
                if repository is not None:
                    check_target(repository, name, document)
            else:
                check_target(package, name, document)

        for link in re.findall(r"\]\(([^)\s]+)\)", contents):
            uri = urlsplit(link)
            if uri.path and not uri.scheme and not uri.netloc:
                path = (document.parent / unquote(uri.path)).relative_to(package)
                check_target(package, path, document, directory_allowed=True)

    check_sources(package)


if __name__ == "__main__":
    repo = Path(__file__).resolve().parents[1]
    try:
        if len(sys.argv) == 1:
            check_package(repo / ".agents/skills/iwip-planungsagent", repo)
        elif len(sys.argv) == 2:
            check_package(Path(sys.argv[1]).resolve())
        else:
            sys.exit("Aufruf: check_paket.py [entpackter Skill-Ordner]")
    except subprocess.CalledProcessError as error:
        sys.exit(f"Ungültiges Skill-Frontmatter: {error.stderr.strip()}")
    except (OSError, ValueError) as error:
        sys.exit(str(error))
    print("Skill-Frontmatter, Paket und Dateiverweise geprüft.")
