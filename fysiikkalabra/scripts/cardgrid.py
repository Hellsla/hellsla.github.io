"""Chapter cards (teacher 2026-11-03 "Ruukkikortit", extended to the school's own courses 2026-11-04): one card per
chapter with its opening illustration, "Luku n", its title and its opening question, the cards grouped under section
labels in one continuous grid (a section's label above its first card). One markup for every course page, so
site.css styles them all alike:

  module pages FY1–FY8     build.py chapter_cards: lessons under the module's themes
  local course units       local_courses.page_body: FY9, FY14 units under the course's chapters
  investigation bank       investigations.bank: FY10 investigations under their topics (the filter moves a topic's label to its first card shown)

  <ol class="lessons ch-cards"><li class="live ch-card"><h3 class="ch-theme">Section</h3><div class="ch-box">…</div></li>
    <li class="soon ch-card"><div class="ch-box">…</div></li></ol>
"""
import hashlib, os, re

HERO = re.compile(r'<svg\b[^>]*data-fig="hero".*?</svg>', re.S)


def hero(text):
    """The opening illustration (<svg data-fig="hero">) of a page or a source text, made decorative for a card: the
    title and the question beside it say what it shows, so its role, description, class and style go."""
    m = HERO.search(text or "")
    if not m: return ""
    head, rest = m.group(0).split(">", 1)
    svg = re.sub(r'\s(?:role|aria-label|aria-labelledby|class|style)="[^"]*"', "", head) + ">" + rest
    svg = svg.replace("<svg", '<svg aria-hidden="true" focusable="false" preserveAspectRatio="xMidYMid slice"', 1)
    return re.sub(r"<title\b.*?</title>|<desc\b.*?</desc>", "", svg, flags=re.S)


def md_question(text):
    """The opening question of a source text (`> **Miksi** …` / `> **Why** …`) as card HTML: bold dropped, *emphasis*
    kept as <em>, inline HTML (a <span lang>) and $maths$ as written."""
    m = re.search(r"^> (\*\*.+)$", text or "", re.M)
    if not m: return ""
    q = m.group(1).replace("**", "")
    return re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", q).strip()


def label(heading, attrs=""):
    """A section's label, carried by its first card (one continuous grid, teacher 2026-11-04): its heading only, also a
    local course chapter's, whose question no longer stands under it (teacher 2026-11-08)."""
    return f'<h3 class="ch-theme"{attrs}>{heading}</h3>'


def theme_row(heading, note="", attrs="", h_attrs=""):
    """A theme on a row of its own over its cards (teacher 2026-11-10, variant B of the module page comparison; the
    module pages FY1-FY8, then FY9, FY14 and the FY10 bank): its name and, as note (HTML), what it holds ("luvut 7–9",
    "3 oppituntia", "6 tutkimusta"). The row spans the grid, so every theme starts a new row of cards and its start,
    extent and end show without reading the cards. attrs go on the <li> (the bank's filter data), h_attrs on the
    heading (its language)."""
    return f'<li class="ch-theme-row"{attrs}><h3 class="ch-theme"{h_attrs}>{heading}</h3>' + (f'<span class="ch-range">{note}</span>' if note else "") + "</li>"


def card(num, title, href=None, why="", svg="", tags="", cls="", attrs="", lab=""):
    """One card. num and title are HTML; href None = a chapter still coming (a dashed card without a link or picture).
    cls adds classes after "live ch-card"; attrs (a leading space) adds attributes to the <li> (filter data); lab is
    the label (label()) of a section that starts at this card."""
    num = f'<span class="l-num">{num}</span>'
    if href is None:
        return (f'<li class="soon ch-card{cls}"{attrs}>{lab}<div class="ch-box">{num}<span class="ch-title">{title}</span>'
                + (f'<p class="ch-tags">{tags}</p>' if tags else "") + "</div></li>")
    return (f'<li class="live ch-card{cls}"{attrs}>{lab}<div class="ch-box">{num}<a href="{href}">{title}</a>'
            + (f'<p class="ch-why">{why}</p>' if why else "") + (f'<p class="ch-tags">{tags}</p>' if tags else "")
            + (f'<div class="ch-img">{svg}</div>' if svg else "") + "</div></li>")


def grid(items, attrs=""):
    """The cards in one continuous grid: a section's label sits above its first card, so a short section leaves no hole."""
    return f'<ol class="lessons ch-cards"{attrs}>{items}</ol>' if items else ""


HERO_CARD = re.compile(r'<div class="ch-img">(<svg aria-hidden="true"[^>]*\bdata-fig="hero".*?</svg>)</div>', re.S)
HERO_DIR = "pics/hero"


def externalize(html, root, page_dir):
    """The opening illustration of a chapter as a file of its own (work queue 66.2, B 287 decision 15): a card's inline
    <svg data-fig="hero"> becomes <img src="pics/hero/<hash>.svg" alt="">, the file written once under `root` (the site) and
    shared by every language and page that shows the same picture. The lesson page keeps its own inline figure (K7).
    A picture that needs the page's CSS or fonts (foreignObject, <style>, var()) stays inline. The browser's resource list
    gives the offline cache every file a page loaded, so the cards need no list of their own."""
    up = os.path.relpath(root, page_dir).replace(os.sep, "/")
    up = "" if up == "." else up + "/"

    def one(m):
        svg = m.group(1)
        pic = re.fullmatch(r'<svg\b[^>]*>\s*<image href="([^"]+)"[^>]*/>\s*</svg>', svg, re.S)
        if pic:                                # a photograph in a frame: the picture itself (an SVG shown as an image cannot load it)
            h = pic.group(1)
            return f'<div class="ch-img"><img src="{h if h.startswith(("../", "/")) else up + h}" alt="" width="1200" height="600"></div>'
        if re.search(r"foreignObject|<style|var\(|<image|<script", svg): return m.group(0)
        if "xmlns=" not in svg.split(">", 1)[0]: svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
        svg = svg.replace(' aria-hidden="true" focusable="false"', "", 1)
        name = hashlib.sha256(svg.encode()).hexdigest()[:12] + ".svg"
        f = root / HERO_DIR / name
        if not f.is_file():
            f.parent.mkdir(parents=True, exist_ok=True); f.write_text(svg)
        return f'<div class="ch-img"><img src="{up}{HERO_DIR}/{name}" alt="" width="600" height="300"></div>'
    return HERO_CARD.sub(one, html)
