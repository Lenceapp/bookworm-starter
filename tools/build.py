#!/usr/bin/env python3
"""Build the Bookworm Library from the plain-text books.

Reads   library.json, books/*/book.json + pages, inbox/proposals.json,
        changelog.json, state.json, tools/template.html, tools/fonts/
Writes  site/library.html        the page published as the Claude artifact
        Bookworm-Library.html    the single-file offline copy

Needs only the Python standard library. Run from anywhere:
    python3 tools/build.py
The build stops if anything that looks like a password or key is found.
"""
import base64
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = [
    # Library fonts, embedded so the offline copy needs no internet. Licenses: tools/fonts/OFL.txt
    ("Cinzel", "400 900", "normal", "cinzel-latin-wght-normal.woff2"),
    ("Cinzel Decorative", "700", "normal", "cinzel-decorative-latin-700-normal.woff2"),
    ("Nunito", "200 1000", "normal", "nunito-latin-wght-normal.woff2"),
    ("Literata", "200 900", "normal", "literata-latin-wght-normal.woff2"),
    ("Literata", "200 900", "italic", "literata-latin-wght-italic.woff2"),
    # Used by the example book's cover. Add a font for each of your own books here.
    ("Montserrat", "100 900", "normal", "montserrat-latin-wght-normal.woff2"),
]
SECRET_PATTERNS = [
    ("a JSON web token", r"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}"),
    ("a Stripe key", r"\b[sr]k_(live|test)_[A-Za-z0-9]{10,}"),
    ("a private key", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("a GitHub token", r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    ("a Slack token", r"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
    ("an AWS key", r"\bAKIA[0-9A-Z]{16}\b"),
    ("a Resend key", r"\bre_[A-Za-z0-9]{20,}"),
    ("a password or key written out", r"(?i)\b(password|passwd|api[_-]?key|secret[_-]?key|access[_-]?token)\b\s*[:=]\s*[^\s`*]{8,}"),
]
SKELETON_HEAD = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
    "<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}"
    "body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>"
    "</head><body>"
)


def fail(msg):
    print("BUILD STOPPED: " + msg, file=sys.stderr)
    sys.exit(1)


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(f"{path.relative_to(ROOT)} is not valid JSON ({exc})")


def scan_for_secrets():
    found = []
    targets = [ROOT / "changelog.json", ROOT / "inbox"] + [ROOT / "books"]
    files = []
    for t in targets:
        files += [t] if t.is_file() else [p for p in t.rglob("*") if p.is_file()]
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for label, pat in SECRET_PATTERNS:
                if re.search(pat, line):
                    found.append(f"{path.relative_to(ROOT)} line {n}: looks like {label}")
    if found:
        fail("possible secrets in the library. Remove them and say where the secret is kept instead.\n  " + "\n  ".join(found))


def font_css():
    rules = []
    for family, weight, style, name in FONTS:
        path = ROOT / "tools" / "fonts" / name
        if not path.exists():
            print(f"  warning: font file {name} is missing, so {family} falls back to a system font", file=sys.stderr)
            continue
        b64 = base64.b64encode(path.read_bytes()).decode("ascii")
        rules.append(
            f'@font-face{{font-family:"{family}";font-style:{style};font-weight:{weight};font-display:swap;'
            f"src:url(data:font/woff2;base64,{b64}) format('woff2')}}"
        )
    return "\n".join(rules)


def main():
    scan_for_secrets()
    library = load_json(ROOT / "library.json")
    state = load_json(ROOT / "state.json")
    books = []
    for book_id in library["shelf"]:
        folder = ROOT / "books" / book_id
        meta = load_json(folder / "book.json")
        if meta["id"] != book_id:
            fail(f"books/{book_id}/book.json has id {meta['id']!r}")
        pages = []
        for page in meta["pages"]:
            f = folder / page["file"]
            if not f.exists():
                fail(f"books/{book_id}/{page['file']} is listed in book.json but missing")
            if not re.fullmatch(r"[a-z0-9-]+", page["id"]) or "--" in page["id"]:
                fail(f"page id {page['id']!r} in {book_id} must be lowercase letters, digits and single hyphens")
            pages.append({"id": page["id"], "title": page["title"], "md": f.read_text(encoding="utf-8")})
        entry = {k: meta.get(k) for k in ("id", "title", "subtitle", "cover", "emblem", "kind", "started", "updated")}
        theme = meta.get("theme")
        if theme:
            for key in ("bg", "fg", "accent", "ink", "font"):
                if key not in theme:
                    fail(f"books/{book_id}/book.json theme is missing {key!r}")
            entry["theme"] = theme
        series = library.get("series", {}).get(meta.get("series") or "")
        if meta.get("series") and not series:
            fail(f"books/{book_id}/book.json names series {meta['series']!r}, which library.json does not define")
        if series:
            entry |= {"series": meta["series"], "series_title": series["title"], "volume": meta["volume"],
                      "eyebrow": f"{series['title']} · Vol. {meta['volume']}",
                      "label": f"{series['title']} · {meta['title']}"}
        else:
            entry["label"] = meta["title"]
        books.append(entry | {"pages": pages})
    proposals = [p for p in load_json(ROOT / "inbox" / "proposals.json") if p.get("status", "open") == "open"]
    data = {
        "name": library["name"],
        "repo": library["owner_repo"],
        "built": state["last_round"],
        "books": books,
        "proposals": proposals,
        "changelog": load_json(ROOT / "changelog.json"),
    }
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    template = (ROOT / "tools" / "template.html").read_text(encoding="utf-8")
    for marker in ("/*__FONTS__*/", "__LIBRARY_DATA__"):
        if template.count(marker) != 1:
            fail(f"tools/template.html must contain {marker} exactly once")
    page = template.replace("/*__FONTS__*/", font_css()).replace("__LIBRARY_DATA__", blob)
    (ROOT / "site").mkdir(exist_ok=True)
    (ROOT / "site" / "library.html").write_text(page, encoding="utf-8")
    (ROOT / "Bookworm-Library.html").write_text(SKELETON_HEAD + page + "</body></html>", encoding="utf-8")
    n_pages = sum(len(b["pages"]) for b in books)
    print(f"Built {len(books)} books, {n_pages} pages, {len(proposals)} suggestions.")
    print(f"  site/library.html       {len(page.encode('utf-8')) // 1024} KB  (publish this as the artifact)")
    print("  Bookworm-Library.html   the offline copy")


if __name__ == "__main__":
    main()
