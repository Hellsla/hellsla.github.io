#!/usr/bin/env python3
"""The Virtapiirilabra page (work queue 72.2; teacher 2026-12-22, B 561: a page of its own, `virtapiirilabra.html`, with a tile on the FY6 course page).

The lab's code is templates/virtapiirilabra/ (model.js, lab.js, lab.css), its texts are lang/<lang>.json "sims.virtapiirilabra" (the lab)
and "virtapiirilabra" (the page). The page is published only when all three reviewers have passed the current fingerprint, which covers
those files and the two text blocks in every language; reports in templates/virtapiirilabra/review/.

  python scripts/virtapiirilabra.py hash | status
"""
import hashlib, html, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import i18n

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "templates" / "virtapiirilabra"
FILES = ("model.js", "lab.js", "lab.css")
LANGS = ("fi", "en", "fi-easy")
PAGE = "virtapiirilabra.html"
COURSE = "FY6"
PUB = "sims/virtapiirilabra"


def texts(lang):
    if not (i18n.ROOT / "lang" / f"{lang}.json").is_file(): return {"sim": {}, "page": {}}   # (test_i18n.py builds a copy without the translations)
    s = i18n.strings(lang)
    return {"sim": s.get("sims", {}).get("virtapiirilabra", {}), "page": s.get("virtapiirilabra", {})}


def content_hash():
    h = hashlib.sha256()
    for name in FILES: h.update(name.encode() + b"\0" + (SRC / name).read_bytes() + b"\0")
    for lang in LANGS: h.update(lang.encode() + b"\0" + json.dumps(texts(lang), ensure_ascii=False, sort_keys=True).encode() + b"\0")
    return h.hexdigest()[:12]


def status():
    from reviews import item_status
    return item_status("labra", "virtapiirilabra", "fi", SRC, content_hash())


def published(): return status()["state"] == "reviewed"


def add_scripts(page_html, up=""):
    """The lab's style in the head and its scripts after KaTeX (page() adds KaTeX at the end of the body)."""
    page_html = page_html.replace(f'<link rel="stylesheet" href="{up}site.css">', f'<link rel="stylesheet" href="{up}site.css">\n<link rel="stylesheet" href="{up}{PUB}/lab.css">', 1)
    if "katex.min.js" not in page_html:
        page_html = page_html.replace('<link rel="stylesheet" href="', f'<link rel="stylesheet" href="{up}vendor/katex/katex.min.css">\n<link rel="stylesheet" href="', 1)
        page_html = page_html.replace("</body>", f'<script src="{up}vendor/katex/katex.min.js"></script><script src="{up}vendor/katex/contrib/auto-render.min.js"></script>\n</body>', 1)
    return page_html.replace("</body>", f'<script src="{up}{PUB}/model.js"></script><script src="{up}{PUB}/lab.js"></script>\n'
                             "<script>window.addEventListener('load',()=>renderMathInElement(document.querySelector('main'),{delimiters:[{left:'$',right:'$',display:false}],ignoredClasses:['vl'],throwOnError:false}))</script>\n</body>", 1)


def body(lang):
    t = texts(lang)["page"]
    esc = lambda s: html.escape(s, quote=False)
    lists = "".join(f'<details class="labra-more"><summary>{esc(t[h])}</summary><ul>' + "".join(f"<li>{x}</li>" for x in t[k]) + "</ul></details>"   # the items carry <em>
                    for h, k in (("howto_h", "howto"), ("model_h", "model")))
    return f'<h1>{esc(t["title"])}</h1><p class="lead">{esc(t["lead"])}</p><div id="virtapiirilabra"></div>{lists}'


if __name__ == "__main__":
    a = sys.argv[1:] or ["status"]
    if a[0] == "hash": print(content_hash())
    else: s = status(); print(f"{s['state']} {s['hash']} ({', '.join(f'{n}={v}' for n, v in s['reports'].items())})")
