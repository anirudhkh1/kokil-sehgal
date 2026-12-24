"""
Builds the case-study pages and their images.

    pip install "Pillow>=11.3" pymupdf        (ffmpeg must also be installed, for GIFs)
    python scripts/build_work.py

Reads   scripts/work_content.py   the words and the list of files
        extracted/                the original artwork (never published)
Writes  public/media/             web-size images and videos
        public/work/<slug>/       one page per project
        public/index.html         only the parts between <!-- work:... --> markers
        public/sitemap.xml

Images that are already built are skipped, so re-runs are quick.
To host the images elsewhere later, upload public/media/ and change MEDIA_BASE.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import date
from html import escape
from pathlib import Path

from PIL import Image

from work_content import HOME_ROWS, PROJECTS

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "extracted"
PUBLIC = ROOT / "public"
MEDIA = PUBLIC / "media"
MEDIA_BASE = "/media"
SITE = "https://kokilsehgal.com"
WIDTHS = (640, 1280)
TALL_RATIO = 0.62          # shape of the cropped window for long emails and pages
Image.MAX_IMAGE_PIXELS = None


# ---------------------------------------------------------------- media

def norm(item) -> dict:
    return {"src": item} if isinstance(item, str) else dict(item)


def key(item: dict) -> str:
    """Stable file name made from the source and how it is cropped."""
    raw = json.dumps([item["src"], item.get("page"), item.get("crop")])
    stem = re.sub(r"[^a-z0-9]+", "-", Path(item["src"]).stem.lower()).strip("-") or "image"
    return f"{stem[:32]}-{hashlib.sha1(raw.encode()).hexdigest()[:7]}"


def load(item: dict) -> Image.Image:
    path = SRC / item["src"]
    crop = item.get("crop")
    if path.suffix.lower() == ".pdf":
        import pymupdf
        page = pymupdf.open(path)[item.get("page", 1) - 1]
        r = page.rect
        if crop:
            r = pymupdf.Rect(r.width * crop[0], r.height * crop[1], r.width * crop[2], r.height * crop[3])
        # Flat scans ("page_px") are read at their own size; vector pages are drawn sharp.
        zoom = item["page_px"] / page.rect.width if "page_px" in item else 1500 / r.width
        px = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=r, alpha=False)
        return Image.frombytes("RGB", (px.width, px.height), px.samples)
    im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, "white")
        im = Image.alpha_composite(bg, im)
    im = im.convert("RGB")
    if crop:
        w, h = im.size
        im = im.crop((round(w * crop[0]), round(h * crop[1]), round(w * crop[2]), round(h * crop[3])))
    return im


def build_media(job) -> tuple[str, dict]:
    folder, item = job
    path = SRC / item["src"]
    name = key(item)
    out = MEDIA / folder
    meta_file = out / f"{name}.json"
    if meta_file.exists() and (not path.exists() or meta_file.stat().st_mtime > path.stat().st_mtime):
        return f"{folder}/{name}", json.loads(meta_file.read_text())
    if not path.exists():
        raise SystemExit(f"Missing file: {path}")
    out.mkdir(parents=True, exist_ok=True)

    im = load(item)
    w, h = im.size
    widths = [x for x in WIDTHS if x < w] or []
    if not widths or (w < WIDTHS[-1] and w > widths[-1] * 1.15):
        widths.append(min(w, WIDTHS[-1]))
    for x in widths:
        im.resize((x, round(h * x / w)), Image.LANCZOS).save(out / f"{name}-{x}.webp", "WEBP", quality=80, method=4)

    video = False
    if path.suffix.lower() == ".gif":
        with Image.open(path) as g:
            video = getattr(g, "n_frames", 1) > 1
    if video:
        vw = min(w, 900) // 2 * 2
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-threads", "2", "-i", str(path), "-an",
             "-vf", f"scale={vw}:-2:flags=lanczos,format=yuv420p", "-c:v", "libx264",
             "-crf", "24", "-preset", "medium", "-movflags", "+faststart", str(out / f"{name}.mp4")],
            check=True,
        )
    meta = {"w": w, "h": h, "widths": widths, "video": video}
    meta_file.write_text(json.dumps(meta))
    return f"{folder}/{name}", meta


# ---------------------------------------------------------------- html

META: dict[str, dict] = {}


def picture(folder: str, item: dict, alt: str, sizes: str, eager=False) -> str:
    ref = f"{folder}/{key(item)}"
    m = META[ref]
    base = f"{MEDIA_BASE}/{ref}"
    big = m["widths"][-1]
    if m["video"]:
        return (f'<video class="loop" muted loop playsinline preload="none" width="{m["w"]}" height="{m["h"]}" '
                f'poster="{base}-{m["widths"][0]}.webp" aria-label="{escape(alt)}"><source src="{base}.mp4" type="video/mp4"></video>')
    srcset = ", ".join(f"{base}-{x}.webp {x}w" for x in m["widths"])
    load_attr = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{base}-{big}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{m["w"]}" height="{m["h"]}" {load_attr} decoding="async" alt="{escape(alt)}">')


def ratio(folder: str, item: dict) -> float:
    m = META[f"{folder}/{key(item)}"]
    return TALL_RATIO if item.get("tall") else m["w"] / m["h"]


def media_row(folder: str, row, alt: str) -> str:
    items = [norm(i) for i in row]
    total = sum(ratio(folder, i) for i in items)
    cells = []
    for i in items:
        r = ratio(folder, i)
        m = META[f"{folder}/{key(i)}"]
        text = i.get("alt") or alt
        share = round(100 * r / total)
        sizes = f"(min-width: 760px) {share}vw, {'100vw' if len(items) == 1 or r > 1.5 else '50vw'}"
        cls = "shot" + (" shot--tall" if i.get("tall") else "") + (" shot--wide" if r > 1.5 else "")
        ref = f"{MEDIA_BASE}/{folder}/{key(i)}"
        href = f"{ref}.mp4" if m["video"] else f"{ref}-{m['widths'][-1]}.webp"
        hint = '<span class="shot__hint">Open full length</span>' if i.get("tall") else ""
        cells.append(f'      <a class="{cls}" style="--r:{r:.4f}" href="{href}" data-zoom>{picture(folder, i, text, sizes)}{hint}</a>')
    # A lone item that is not a banner should not fill the whole screen.
    solo = " row--solo" if len(items) == 1 else ""
    return f'    <div class="row row--{len(items)}{solo}">\n' + "\n".join(cells) + "\n    </div>"


def all_sections(p: dict) -> list:
    return p["sections"] if "sections" in p else [s for part in p["parts"] for s in part["sections"]]


def tile_ratio(p: dict) -> float:
    if "pair" in p:
        return sum(ratio(p["slug"], norm(x["cover"])) for x in p["pair"])
    return ratio(p["slug"], norm(p["cover"]))


def pair_tile(p: dict, total: float) -> str:
    """One tile with a picture for each part of the project, e.g. the two razor ranges."""
    r = tile_ratio(p)
    links = []
    for x in p["pair"]:
        c = norm(x["cover"])
        share = ratio(p["slug"], c)
        sizes = f"(min-width: 760px) {round(100 * share / total)}vw, 50vw"
        links.append(f'            <a href="/work/{p["slug"]}#{x["to"]}" style="--r:{share:.4f}">{picture(p["slug"], c, c["alt"], sizes)}<strong>{escape(x["label"])}</strong><span>{escape(x["note"])}</span></a>')
    return (f'        <article class="tile tile--pair" style="--r:{r:.4f}">\n          <h4><a href="/work/{p["slug"]}">{escape(p["title"])}</a></h4>\n          <div class="tile__pair">\n' + "\n".join(links) +
            '\n          </div>\n        </article>')


def home_row(slugs, by_slug) -> str:
    projects = [by_slug[s] for s in slugs]
    total = sum(tile_ratio(p) for p in projects)
    out = []
    # On phones portrait covers sit in pairs; an odd one out goes full width.
    narrow = [p["slug"] for p in projects if "pair" not in p and ratio(p["slug"], norm(p["cover"])) < 0.9]
    lone = narrow[-1] if len(narrow) % 2 else None
    for p in projects:
        if "pair" in p:
            out.append(pair_tile(p, total))
            continue
        c = norm(p["cover"])
        r = ratio(p["slug"], c)
        sizes = f"(min-width: 760px) {round(100 * r / total)}vw, {'100vw' if r >= 1 else '50vw'}"
        cls = "tile" + (" tile--tall" if c.get("tall") else "") + (" tile--wide" if r > 1.5 else "") + (" tile--narrow" if r < 0.9 else "") + (" tile--lone" if p["slug"] == lone else "")
        result = f'          <p class="tile__result">{escape(p["result"][0])}</p>\n' if "result" in p else ""
        out.append(
            f'        <article class="{cls}" style="--r:{r:.4f}">\n'
            f'          <a href="/work/{p["slug"]}">\n'
            f'            <span class="tile__frame">{picture(p["slug"], c, c["alt"], sizes)}</span>\n'
            f'            <h4>{escape(p["title"])}</h4>\n'
            f'          </a>\n{result}'
            f'          <p>{escape(p["summary"])}</p>\n'
            f'        </article>')
    return '      <div class="tiles">\n' + "\n".join(out) + "\n      </div>"


HEADER = """<a class="skip-link" href="#main">Skip to content</a>

<header class="site-header">
  <nav class="site-nav" aria-label="Main">
    <a class="brand" href="/">Kokil Sehgal</a>
    <ul class="nav-links">
      <li><a href="/#work">Work</a></li>
      <li><a href="/#experience">Experience</a></li>
      <li><a href="/#services">What I do</a></li>
      <li><a href="/#about">About</a></li>
    </ul>
    <a class="nav-cta" href="/#contact">Contact me</a>
  </nav>
</header>"""

FOOTER = """<footer class="site-footer">
  <div class="wrap site-footer__inner">
    <p>© <span id="year">2026</span> Kokil Sehgal</p>
    <ul>
      <li><a href="mailto:hello@kokilsehgal.com">hello@kokilsehgal.com</a></li>
      <li><a href="https://www.linkedin.com/in/kokil-sehgal-2b48821a3/" target="_blank" rel="noopener me">LinkedIn</a></li>
    </ul>
    <p class="site-footer__note">Brand names and artwork shown here belong to their owners.</p>
  </div>
</footer>"""


def section_html(slug: str, s: dict, sid: str, tag: str) -> str:
    text = f'<p>{escape(s["text"])}</p>' if s["text"] else ""
    rows = "\n".join(media_row(slug, r, s["alt"]) for r in s["rows"])
    return (f'  <section class="wrap case-section" aria-labelledby="{sid}">\n    <div class="case-section__head"><{tag} id="{sid}">{escape(s["title"])}</{tag}>{text}</div>\n{rows}\n  </section>')


def page(p: dict, nxt: dict) -> str:
    slug = p["slug"]
    cover = norm(p["cover"])
    m = META[f"{slug}/{key(cover)}"]
    og = f'{SITE}{MEDIA_BASE}/{slug}/{key(cover)}-{m["widths"][-1]}.webp'
    title = f'{p["title"]} | Kokil Sehgal'
    sections = []
    jump = ""
    if "parts" in p:
        links = "".join(f'<li><a href="#{part["id"]}">{escape(part["title"])}</a></li>' for part in p["parts"])
        jump = f'\n      <ul class="jump" aria-label="On this page">{links}</ul>'
        for part in p["parts"]:
            sections.append(f'  <section id="{part["id"]}" class="part" aria-labelledby="{part["id"]}-h">\n  <div class="wrap part__head"><h2 id="{part["id"]}-h">{escape(part["title"])}</h2><p>{escape(part["intro"])}</p></div>')
            sections += [section_html(slug, s, f'{part["id"]}-{i}', "h3") for i, s in enumerate(part["sections"])]
            sections.append("  </section>")
    else:
        sections = [section_html(slug, s, f"s{i}", "h2") for i, s in enumerate(p["sections"])]
    result = f'\n      <p class="result"><strong>{escape(p["result"][0])}</strong> {escape(p["result"][1])}</p>' if "result" in p else ""
    brand = f'<div><dt>Brand</dt><dd>{escape(p["brand"])}</dd></div>' if p["brand"] != p["title"] else ""
    ld = json.dumps({"@context": "https://schema.org", "@type": "CreativeWork", "name": p["title"],
                     "description": p["summary"], "url": f"{SITE}/work/{slug}", "image": og,
                     "creator": {"@type": "Person", "name": "Kokil Sehgal", "url": SITE + "/"}}, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="en">
<head>
  <!-- Generated by scripts/build_work.py. Edit scripts/work_content.py instead. -->
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(p["summary"])} {escape(p["made"])} by Kokil Sehgal, brand and communication designer.">
  <link rel="canonical" href="{SITE}/work/{slug}">
  <meta name="theme-color" content="#FFFFFF">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Kokil Sehgal">
  <meta property="og:url" content="{SITE}/work/{slug}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(p["summary"])}">
  <meta property="og:image" content="{og}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preload" href="/fonts/mona-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/css/styles.css">
  <script src="/js/main.js" defer></script>
  <script type="application/ld+json">{ld}</script>
</head>
<body class="case">

{HEADER}

<main id="main">
  <div class="wrap case-head">
    <h1>{escape(p["title"])}</h1>
    <div class="case-head__text">
      <p class="case-head__intro">{escape(p["intro"])}</p>{result}{jump}
      <dl class="facts">{brand}<div><dt>What I made</dt><dd>{escape(p["made"])}</dd></div></dl>
    </div>
  </div>
{chr(10).join(sections)}

  <nav class="next" aria-label="More work">
    <div class="wrap next__inner">
      <a class="next__link" href="/work/{nxt["slug"]}"><span>Next project</span><strong>{escape(nxt["title"])}</strong></a>
      <p class="next__more"><a class="btn" href="/#contact">Contact me</a> <a href="/#work">All work</a></p>
    </div>
  </nav>
</main>

{FOOTER}

</body>
</html>
"""


def replace_block(html: str, name: str, content: str) -> str:
    pattern = re.compile(rf"(<!-- work:{name} -->).*?(<!-- /work:{name} -->)", re.S)
    if not pattern.search(html):
        raise SystemExit(f"Marker work:{name} not found in public/index.html")
    return pattern.sub(lambda m: f"{m[1]}\n{content}\n      {m[2]}", html)


def main() -> None:
    jobs, seen = [], set()
    for p in PROJECTS:
        for item in [p["cover"], *(x["cover"] for x in p.get("pair", [])), *(i for s in all_sections(p) for r in s["rows"] for i in r)]:
            item = norm(item)
            ref = (p["slug"], key(item))
            if ref not in seen:
                seen.add(ref)
                jobs.append((p["slug"], item))
    with ProcessPoolExecutor(max(2, (os.cpu_count() or 4) // 2)) as pool:
        for ref, meta in pool.map(build_media, jobs):
            META[ref] = meta
    # Remove files left over from items that are no longer used.
    for f in MEDIA.rglob("*"):
        if f.is_file() and f"{f.parent.name}/{re.sub(r'(-[0-9]+[.]webp|[.](mp4|json))$', '', f.name)}" not in META:
            f.unlink()
    size = sum(f.stat().st_size for f in MEDIA.rglob("*") if f.is_file())
    print(f"{len(jobs)} images and videos, {size / 1e6:.1f} MB in public/media/")
    if "--media-only" in sys.argv:
        return

    by_slug = {p["slug"]: p for p in PROJECTS}
    for i, p in enumerate(PROJECTS):
        out = PUBLIC / "work" / p["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(p, PROJECTS[(i + 1) % len(PROJECTS)]), encoding="utf-8", newline="\n")

    index = PUBLIC / "index.html"
    html = index.read_text(encoding="utf-8")
    for name, rows in HOME_ROWS.items():
        html = replace_block(html, name, "\n".join(home_row(r, by_slug) for r in rows))
    index.write_text(html, encoding="utf-8", newline="\n")

    urls = [f"{SITE}/"] + [f"{SITE}/work/{p['slug']}" for p in PROJECTS]
    today = date.today().isoformat()
    body = "\n".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    (PUBLIC / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n',
        encoding="utf-8", newline="\n")
    print(f"{len(PROJECTS)} project pages, home page tiles and sitemap updated")


if __name__ == "__main__":
    main()
