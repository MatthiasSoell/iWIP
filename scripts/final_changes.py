"""Check the boundaries of formal edits. Keep semantic emoji selection editorial."""

import re
from final_metadata import require

META = "{{< oer-meta >}}"
ANCHOR = '<span id="literatur"></span>'
TITLE = "{{< titleSlide >}}"
SPAN = '<span class="content-emoji">'
NUMBERS = {f"{i}️⃣": f"{i}." for i in range(1, 10)}
NUMBERS["🔟"] = "10."
PROTECTED = re.compile(
    r'{{[<%].*?[>%]}}|!\[[^\]]*\]\([^)]*\)|\]\([^)]*\)|https?://[^\s<>]+|'
    r'<(?:footer|button|code|pre)\b[^>]*>.*?</(?:footer|button|code|pre)>|'
    r'`+[^`]+`+|<[^>]+>', re.S | re.I)


def check_tokens(before, after):
    """Only add a wrapper around existing symbols or replace numbering."""
    require(not re.search(r'<span class="content-emoji">(?:(?!</span>).)*?<span class="content-emoji">',
                          after, re.S), "nested emoji")
    start = pos = 0
    for part in PROTECTED.finditer(before):
        pos = check_text(before[start:part.start()], after, pos)
        require(after.startswith(part[0], pos), "protected markup")
        pos += len(part[0])
        start = part.end()
    require(check_text(before[start:], after, pos) == len(after), "unexpected extra content")


def check_text(text, after, pos):
    i = 0
    while i < len(text):
        if after.startswith(SPAN, pos):
            end = after.find("</span>", pos)
            value = after[pos + len(SPAN):end]
            require(end >= 0 and value and any(ord(c) >= 0x2000 for c in value) and not re.search(r"[\w\s<>]", value)
                    and text.startswith(value, i), "emoji wrapper")
            i += len(value)
            pos = end + len("</span>")
        elif text[i:i+3] in NUMBERS or text[i] == "🔟":
            key = "🔟" if text[i] == "🔟" else text[i:i+3]
            require(after.startswith(NUMBERS[key], pos), "numbering")
            i += len(key)
            pos += len(NUMBERS[key])
        else:
            require(after.startswith(text[i], pos), "unapproved text change")
            i += 1
            pos += 1
    return pos


def blog_parts(body, without):
    require(body.count(META) == 1, "oer-meta")
    prefix, _, rest = body.partition(META)
    require(re.fullmatch(r'\s*<div class="top-toggle">.*?</div>\s*', prefix, re.S), "top-toggle")
    anchors = re.findall(r"""\b(?:id|name)\s*=\s*["']?literatur\b""", body, re.I)
    if without:
        require(not anchors and not re.search(r"#literatur\b|^##+\s+Literatur\b", rest, re.I | re.M),
                "literature omission")
        return prefix, rest, ""
    section, marker, tail = rest.partition(ANCHOR)
    require(len(anchors) == 1 and marker and re.match(r"\s*##+\s+\S", tail), "literature anchor")
    return prefix, section, tail


def check_changes(kind, initial, prepared, final, without):
    old, header, body = initial
    new, end_header, end_body = final
    expected = re.sub(r"(?m)^(draft:[ \t]*)true\b", r"\g<1>false", header)
    if kind == "blog":
        _, middle_header, middle_body = prepared
        require(header == middle_header and expected == end_header, "protected blog header")
        # Literature edits may repair links, never replace images or shortcodes.
        protected = re.compile(r"{{[<%].*?[>%]}}|!\[[^\]]*\]\([^)]*\)|<img\b[^>]*>", re.S)
        require(protected.findall(body) == protected.findall(middle_body), "image or shortcode")
        if without:
            blog_parts(body, True)
        prefix, before, tail = blog_parts(middle_body, without)
        other, after, suffix = blog_parts(end_body, without)
        require(body.count(META) == 1 and body.partition(META)[0] == prefix == other
                and tail == suffix, "toggle or literature changed")
    else:
        for field in ("emojis", "veranstaltungstyp"):
            check_tokens(old[field], new[field])
        pattern = r"(?m)^(emojis|veranstaltungstyp):[^\r\n]*"
        require(re.sub(pattern, r"\1:", expected) == re.sub(pattern, r"\1:", end_header),
                "protected Reveal header")
        prefix = re.match(r"\s*{{< titleSlide >}}\s*\r?\n---[ \t]*\r?\n", body)
        require(prefix and body.count(TITLE) == 1 and end_body.startswith(prefix[0]), "titleSlide")
        before, after = body[prefix.end():], end_body[prefix.end():]
    check_tokens(before, after)
