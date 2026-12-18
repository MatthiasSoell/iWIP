"""Read the YAML subset used by the two publication templates with Ruby/Psych."""

import json
import re
import subprocess
from datetime import date
from urllib.parse import urlsplit


YAML_READER = """
def check(node)
  if node.mapping?
    keys = node.children.each_slice(2).map { |key, _| key.value.downcase }
    abort "Duplicate or merged YAML key" if keys.uniq != keys || keys.include?("<<")
  end
  node.children&.each { |child| check(child) }
end
source = STDIN.read
check(YAML.parse(source).root)
puts JSON.generate(YAML.safe_load(source, permitted_classes: [Date]))
"""


def require(condition, field):
    if not condition:
        raise ValueError(f"Invalid or missing {field}")


def strings(mapping, fields):
    require(isinstance(mapping, dict), fields)
    for field in fields.split():
        text = mapping.get(field)
        require(isinstance(text, str) and text.strip() and not re.fullmatch(r"<[^>]+>", text.strip())
                and not re.search(
            r"^(?:todo|tbd|-|\.\.\.|…|yyyy-mm-dd)$|<[^<>]*(?:Schlagwort|ordner|bereich)[^<>]*>",
            text.strip(), re.I), field)


def items(mapping, field):
    values = mapping.get(field)
    require(isinstance(values, list) and values, field)
    return values


def labels(mapping, field):
    values = items(mapping, field)
    for value in values:
        strings({field: value}, field)
    return values


def check_blog(data):
    require(len(data["summary"].strip()) <= 160, "summary")
    if "slug" in data:
        strings(data, "slug")
        require(re.fullmatch("[a-z0-9]+(?:_[a-z0-9]+)*", data["slug"]), "slug")
    oer = data.get("oer")
    strings(oer, "kind image version status time_required")
    require(type(oer.get("is_oer")) is bool, "is_oer")
    if oer["is_oer"]:
        strings(data, "permalink")
        require(re.fullmatch(r"/[^?#/][^?#]*/", data["permalink"]), "permalink")
    for creator in items(oer, "creators"):
        strings(creator, "type name given_name family_name url orcid")
        strings(creator.get("affiliation"), "name id url type")
        require(creator["affiliation"]["name"] == "Universität Rostock", "affiliation")
    strings(oer.get("publisher"), "name url")
    require(oer["publisher"]["name"] == "SciBlog iWIP", "publisher")
    strings(oer.get("license"), "label url")
    image = urlsplit(oer["image"])
    require(image.scheme in ("https", "http") and image.hostname, "image")
    for field in ("in_language", "audience"):
        labels(oer, field)
    keywords = [word.strip().casefold() for word in labels(oer, "keywords")]
    require(5 <= len(keywords) <= 8 and len(set(keywords)) == len(keywords), "keywords")
    for field in ("about", "learning_resource_type", "educational_level"):
        for term in items(oer, field):
            strings(term, "id name")
    prefix = "https://w3id.org/kim/hochschulfaechersystematik/"
    subjects = {prefix + "n270": "Berufs- und Wirtschaftspaedagogik",
                prefix + "n181": "Wirtschaftspaedagogik", prefix + "n33": "Erziehungswissenschaften"}
    require(len(oer["about"]) == 3 and
            {term["id"]: term["name"] for term in oer["about"]} == subjects, "about")


def check_reveal(data):
    strings(data, "title_reveal emojis veranstaltungstyp veranstaltung blog pdf_filename")
    forbidden = set("oer is_oer kind creators publisher license image version status in_language "
                    "learning_resource_type educational_level audience keywords time_required "
                    "about rights_exceptions".split())
    require(not forbidden.intersection(k.lower() for k in data), "Reveal metadata (OER)")
    require(data.get("pdf_export") is True, "pdf_export")
    require(re.fullmatch(r"[^/\\]+\.pdf", data["pdf_filename"], re.I), "pdf_filename")
    require("Reveal" in labels(data, "outputs"), "outputs")
    for alias in labels(data, "aliases"):
        require(re.fullmatch(r"/praesentation/[^?#]+/", alias) and ".." not in alias.split("/"), "aliases")
    settings = data.get("reveal_hugo")
    strings(settings, "theme")
    for key in ("slide_number", "hash"):
        require(type(settings.get(key)) is bool, key)
    require("slideNumber" not in settings, "slide_number")


def parse(content):
    match = re.match(r"---\r?\n(.*?)^---[ \t]*\r?\n", content.decode(), re.M | re.S)
    require(match, "YAML front matter")
    result = subprocess.run(["ruby", "-ryaml", "-rdate", "-rjson", "-e", YAML_READER],
                            input=match[1], text=True, capture_output=True)
    require(result.returncode == 0, "YAML: " + result.stderr)
    data = json.loads(result.stdout)
    require(isinstance(data, dict), "front matter")
    return data, match[0], content.decode()[match.end():]


def metadata(content, kind, draft):
    data, header, body = parse(content)
    strings(data, "title author date lastmod description summary")
    require(all(isinstance(key, str) and key.lower() != "authors" for key in data), "root keys")
    require(all(s.strip() for s in data["author"].split(";")), "author")
    for field in ("date", "lastmod"):
        date.fromisoformat(data[field])
    require(data.get("draft") is draft, "draft")
    for field in ("tags", "categories"):
        labels(data, field)
    if kind == "blog":
        check_blog(data)
    else:
        check_reveal(data)
    return data, header, body
