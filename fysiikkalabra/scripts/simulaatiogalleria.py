"""Simulaatiogalleria (work queue 17f PR 2; teacher 2026-11-15, K9): simulaatiot.html in every language, every published
chapter that has a simulation (`meta.json` "sim": true), module by module as the chapter tiles of the module pages
(scripts/cardgrid.py), with the chapter's preview picture on top (scripts/sim_esikatselu.py, work queue 86.6: a small static
picture, loaded lazily; no simulation runs here). A tile links to the Tutki stage of its chapter (`<id>.html#tutki`), where the simulation is; there
are no pages of simulations of their own. A simulation has no name of its own, so the tile carries
its chapter's number and title. No storage, no request.

Work queue 111.5: a search field and two selects (module; topic = the module's themes of curriculum.json) over the tiles, the
component of the investigation bank (templates/invfilter.js, site.css .bank-filter). Without scripts the form stays hidden and
every tile shows. The search reads the chapter, module and theme titles, the learning goals and glossary terms of the page's
language, and the synonyms of haku-synonyymit.tsv.

  python scripts/simulaatiogalleria.py     print the number of simulations per module, from meta.json
"""
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cardgrid, courses

SYNONYMS = courses.ROOT / "haku-synonyymit.tsv"
PICTURES = courses.ROOT / "assets/shared/sim-esikatselu"
PUBLISHED = "sim-esikatselu"          # site/sim-esikatselu/<id>.webp
PAGE = "simulaatiot.html"
ANCHOR = "tutki"        # the Tutki stage of a chapter page (inquiry.py STAGE_IDS)


def esc(s): return html.escape(str(s), quote=True)


def sim_ids(lessons):
    """{chapter id} of the lesson folders (courses.lessons) whose meta.json says "sim": true."""
    return {m["id"] for m in (json.loads((f / "meta.json").read_text(encoding="utf-8")) for f in lessons) if m.get("sim")}


def collect(modules, built, sims):
    """[{code, title, themes: [(first chapter id, title)], tiles: [(n, chapter title, chapter id)]}] in module order. modules:
    [(code, {"title", "lessons": [{id, title}], optional "themes": [{title, first}]})] as build.py has them in the page's
    language; n is the chapter's number in its module; a chapter that is not published in the language or has no simulation
    is left out, and so is a module left with none."""
    out = []
    for code, mod in modules:
        firsts = {t["first"]: t["title"] for t in mod.get("themes", [])}
        tiles, themes, current = [], {}, ""
        for n, l in enumerate(mod.get("lessons", []), 1):
            current = l["id"] if l["id"] in firsts else current
            if l["id"] in built and l["id"] in sims:
                tiles.append((n, l["title"], l["id"]))
                if current: themes[l["id"]] = (current, firsts[current])
        if tiles: out.append({"code": code, "title": mod["title"], "tiles": tiles, "themes": themes})
    return out


def synonyms(lang, path=None):
    """[(word, [its equivalents])] of haku-synonyymit.tsv for the language (the rows the search reads, haku.load_synonyms);
    one-letter symbols are left out, a letter would match every text."""
    path = path or SYNONYMS
    ln = "en" if lang == "en" else "fi"
    rows = [l.split("\t") for l in path.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")] if path.is_file() else []
    return [(c[1].strip().lower(), [v.strip().lower() for v in c[2].split(",") if len(v.strip()) > 1])
            for c in rows if len(c) >= 3 and c[0] in (ln, "*", lang) and len(c[1].strip()) > 1]


def search_words(lang, cid, texts):
    """The lowercase text a tile is searched in: texts plus the chapter's learning goals and glossary terms of the language
    (content/<lang>/…, nothing when the language lacks them) and the synonym keys whose equivalents occur."""
    folder = courses.ROOT / "content" / lang / cid.split("-")[0].upper() / cid
    texts = list(texts)
    for name, key in (("inquiry.json", "learn"), ("meta.json", "glossary")):
        f = folder / name
        if f.is_file(): texts += json.loads(f.read_text(encoding="utf-8")).get(key) or []
    words = courses.plain_tex(" ".join(str(t) for t in texts)).replace("\u00ad", "").lower()
    words += "".join(f" {w}" for w, eq in synonyms(lang) if any(v in words for v in eq))
    return words


def picture(T, cid, title, up):
    """The <img> of a chapter's preview picture, "" when there is none; up leads from the page to site/."""
    if not (PICTURES / f"{cid}.webp").is_file(): return ""
    alt = esc(T("simulaatiot.kuva_alt", title=courses.plain_tex(title)))
    return f'<img src="{up}{PUBLISHED}/{cid}.webp" alt="{alt}" width="480" height="320" loading="lazy" decoding="async">'


def options(values):
    return "".join(f'<option value="{esc(v)}">{esc(t)}</option>' for v, t in values)


def filter_form(T, mods):
    """The search field and the two selects (the investigation bank's form, investigations.py bank); hidden until invfilter.js runs."""
    def field(name, label, inner):
        return (f'<div class="bank-field"><label for="bank-{name}">{esc(label)}</label><select id="bank-{name}" name="{name}">'
                f'<option value="">{esc(T("investigation.filter_all"))}</option>{inner}</select></div>')
    topics = "".join(f'<optgroup label="{esc(m["code"])}">{options(dict(m["themes"].values()).items())}</optgroup>' for m in mods if m["themes"])
    return (f'<form class="bank-filter sim-filter" id="bank-filter" hidden role="search" aria-label="{esc(T("simulaatiot.filter_label"))}">'
            f'<div class="bank-field bank-search"><label for="bank-q">{esc(T("simulaatiot.filter_search"))}</label>'
            f'<input id="bank-q" name="q" type="search" autocomplete="off"></div>'
            + field("module", T("simulaatiot.filter_module"), options((m["code"], f'{m["code"]} {courses.plain_tex(m["title"])}') for m in mods))
            + field("theme", T("investigation.filter_topic"), topics)
            + f'<button type="reset" class="bank-reset">{esc(T("investigation.filter_reset"))}</button>'
            f'<p class="bank-count" id="bank-count" aria-live="polite" data-template="{esc(T("simulaatiot.filter_count"))}"></p></form>'
            f'<p class="bank-none" id="bank-none" hidden>{esc(T("simulaatiot.filter_none"))}</p>')


def body(T, mods, up=""):
    """The page's <main> content: heading, lead, the filter, a row of module links (codes only), one tile grid per module
    and the filter's script (invfilter.js)."""
    nav = "".join(f'<li><a href="#{esc(m["code"])}">{esc(m["code"])}</a></li>' for m in mods)
    secs = ""
    for m in mods:
        code, tiles = esc(m["code"]), ""
        for n, title, cid in m["tiles"]:
            theme, theme_title = m["themes"].get(cid, ("", ""))
            words = search_words(getattr(T, "lang", "fi"), cid, (title, m["code"], m["title"], theme_title))
            tiles += cardgrid.card(esc(T("site.chapter_n", n=n)), esc(title), f"{cid}.html#{ANCHOR}", svg=picture(T, cid, title, up), cls=" bank-item",
                                   attrs=f' data-topic="{code}" data-module="{code}" data-theme="{esc(theme)}" data-words="{esc(words)}"')
        secs += (f'<section class="kaava-moduuli sim-moduuli" id="{code}" data-topic-label="{code}" aria-labelledby="h-{code}">'
                 f'<h2 id="h-{code}"><span class="mod-code">{code}</span> {esc(m["title"])}</h2>'
                 f'{cardgrid.grid(tiles)}</section>')
    return (f'<h1>{esc(T("simulaatiot.title"))}</h1><p class="lead">{esc(T("simulaatiot.lead"))}</p>'
            + filter_form(T, mods) +
            f'<nav class="kaava-nav" aria-label="{esc(T("site.modules"))}"><ul>{nav}</ul></nav>'
            f'<div id="bank-list">{secs}</div><script src="invfilter.js"></script>')


if __name__ == "__main__":
    ids = sim_ids(courses.lessons())
    from collections import Counter
    print(sorted(Counter(i.split("-")[0].upper() for i in ids).items()), len(ids), "simulations")
