"""Build and check one prepared iWIP publication candidate in isolation."""

import argparse
import csv
import fcntl
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory
from urllib.parse import urlsplit

from check_navigation import built_target, check_links, configured_site_url, read_navigation
from export_reveal_pdfs import check_pdf_download, discover_exports
from final_metadata import metadata, require, parse
from final_changes import check_changes


BUILD_DIRS = ("archetypes", "assets", "config", "content", "data", "i18n", "layouts", "static", "themes", "_vendor")
BUILD_FILES = ("config.toml", "go.mod", "go.sum")


def copy_build_sources(repo, source):
    for name in BUILD_DIRS:
        if (repo / name).is_dir():
            shutil.copytree(
                repo / name, source / name,
                ignore=shutil.ignore_patterns("planning_journal.md", "planning_state.md", "journal_history"),
            )
    for name in BUILD_FILES:
        if (repo / name).is_file():
            shutil.copy2(repo / name, source / name)


def artifact_type(path):
    if ".." not in path.parts and len(path.parts) >= 4:
        if path.parts[:2] == ("content", "blog") and path.name == "index.md":
            return "blog"
        if path.parts[:2] == ("content", "praesentation") and path.name == "_index.md":
            return "reveal"
    raise ValueError(f"Expected a repository-relative blog index.md or Reveal _index.md: {path}")


def publication_url(source, target):
    # Let Hugo resolve slugs and route overrides without rendering the site.
    listing = subprocess.run(
        ["hugo", "list", "all"], cwd=source, check=True, capture_output=True, text=True,
    )
    for row in csv.DictReader(listing.stdout.splitlines()):
        if row["path"] == target.as_posix() and row["draft"] == "false":
            return row["permalink"]
    raise ValueError(f"Candidate missing from Hugo's published routes: {target}")


def check_candidate(repo, target, candidate, base_blog):
    kind = artifact_type(target)
    if (kind == "reveal") != (base_blog is not None):
        raise ValueError("Pass --base-blog PATH SHA256 for Reveal candidates only")

    frontmatter, _, _ = metadata(candidate, kind, False)
    with TemporaryDirectory(prefix="iwip-final-") as temporary:
        workspace = Path(temporary).resolve()
        source = workspace / "source"
        output = workspace / "public"
        source.mkdir()
        copy_build_sources(repo, source)

        if base_blog:
            blog_path, approved_hash = base_blog
            blog = Path(blog_path)
            if artifact_type(blog) != "blog":
                raise ValueError(f"Expected the approved blog source: {blog}")
            if hashlib.sha256((source / blog).read_bytes()).hexdigest() != approved_hash:
                raise ValueError(f"Staged blog differs from the approved version: {blog}")

        staged = source / target
        staged.parent.mkdir(parents=True, exist_ok=True)
        staged.write_bytes(candidate)
        site_url = configured_site_url(source).rstrip("/") + "/"
        site = urlsplit(site_url)
        page_url = publication_url(source, target)
        built = built_target(output, site, site_url, page_url, button=True)
        page_path = urlsplit(page_url).path
        html = built / "index.html" if page_path.endswith("/") else built
        subprocess.run(["hugo", "--minify", "--destination", str(output)], cwd=source, check=True)

        navigation = read_navigation(html, content_class="slides" if kind == "reveal" else "post-content")
        if not navigation.content_found:
            raise ValueError(f"Expected rendered {kind} content at {page_url}")

        if kind == "blog" and frontmatter["oer"]["is_oer"]:
            require("md-oer-meta" in navigation.ids, "rendered OER block")
            expected_permalink = page_path[len(site.path.rstrip("/")):]
            if navigation.canonical != page_url or frontmatter.get("permalink") != expected_permalink:
                raise ValueError(f"OER permalink must match the built canonical route: {expected_permalink}")

        pending_pdf = None
        if kind == "reveal":
            approved = publication_url(source, blog)
            require(frontmatter["blog"] in (approved, urlsplit(approved).path), "approved blog URL")
            for alias in frontmatter["aliases"]:
                alias_html = output / alias.lstrip("/") / "index.html"
                require(alias_html.is_file() and (alias_html == html or page_url in alias_html.read_text()),
                        "built Reveal alias")
            exports = discover_exports(source, site_url, output, target)
            if not exports:
                raise ValueError(f"No PDF export configured for {target}")
            spec = exports[0]
            if spec.pdf_output.parent / "index.html" != html:
                raise ValueError(f"PDF must be published next to the Reveal HTML: {page_url}")
            check_pdf_download(spec, output, site_url)
            pending_pdf = spec.pdf_output.resolve()

        check_links(navigation, html, output, site, page_url, pending_pdf, fragments=True)
        return page_url


def digest(content):
    return hashlib.sha256(content).hexdigest()


def read_regular(path):
    require(path.resolve(strict=True) == path and path.is_file(), f"regular path {path}")
    return path.read_bytes()


def working_paths(repo, target):
    mirror = repo / "iwip_planungsagent/publikation" / target
    sidecar = mirror.with_name(mirror.name + ".base.sha256")
    return mirror, sidecar


def preflight(repo, target, base_blog):
    kind = artifact_type(target)
    require((kind == "reveal") == bool(base_blog), "blog reference")
    dest = repo / target
    mirror, sidecar = working_paths(repo, target)
    original = read_regular(dest)
    draft = parse(original)[0].get("draft")
    require(type(draft) is bool, "target draft")
    snapshot = {dest: original}
    if draft:
        require(not any(os.path.lexists(p) for p in (mirror, sidecar)), "stale working copy")
        work = original
    else:
        snapshot[sidecar] = read_regular(sidecar)
        require(snapshot[sidecar].decode().strip() == digest(original), "working copy base")
        snapshot[mirror] = work = read_regular(mirror)
    if base_blog:
        blog, approved = base_blog
        require(artifact_type(Path(blog)) == "blog", "blog path")
        snapshot[repo / blog] = data = read_regular(repo / blog)
        require(digest(data) == approved and parse(data)[0].get("draft") is False, "approved blog")
    return snapshot, metadata(work, kind, True), (digest(original), digest(work))


def publish(repo, args):
    kind = artifact_type(args.target)
    dest = repo / args.target
    snapshot, initial, hashes = preflight(repo, args.target, args.base_blog)
    require(tuple(args.apply[:2]) == hashes, "preflight hashes")
    require(bool(args.before_emoji) == (kind == "blog"), "pre-emoji blog copy")
    require(kind == "blog" or not args.no_literature, "blog-only omission")
    prepared = None
    for path in (args.before_emoji, args.candidate):
        if path:
            path = path.parent.resolve() / path.name
            require(not path.is_relative_to(repo / "content") and path not in snapshot, "temporary path")
            snapshot[path] = read_regular(path)
    if args.before_emoji:
        prepared = metadata(snapshot[args.before_emoji.resolve()], kind, True)
    candidate = snapshot[args.candidate.resolve()]
    require(digest(candidate) == args.apply[2], "candidate hash")
    check_changes(kind, initial, prepared, metadata(candidate, kind, False), args.no_literature)
    url = check_candidate(repo, args.target, candidate, args.base_blog)

    # Serialize cooperating publishers (including a simultaneous Blog/Reveal pair).
    lock = os.open(repo / "content", os.O_RDONLY)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        output = NamedTemporaryFile(dir=dest.parent, delete=False)
        temp = Path(output.name)
        try:
            with output:
                output.write(candidate)
                output.flush()
                os.fsync(output.fileno())
            shutil.copymode(dest, temp)
            require(read_regular(temp) == candidate, "staged bytes")
            mirror, sidecar = working_paths(repo, args.target)
            if mirror not in snapshot:
                require(not any(os.path.lexists(p) for p in (mirror, sidecar)), "new working copy")
            for path, data in snapshot.items():
                require(read_regular(path) == data, f"changed during FINAL: {path}")
            os.replace(temp, dest)
        finally:
            temp.unlink(missing_ok=True)
        if mirror in snapshot:
            try:
                for path in (mirror, sidecar):
                    require(read_regular(path) == snapshot[path], "changed working copy")
                mirror.unlink()
                sidecar.unlink()
            except (OSError, ValueError) as error:
                print(f"Published, cleanup incomplete: {error}", file=sys.stderr)
    finally:
        os.close(lock)
    return url, candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="Repository-relative content path.")
    parser.add_argument("candidate", type=Path, nargs="?", help="Prepared Markdown with draft: false.")
    parser.add_argument("--base-blog", nargs=2, metavar=("PATH", "SHA256"), help="Approved blog for Reveal.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--preflight", action="store_true", help="Inspect drafts without a build.")
    mode.add_argument("--apply", nargs=3, metavar=("TARGET_SHA", "DRAFT_SHA", "FINAL_SHA"),
                      help="After approval, build, verify and replace the target atomically.")
    parser.add_argument("--before-emoji", type=Path, help="Temporary blog after formal literature edits.")
    parser.add_argument("--no-literature", action="store_true", help="Approved omission in a report.")
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    if bool(args.candidate) == args.preflight or (not args.apply and (args.before_emoji or args.no_literature)):
        parser.error("Use TARGET --preflight or TARGET CANDIDATE [--apply ...]")
    try:
        if args.preflight:
            print("Target and draft SHA-256:", *preflight(repo, args.target, args.base_blog)[2])
            return
        if args.apply:
            page_url, candidate = publish(repo, args)
        else:
            candidate = args.candidate.read_bytes()
            page_url = check_candidate(repo, args.target, candidate, args.base_blog)
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"{error.stderr or error}\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{args.target}: {error}\n")
    action = "Applied" if args.apply else "Checked"
    print(f"{action} {page_url} (SHA-256: {digest(candidate)})")


if __name__ == "__main__":
    main()
