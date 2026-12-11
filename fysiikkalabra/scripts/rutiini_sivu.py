#!/usr/bin/env python3
"""The page of the randomised routine exercises (work queue 46.2, PR 2; plan docs/audits/2026-12-04-satunnaistetut-harjoitukset-suunnitelma.md, parts 6, 7 and 10).

A course's page `<COURSE>-rutiinit.html` holds one card per template under `rutiinit/<COURSE>/`. The instance table
(scripts/rutiini.py, language-neutral, generated here and never committed) and the texts of the language
(`content/<lang>/<COURSE>/rutiinit/<template id>.json`) go into the page as JSON; templates/rutiini.js draws a row, formats
it and fills `form.check`. The browser calculates no physics (decision 1) and sends nothing anywhere.

Text file of a language (placeholders `{{name}}`: a variable of the template, `a` the answer, `sn` the significant digits of the answer;
a number is written in the language's own way, so the author puts the dollar signs and the unit around it: `$ {{v}}\\,\\text{km/h}$`):

    { "v": 1, "nimi": "...",
      "variantit": { "<variant id>": { "tilanne": "..." | { "<context id>": "...", "*": "..." }, "kysymys": "...",
                                        "ratkaisu": ["step 1", ..., "step 7"], "sn_huomautus": true (optional) } },
      "virheet": { "<error id>": "feedback" } }

  python scripts/rutiini_sivu.py check     the text files against their templates (every variant, context and error has its text)
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rutiini

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT_KEYS = ("title", "new", "counter", "sn_note", "clear")      # lang/<lang>.json "rutiini" (T1-T3, T6, T7; the others are existing texts)
JS_KEYS = ("correct", "check_number", "check_near", "check_magnitude", "check_mistake_sign", "check_mistake_magnitude", "check_mistake_time",
           "check_mistake_kelvin", "check_retry", "check_give_up")   # the existing texts of the answer check (lang/<lang>.json "js"), used as they are
KEEP = 20                         # the counter looks at the last twenty tasks (decision 6)


def page_name(code):
    return f"{code}-rutiinit.html"


def storage_key(code):
    return f"ruukkilabra:{code.lower()}-rutiinit"          # fy1-... : the whole-work file carries it with the module's own keys (kaikki.js, padstore.js)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def templates(code, root=None):
    """[(template dict, path)] of the course, in file order."""
    base = pathlib.Path(root) if root else rutiini.RUTIINIT
    return [(rutiini.load(p), p) for p in sorted((base / code).glob("*.json"))] if (base / code).is_dir() else []


def texts_file(code, lang, tid, root=None):
    return pathlib.Path(root or ROOT / "content") / lang / code / "rutiinit" / f"{tid}.json"


def load_texts(code, lang, tid, root=None):
    f = texts_file(code, lang, tid, root)
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None


def problems(tpl, txt):
    """What the text file lacks or has too much of, against its template."""
    out = []
    if not isinstance(txt, dict) or txt.get("v") != 1 or not str(txt.get("nimi", "")).strip(): return [f"{tpl['id']}: v 1 and nimi are required"]
    names = {x["id"] for x in tpl["varianttia"]}
    extra = set(txt.get("variantit", {})) - names
    if extra: out.append(f"{tpl['id']}: text for a variant the template does not have: {sorted(extra)}")
    for v in tpl["varianttia"]:
        t = txt.get("variantit", {}).get(v["id"])
        if not t: out.append(f"{tpl['id']}/{v['id']}: no text"); continue
        sit = t.get("tilanne")
        ctx = [c["id"] for c in v["kontekstit"]]
        if isinstance(sit, dict):
            missing = [c for c in ctx if c not in sit and "*" not in sit]
            if missing: out.append(f"{tpl['id']}/{v['id']}: no tilanne for the contexts {missing}")
        elif not (isinstance(sit, str) and sit.strip()): out.append(f"{tpl['id']}/{v['id']}: tilanne missing")
        if not str(t.get("kysymys", "")).strip(): out.append(f"{tpl['id']}/{v['id']}: kysymys missing")
        steps = t.get("ratkaisu")
        if not (isinstance(steps, list) and len(steps) == 7 and all(isinstance(s, str) and s.strip() for s in steps)):
            out.append(f"{tpl['id']}/{v['id']}: ratkaisu must have the seven steps of rule 7")
        known = set(v["muuttujat"]) | {"a", "sn"}
        blob = json.dumps(t, ensure_ascii=False)
        import re
        bad = sorted(set(re.findall(r"\{\{(\w+)\}\}", blob)) - known)
        if bad: out.append(f"{tpl['id']}/{v['id']}: placeholders that name nothing: {bad}")
        for e in v.get("virheet", []):
            if e["id"] not in txt.get("virheet", {}): out.append(f"{tpl['id']}/{v['id']}: no feedback for the error {e['id']}")
    return out


def table_json(tpl):
    """The instance table of a template in the compact form the script reads: per variant its answer unit, check and rows
    [context, {variable: value}, answer, sn, [[error id, value], ...]]."""
    units = rutiini.Units(rutiini.UNITS_FILE)
    table, _ = rutiini.build(tpl, units)
    return [{"id": v["variantti"], "paino": v["paino"], "tarkistus": v["tarkistus"], "yksikko": v["yksikko"],
             "rivit": [[i["k"], i["p"], i["a"], i["sn"], [[m["id"], m["a"]] for m in i["m"]]] for i in v["ilmentymat"]]} for v in table["variantit"]]


def data(code, lang, T, tpls=None, root=None, text_root=None):
    """The JSON the page carries, or None when this language has no text for any template of the course."""
    cards = []
    for tpl, _ in (tpls if tpls is not None else templates(code, root)):
        txt = load_texts(code, lang, tpl["id"], text_root)
        if txt is None: continue
        cards.append({"id": tpl["id"], "nimi": txt["nimi"], "varianttia": table_json(tpl), "tekstit": txt["variantit"], "virheet": txt.get("virheet", {})})
    if not cards: return None
    js = {k: T("js." + k) for k in JS_KEYS}
    ui = {k: T("rutiini." + k) for k in TEXT_KEYS}
    ui.update(check=T("lesson.check"), solution=T("lesson.solution"))
    return {"v": 1, "lang": lang, "key": storage_key(code), "keep": KEEP, "js": js, "t": ui, "cards": cards}


def page_body(code, d):
    cards = "".join(f'<section class="rutiini-kortti" data-id="{esc(c["id"])}" aria-labelledby="r-{esc(c["id"])}"><h2 id="r-{esc(c["id"])}">{esc(c["nimi"])}</h2>'
                    f'<div class="rutiini-tehtava"></div></section>' for c in d["cards"])
    blob = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (f'<div class="rutiini">{cards}<p class="rutiini-tyhjenna" hidden><button type="button" id="rutiini-tyhjenna">{esc(d["t"]["clear"])}</button></p></div>'
            f'<script id="rutiini-data" type="application/json">{blob}</script>')


def add_scripts(html):
    """KaTeX and templates/rutiini.js on the finished page (build.py page() adds KaTeX only for a page whose body already holds a formula)."""
    html = html.replace('<link rel="stylesheet" href="site.css">', '<link rel="stylesheet" href="vendor/katex/katex.min.css">\n<link rel="stylesheet" href="site.css">', 1)
    return html.replace("</body>", '<script src="vendor/katex/katex.min.js"></script><script src="vendor/katex/contrib/auto-render.min.js"></script>'
                        '<script src="virhe.js"></script><script src="rutiini.js"></script>\n</body>', 1)


def check(root=None, text_root=None):
    out = []
    base = pathlib.Path(root) if root else rutiini.RUTIINIT
    for sub in sorted(p for p in base.iterdir() if p.is_dir() and not p.name.startswith("_")) if base.is_dir() else []:
        for tpl, _ in templates(sub.name, root):
            for lang in ("fi", "en", "fi-easy"):
                txt = load_texts(sub.name, lang, tpl["id"], text_root)
                if txt is not None: out += [f"{lang}: {p}" for p in problems(tpl, txt)]
            if load_texts(sub.name, "fi", tpl["id"], text_root) is None: out.append(f"{tpl['id']}: no Finnish text file")
    return out


if __name__ == "__main__":
    if sys.argv[1:] != ["check"]: sys.exit(__doc__)
    errs = check()
    print("\n".join(errs) if errs else "rutiini_sivu: ok")
    sys.exit(1 if errs else 0)
