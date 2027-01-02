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
                                        "ratkaisu": ["step 1", ..., "step 7"], "sn_huomautus": true (optional),
                                        "vaihtoehdot": { "<option id>": "label" }       (a `valinta` variant: one label per option, placeholders allowed),
                                        "kuva_alt": "..." (required where the variant has a `kuva`, in every language, and only there) } },
      "virheet": { "<error id>": "feedback" } }

  python scripts/rutiini_sivu.py check     the text files against their templates (every variant, context and error has its text)
"""
import concurrent.futures, hashlib, json, multiprocessing, os, pathlib, re, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rutiini, mathlayout

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT_KEYS = ("title", "new", "counter", "sn_note", "clear")      # lang/<lang>.json "rutiini" (T1-T3, T6, T7; the others are existing texts)
JS_KEYS = ("correct", "check_number", "check_near", "check_magnitude", "check_mistake_sign", "check_mistake_magnitude", "check_mistake_time",
           "check_mistake_kelvin", "check_mistake_unit", "check_mistake_dim", "check_unit_unknown", "check_retry", "check_give_up")   # the existing texts of the answer check (lang/<lang>.json "js"), used as they are
LANGS = ("fi", "en", "fi-easy")
KEEP = 20                         # the counter looks at the last twenty tasks (decision 6)


def page_name(code):
    return f"{code}-rutiinit.html"


def storage_key(code):
    return f"ruukkilabra:{code.lower()}-rutiinit"          # fy1-... : the whole-work file carries it with the module's own keys (kaikki.js, padstore.js)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


# ---------------------------------------------------------------------------------------- the review gate (work queue 46.3, plan part 9)
def review_dir(code, tid, root=None):
    """The folder of a template's reviews: content/fi/<COURSE>/rutiinit/<template id>/, the reports in its review/ (science.md, pedagogy.md,
    visual.md; reviews.report). A template is one item for all three languages, so its reports sit with the Finnish texts."""
    return pathlib.Path(root or ROOT / "content") / "fi" / code / "rutiinit" / tid


def fingerprint_files(code, tid, root=None, text_root=None):
    """[(name, path)] of everything the reviews judge: the template, its three language files, the unit table (plan part 9)."""
    base = pathlib.Path(root) if root else rutiini.RUTIINIT
    return ([(f"{code}/{tid}.json", base / code / f"{tid}.json")]
            + [(f"{l}/{tid}.json", texts_file(code, l, tid, text_root)) for l in LANGS]
            + [("yksikot.json", rutiini.UNITS_FILE)])


def content_hash(code, tid, root=None, text_root=None):
    """The fingerprint: template + the three language files + yksikot.json + the generator version. Any change to one of them stales all three
    reviews; a missing language file is part of the fingerprint as absent (the reviews cannot pass on it: see status)."""
    import hashlib
    from reviews import normalized
    h = hashlib.sha256(f"generator {rutiini.VERSION}".encode() + b"\0")
    for name, path in fingerprint_files(code, tid, root, text_root):
        data = path.read_text(encoding="utf-8") if path.is_file() else None
        h.update(name.encode() + b"\0" + (b"-" if data is None else normalized(data, path.name).encode()) + b"\0")
    return h.hexdigest()[:16]


def status(code, tid, root=None, text_root=None):
    """{'state': reviewed|draft, 'hash', 'reports': {science|pedagogy|visual: PASS|FAIL|stale|missing}, 'baseline'}: reviews.item_status
    (all three reviewers must have passed this very fingerprint). A template that lacks a language file is never reviewed."""
    from reviews import item_status
    s = item_status("rutiini", tid, "fi", review_dir(code, tid, text_root), content_hash(code, tid, root, text_root))
    if any(not p.is_file() for n, p in fingerprint_files(code, tid, root, text_root)[1:-1]): s = dict(s, state="draft")
    return s


def published(code, root=None, text_root=None):
    """(template ids that may be published, [(id, why not)]): only the templates whose three reviews are PASS for the current fingerprint."""
    ok, left = [], []
    for tpl, _ in templates(code, root):
        s = status(code, tpl["id"], root, text_root)
        if s["state"] == "reviewed": ok.append(tpl["id"])
        else: left.append((tpl["id"], ", ".join(f"{n}={v}" for n, v in s["reports"].items() if v != "PASS") or "a language file is missing"))
    return ok, left


def templates(code, root=None):
    """[(template dict, path)] of the course, in file order."""
    base = pathlib.Path(root) if root else rutiini.RUTIINIT
    return [(rutiini.load(p), p) for p in sorted((base / code).glob("*.json"))] if (base / code).is_dir() else []


def texts_file(code, lang, tid, root=None):
    return pathlib.Path(root or ROOT / "content") / lang / code / "rutiinit" / f"{tid}.json"


def load_texts(code, lang, tid, root=None):
    f = texts_file(code, lang, tid, root)
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None


def per_context(text, ctx):
    """A text field's values: one for every context when it is a {context id or "*": value} object (125.3), else the value itself."""
    return [text.get(c, text.get("*")) for c in ctx] if isinstance(text, dict) else [text]


def _steps(ratkaisu):
    if isinstance(ratkaisu, dict): return {c: [step_parts(x) for x in v] for c, v in ratkaisu.items()}
    return [step_parts(x) for x in ratkaisu]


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
        if not all(isinstance(q, str) and q.strip() for q in per_context(t.get("kysymys", ""), ctx)): out.append(f"{tpl['id']}/{v['id']}: kysymys missing")
        if v.get("tyyppi") == "valinta":
            labels = t.get("vaihtoehdot") or {}
            ids = [o["id"] for o in v["vaihtoehdot"]]
            if set(labels) != set(ids) or not all(isinstance(x, str) and x.strip() for x in labels.values()): out.append(f"{tpl['id']}/{v['id']}: vaihtoehdot must give one label for each of {ids}")
            for o in v["vaihtoehdot"]:
                if o.get("virhe") and o["virhe"] not in txt.get("virheet", {}): out.append(f"{tpl['id']}/{v['id']}: no feedback for the error {o['virhe']}")
        elif t.get("vaihtoehdot"): out.append(f"{tpl['id']}/{v['id']}: vaihtoehdot in a variant that is not a choice")
        has_alt = bool(str(t.get("kuva_alt", "")).strip())
        if v.get("kuva") and not has_alt: out.append(f"{tpl['id']}/{v['id']}: kuva_alt missing (the alt text of the picture is required in every language)")
        if has_alt and not v.get("kuva"): out.append(f"{tpl['id']}/{v['id']}: kuva_alt but the variant has no kuva")
        steps = t.get("ratkaisu")
        if not all(isinstance(x, list) and len(x) == 7 and all(isinstance(s, str) and s.strip() for s in x) for x in per_context(steps, ctx)):
            out.append(f"{tpl['id']}/{v['id']}: ratkaisu must have the seven steps of rule 7")
        names_here = set(v["muuttujat"]) | set(v.get("vakiot") or {})
        taken = sorted(names_here & {"a", "sn"})
        if taken: out.append(f"{tpl['id']}/{v['id']}: a variable may not be named {taken}: {{{{a}}}} and {{{{sn}}}} are the answer's")
        known = names_here | {"a", "sn"}
        blob = json.dumps(t, ensure_ascii=False)
        import re
        bad = sorted(set(re.findall(r"\{\{(\w+)\}\}", blob)) - known)
        if re.search(r"\\\\text\{[^}]*[\u00b7\u22c5]", blob): out.append(f"{tpl['id']}/{v['id']}: a middle dot inside \\text{{...}} is drawn as a red macro; write \\text{{J}}\\cdot\\text{{K}}")
        if bad: out.append(f"{tpl['id']}/{v['id']}: placeholders that name nothing: {bad}")
        for e in v.get("virheet", []):
            if e["id"] not in txt.get("virheet", {}): out.append(f"{tpl['id']}/{v['id']}: no feedback for the error {e['id']}")
    return out


_TABLES = {}   # template content -> its table: generating one takes seconds (rutiini.make_instance) and the table is the same in every language (46.9: FY9 and three languages)


def table_json(tpl):
    """The instance table of a template in the compact form the script reads: per variant its answer unit, check and rows
    [context, {variable: value}, answer, sn, [[error id, value], ...]]. Memoised by the template's content, and on disk (_cache_file)."""
    key = _key(tpl)
    if key not in _TABLES: _TABLES[key] = _cached(tpl)
    return _TABLES[key]


def _key(tpl):
    return json.dumps(tpl, sort_keys=True, ensure_ascii=False, default=str)


def _cache_file(tpl):
    """Where this template's table is kept between builds: a site build made each table again, and with 150 templates that took tens of minutes
    in every build, also in the temporary roots the tests build. The name is a hash of everything the table is made from (the template, the unit
    table, the generator and this module, the picture sizes), so a change to any of them gives a new file."""
    h = hashlib.sha256(_key(tpl).encode())
    for f in (rutiini.UNITS_FILE, rutiini.__file__, __file__): h.update(pathlib.Path(f).read_bytes())
    h.update(json.dumps([rutiini.picture(v, tpl["kurssi"]) for v in tpl["varianttia"]], sort_keys=True, default=str).encode())
    return pathlib.Path(tempfile.gettempdir()) / "ruukkilabra-rutiini" / f"{h.hexdigest()}.json"


def _cached(tpl):
    f = _cache_file(tpl)
    try: return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError): pass
    table = _table_json(tpl)
    f.parent.mkdir(parents=True, exist_ok=True)
    part = f.with_name(f"{f.stem}.{os.getpid()}.part")
    part.write_text(json.dumps(table, ensure_ascii=False), encoding="utf-8"); os.replace(part, f)   # whole or not at all
    return json.loads(f.read_text(encoding="utf-8"))   # the same shape whether it was made now or read back


def prewarm(codes, root=None):
    """Makes the tables of the courses' publishable templates one per process, before the pages are written one after another."""
    todo = []
    for code in codes:
        ok = set(published(code, root)[0])
        todo += [tpl for tpl, _ in templates(code, root) if tpl["id"] in ok and _key(tpl) not in _TABLES]
    workers = min(len(todo), os.cpu_count() or 1)
    if workers > 1 and "fork" in multiprocessing.get_all_start_methods():
        with concurrent.futures.ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
            for tpl, table in zip(todo, pool.map(_cached, todo)): _TABLES[_key(tpl)] = table


def _table_json(tpl):
    units = rutiini.Units(rutiini.UNITS_FILE)
    table, _ = rutiini.build(tpl, units)
    out = []
    for v in table["variantit"]:
        d = {"id": v["variantti"], "paino": v["paino"], "tarkistus": v["tarkistus"], "yksikko": v["yksikko"],
             "rivit": [[i["k"], i["p"], i["a"], i["sn"], [[m["id"], m["a"]] for m in i["m"]]] for i in v["ilmentymat"]]}
        if v.get("tyyppi") == "valinta": d["vaihtoehdot"] = v["vaihtoehdot"]       # [[option id, error id or null], ...]; the row's answer is an option id
        if v.get("kuva"): d["kuva"] = [v["kuva"]["src"], v["kuva"]["w"], v["kuva"]["h"]]   # the picture is the same in every language; its alt text is the variant's `kuva_alt`
        if v.get("nappaimisto"): d["nappaimisto"] = v["nappaimisto"]      # "teksti": the answer may need an e (125.3), which the decimal keypad lacks
        out.append(d)
    return out


def english_ref(ref):
    stem, ext = ref.rsplit(".", 1)
    return f"{stem}.en.{ext}"


def lang_picture(pic, lang):
    """The picture a language's page shows: a picture with words has an English version <name>.en.<ext> beside it (101.1a)."""
    if lang != "en": return pic
    ref = english_ref(pic["src"])
    f = rutiini.PICS / ref[len("pics/"):]
    if not f.is_file(): return pic
    w, h = rutiini.image_info(f)
    return {"src": ref, "w": w, "h": h}


def pictures(code, root=None):
    """The picture files (pics/<course>/<file>) the course's templates use, with their English versions, for build.py to copy."""
    refs = {v["kuva"] for tpl, _ in templates(code, root) for v in tpl["varianttia"] if v.get("kuva")}
    return sorted(refs | {english_ref(r) for r in refs if (rutiini.PICS / english_ref(r)[len("pics/"):]).is_file()})


SHORT_MAX = 34   # a formula of fewer characters (with each {{value}} as five) stays in the sentence: the formula of a step, `E_\\text{p}=\\tfrac12kx^2`
_FORMULA = re.compile(r"(\$[^$\n]+?\$)")


def _stack_sums(tex):
    """`\\dfrac{a+b+c+d}{n}` with a sum of four terms or more -> the numerator on two lines (`\\substack`); a fraction cannot wrap, so a long mean
    would run off a phone's screen. Returns tex unchanged when no numerator needs it."""
    out, i = "", 0
    while True:
        j = tex.find("\\dfrac{", i)
        if j < 0: return out + tex[i:]
        k = j + len("\\dfrac{"); depth, terms, last = 1, [], k
        while k < len(tex) and depth:
            c = tex[k]
            if c == "\\": k += 2; continue
            if c == "{": depth += 1
            elif c == "}": depth -= 1
            elif c == "+" and depth == 1: terms.append(tex[last:k]); last = k + 1
            k += 1
        terms.append(tex[last:k - 1])
        if len(terms) >= 4 and "\\left" not in tex[j:k]:
            h = (len(terms) + 1) // 2
            body = "+".join(t.strip() for t in terms[:h]) + "\\\\ {}+" + "+".join(t.strip() for t in terms[h:])
            out += tex[i:j] + "\\dfrac{\\substack{" + body + "}}"
        else: out += tex[i:k]
        i = k


_LEADING_PUNCT = re.compile(r"[.,;:]+(?=\s|$)")


LINE_MAX = 20   # visible characters (mathlayout.vis_len): a formula this narrow fits a line of the solution box at 360 px and stays in its sentence (101.1a)
_IMPLIES = re.compile(r"(?:\\ )?\s*\\Rightarrow(?![A-Za-z])\s*(?:\\ )?")


def _rows(tex):
    """The rows of a calculation; what follows \\Rightarrow is a row of its own, "P = E/t" / "⇒ t = E/P", never "⇒ t" / "= E/P", which lines
    the result up under P as if it continued P's equality (101.1a)."""
    head, *rest = _IMPLIES.split(tex)
    rows = mathlayout.chain_rows(head.strip())
    return rows and rows + [("", "\\Rightarrow " + r.strip()) for r in rest]


def step_parts(step):
    """A model-solution step as the parts the page draws: a text, or {"h": html} for a long calculation as the rows of scripts/mathlayout.py
    (the same `eq-chain` the lesson pages use, so a long chain wraps on a phone instead of overflowing; 46.9, FY9's chains at 390 px). The formula
    is judged with its {{placeholders}} as five characters, since the values are drawn in the browser. A step with no long formula stays a string."""
    out, long_ = [], False
    parts = _FORMULA.split(step)
    sole = not re.sub(r"\*\*[^*]*\*\*|\$[^$]+\$|[\s.,;:]", "", step) and len(_FORMULA.findall(step)) == 1   # the step is its label and one formula
    for i, part in enumerate(parts):
        if part.startswith("$") and part.endswith("$") and len(part) > 2 and "\\begin{" not in part:   # an aligned block is broken into rows by its writer
            tex = part[1:-1]
            drawn = re.sub(r"\{\{\w+\}\}", "00000", tex)
            rows = _rows(tex) if len(drawn) >= SHORT_MAX and (sole or mathlayout.vis_len(drawn) > LINE_MAX) else None   # any calculation with a left side, not only mathlayout.is_long's: the values drawn later are longer than the placeholders
            if rows and rows[0][0]:
                mark = _LEADING_PUNCT.match(parts[i + 1]) if i + 1 < len(parts) else None
                if mark:                                             # the sentence mark goes inside the last row, never alone under the box (101.1a)
                    rows[-1] = (rows[-1][0], rows[-1][1] + "\\text{" + mark.group() + "}")
                    parts[i + 1] = parts[i + 1][mark.end():]
                wide = mathlayout.chain_html(rows)
                stacked = [(a, _stack_sums(b)) for a, b in rows]
                html = wide if stacked == rows else (wide.replace('class="eq-chain', 'class="eq-chain mj-wide', 1)
                                                     + mathlayout.chain_html(stacked).replace('class="eq-chain', 'class="eq-chain mj-narrow', 1))
                out.append({"h": html}); long_ = True; continue
        if out and isinstance(out[-1], str): out[-1] += part
        else: out.append(part)
    if not long_: return step
    return [x for x in out if x != ""]


def data(code, lang, T, tpls=None, root=None, text_root=None, gate=False, up=""):
    """The JSON the page carries, or None when this language has no text for any template of the course. With gate (build.py) only the templates
    whose three reviews pass for the current fingerprint are on the page (46.3); a page with none is not built."""
    cards = []
    ok = set(published(code, root, text_root)[0]) if gate else None
    for tpl, _ in (tpls if tpls is not None else templates(code, root)):
        if ok is not None and tpl["id"] not in ok: continue
        txt = load_texts(code, lang, tpl["id"], text_root)
        if txt is None: continue
        table = table_json(tpl)
        if lang == "en":
            table = [dict(v, kuva=list(lang_picture(dict(zip(("src", "w", "h"), v["kuva"])), lang).values())) if v.get("kuva") else v for v in table]
        cards.append({"id": tpl["id"], "nimi": txt["nimi"], "varianttia": table, "tekstit": {k: dict(v, ratkaisu=_steps(v["ratkaisu"])) if "ratkaisu" in v else v for k, v in txt["variantit"].items()}, "virheet": txt.get("virheet", {})})
    if not cards: return None
    js = {k: T("js." + k) for k in JS_KEYS}
    note = T("js.teacher_mode")     # lesson.js's note on ?ratkaisut=1, read from "fl-strings" as on a lesson page (work queue 125.3)
    ui = {k: T("rutiini." + k) for k in TEXT_KEYS}
    ui.update(check=T("lesson.check"), solution=T("lesson.solution"))
    return {"v": 1, "lang": lang, "up": up, "key": storage_key(code), "keep": KEEP, "js": js, "t": ui, "cards": cards, "note": note}


# Chapters that link to the course's routine page (work queue 46.6, teacher's decision 10 of the plan, T4): FY1 chapters fy1-2 and fy1-5...fy1-7 only,
# although a template's `luvut` names more (fy1-1, fy1-3); a chapter outside the list gets no link until the teacher says so. FY2: B 531 (101.1a).
LINK_LUVUT = {"KE1": tuple(f"ke1-{n}" for n in range(1, 9)),   # 125.3: every chapter; a link only where a template on the page names it
              "FY1": ("fy1-2", "fy1-5", "fy1-6", "fy1-7"), "FY2": ("fy2-3", "fy2-4", "fy2-5", "fy2-7", "fy2-8"),
              **{f"FY{m}": tuple(f"fy{m}-{n}" for n in range(1, 18)) for m in range(3, 9)}}   # 103.1: every chapter; a link only where a template on the page names it


def lesson_links(code, d, tpls=None, root=None):
    """{lesson id: [(template id, skill name)]} for the chapters of LINK_LUVUT that a published template of the page names in `luvut`
    (d is data(...gate=True)'s result, so only the templates on the page; the order is the page's)."""
    if not d: return {}
    names = {c["id"]: c["nimi"] for c in d["cards"]}
    out = {}
    for tpl, _ in (tpls if tpls is not None else templates(code, root)):
        if tpl["id"] not in names: continue
        for lid in tpl["luvut"]:
            if lid in LINK_LUVUT.get(code, ()): out.setdefault(lid, []).append((tpl["id"], names[tpl["id"]]))
    return out


def lesson_link_html(code, items, label):
    """The automatic line of a chapter page: `label` (T4) then one link per skill to its card on the course's routine page."""
    links = ", ".join(f'<a href="{page_name(code)}#r-{esc(tid)}">{esc(nimi)}</a>' for tid, nimi in items)
    return f'<p class="rutiini-linkki">{esc(label)} {links}</p>'


def page_body(code, d):
    cards = "".join(f'<section class="rutiini-kortti" data-id="{esc(c["id"])}" aria-labelledby="r-{esc(c["id"])}"><h2 id="r-{esc(c["id"])}">{esc(c["nimi"])}</h2>'
                    f'<div class="rutiini-tehtava"></div></section>' for c in d["cards"])
    blob = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    strings = json.dumps({"js": {"teacher_mode": d.get("note", "teacher_mode")}}, ensure_ascii=False).replace("</", "<\\/")
    return (f'<div class="rutiini"><h1 class="visually-hidden">{esc(d["t"]["title"])}</h1>{cards}<p class="rutiini-tyhjenna" hidden><button type="button" id="rutiini-tyhjenna">{esc(d["t"]["clear"])}</button></p></div>'
            f'<script id="rutiini-data" type="application/json">{blob}</script>'
            f'<script id="fl-strings" type="application/json">{strings}</script>')


def add_scripts(html, up=""):
    """KaTeX and templates/rutiini.js on the finished page (build.py page() adds KaTeX only for a page whose body already holds a formula).
    `up` is the prefix of the shared assets that build.py's rebase() gave the page's own links: "" for Finnish, "../" for site/<lang>/ (46.4: the
    page is finished after rebase(), so the added links and the stylesheet to find carry the prefix themselves)."""
    html = html.replace(f'<link rel="stylesheet" href="{up}site.css">', f'<link rel="stylesheet" href="{up}vendor/katex/katex.min.css">\n<link rel="stylesheet" href="{up}site.css">', 1)
    return html.replace("</body>", f'<script src="{up}vendor/katex/katex.min.js"></script><script src="{up}vendor/katex/contrib/auto-render.min.js"></script>'
                        f'<script src="{up}virhe.js"></script><script src="{up}lesson.js"></script><script src="{up}rutiini.js"></script>\n</body>', 1)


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


def report_problems(root=None, text_root=None):
    """verify: every report of every template is well formed (reviews.report raises on a malformed one)."""
    from reviews import report
    out = []
    base = pathlib.Path(root) if root else rutiini.RUTIINIT
    for sub in sorted(p for p in base.iterdir() if p.is_dir() and not p.name.startswith("_")) if base.is_dir() else []:
        for tpl, _ in templates(sub.name, root):
            for name in ("science", "pedagogy", "visual"):
                try: report(review_dir(sub.name, tpl["id"], text_root), name)
                except ValueError as e: out.append(str(e))
    return out


if __name__ == "__main__":
    if sys.argv[1:2] in (["hash"], ["status"]) and len(sys.argv) > 2:
        code = sys.argv[2]
        ids = sys.argv[3:] or [t["id"] for t, _ in templates(code)]
        for i in ids: print(content_hash(code, i) if sys.argv[1] == "hash" else f"{i}: {status(code, i)['state']} ({', '.join(f'{n}={v}' for n, v in status(code, i)['reports'].items())})")
        sys.exit(0)
    if sys.argv[1:] != ["check"]: sys.exit(__doc__)
    errs = check() + report_problems()
    print("\n".join(errs) if errs else "rutiini_sivu: ok")
    sys.exit(1 if errs else 0)
