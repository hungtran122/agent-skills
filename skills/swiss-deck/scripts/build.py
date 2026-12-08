#!/usr/bin/env python3
"""Wrap your markup in the Swiss language and write one HTML file.

  python build.py content.html -o out.html --format deck --title "Q3 review" [--lang vi]
  python build.py content.html -o out.html --format page --title "Q3 report"

content.html holds <section> elements (deck: class="slide"; page: class="sec") and,
if you need it, one <style> for this piece. {{BRAND}} becomes the logo or wordmark.
Local images are embedded (--link-images keeps paths); a missing one becomes a
labelled plate and is reported. Standard library only.
"""
import argparse, base64, hashlib, html, json, mimetypes, re, sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONTS = "https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&amp;family=Noto+Sans+JP:wght@400;500;700;800&amp;display=swap"

def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]

def contrast(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + .05) / (b + .05)

def hexcolor(v):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", v):
        raise argparse.ArgumentTypeError("use #RRGGBB")
    return v

def data_uri(p):
    return f"data:{mimetypes.guess_type(p.name)[0] or 'image/png'};base64,{base64.b64encode(p.read_bytes()).decode()}"

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("content", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    ap.add_argument("--format", choices=["deck", "page"], required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--footer", help="deck footer text (default: title)")
    ap.add_argument("--brand", default="", help="text wordmark")
    ap.add_argument("--logo", type=Path)
    ap.add_argument("--lang", default="en")
    ap.add_argument("--accent", type=hexcolor, default="#E2231A")
    ap.add_argument("--paper", type=hexcolor, default="#F4F2ED", help="page background, keep it near white")
    ap.add_argument("--no-guides", action="store_true", help="deck: hide the faint column lines")
    ap.add_argument("--link-images", action="store_true")
    a = ap.parse_args()

    body = a.content.read_text(encoding="utf-8")
    want = "slide" if a.format == "deck" else "sec"
    n = len(re.findall(rf'<section\b[^>]*class="[^"]*\b{want}\b', body))
    if not n:
        sys.exit(f'No <section class="{want}"> in {a.content}')
    if a.out.resolve() == a.content.resolve():
        sys.exit("Output would overwrite the source")
    notes, base = [], a.content.resolve().parent

    def img(m):
        tag, s = m.group(0), re.search(r'\bsrc="([^"]*)"', m.group(0))
        src = html.unescape(s.group(1)) if s else ""
        if re.match(r"(https?:|data:)", src):
            return tag
        if not src or not (base / src).is_file():
            notes.append(f"MISSING IMAGE (plate used): {src or '(empty src)'}")
            alt = re.search(r'\balt="([^"]*)"', tag)
            return f'<div class="ph">{alt.group(1) if alt else "Image"}</div>'
        return tag if a.link_images else tag[:s.start(1)] + data_uri(base / src) + tag[s.end(1):]

    if a.logo and not a.logo.is_file():
        sys.exit(f"Logo not found: {a.logo}")
    mark = (f'<img src="{html.escape(str(a.logo)) if a.link_images else data_uri(a.logo)}" alt="{html.escape(a.brand or "logo")}">' if a.logo
            else f'<b class="wordmark">{html.escape(a.brand)}</b>' if a.brand else "")
    body = re.sub(r"<img\b[^>]*>", img, body).replace("{{BRAND}}", f'<span class="brand">{mark}</span>')

    on = "#FFFFFF" if contrast(a.accent, "#FFFFFF") >= 4 else "#111111"
    if contrast(a.accent, a.paper) < 3:
        notes.append(f"WARNING: accent {a.accent} is hard to read as text on {a.paper}; choose a darker one")
    css = "".join((ASSETS / f).read_text(encoding="utf-8") for f in ("swiss.css", a.format + ".css"))
    css += f":root{{--accent:{a.accent};--on-accent:{on};--paper:{a.paper}}}\n"
    js = (ASSETS / "runtime.js").read_text(encoding="utf-8")
    cfg = json.dumps({"format": a.format, "footer": a.footer or a.title, "guides": not a.no_guides,
                      "key": "swiss-" + hashlib.sha1(body.encode()).hexdigest()[:12]}, ensure_ascii=False).replace("<", "\\u003c")
    styles = "".join(re.findall(r"<style\b[^>]*>(.*?)</style>", body, re.S))
    body = re.sub(r"<style\b[^>]*>.*?</style>\s*", "", body, flags=re.S)

    a.out.write_text(f"""<!DOCTYPE html>
<html lang="{html.escape(a.lang)}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(a.title)}</title>
<link href="{FONTS}" rel="stylesheet">
<style>
{css}{styles}</style>
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<main id="root"{' class="stage"' if a.format == 'deck' else ''}>
{body}
</main>
<template id="mark">{mark}</template>
<button class="edit-btn" title="Edit text (E)">EDIT</button>
<div class="edit-note">Editing: click text · Ctrl+S downloads a copy · Esc to stop</div>
<script type="application/json" id="cfg">{cfg}</script>
<script>
{js}</script>
</body>
</html>
""", encoding="utf-8")
    print(f"{a.out}: {a.format}, {n} sections, {a.out.stat().st_size // 1024} KB")
    print("\n".join(notes))

if __name__ == "__main__":
    main()
