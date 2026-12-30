"""LUMA-tutor's blocks (work queue 14): what LUMA-tutor's pages are made of, in the shared block library (scripts/jaksot.py:
lohko, draw, and its section, list, menu and outside link). scripts/lumatutor.py composes each page as a list of these
from jaksot/lumatutor/ and draws none of it."""
import re, sys, pathlib
from urllib.parse import quote
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot
from lumatutor import (LINK, PAGE, SECTION_IDS, TOOLS, big, climate, csv_text, decade_means, decades_text, draw, duration_key,
                       esc, fill, figure_module, icon, lesson_links, lessons_label, num, section_of, tl_time, tokens, ws_page)


def ul(items, cls=""): return jaksot._ul(items, cls, text=tx)


def ext_link(d, title, url): return jaksot._ext(d["ui"], {"title": title, "url": url})


def nav(d, current):
    u = d["ui"]
    items = [(PAGE, u["nav_home"])] + [(s["page"], s["title"]) for s in d["sections"]] + [(TOOLS, u["nav_tools"])]
    return jaksot._nav("ahjo-nav kr-nav lt-nav", u["nav_label"], items, current)


def tx(s):
    """A text with its [label](href) links; LaTeX between $ stays as it is for KaTeX."""
    out, pos = [], 0
    for m in LINK.finditer(s):
        out.append(esc(s[pos:m.start()]))
        out.append(f'<a href="{esc(m.group(2))}">{esc(m.group(1))}</a>'); pos = m.end()
    return "".join(out) + esc(s[pos:])


def plain(s):
    """The same text without link markup or LaTeX dollars, for a .txt template."""
    s = LINK.sub(r"\1", s)
    return re.sub(r"\$([^$]*)\$", lambda m: re.sub(r"\\[a-z]+\{([^{}]*)\}|\\[,;]|[{}\\]", lambda k: k.group(1) or " " if k.group(0).startswith("\\") else "", m.group(1)), s)


def page_head(d, title, lead, current, eyebrow=None):
    return (f'<header class="kr-head lt-head"><p class="ahjo-eyebrow">{esc(eyebrow or d["_course_title"])}</p><h1>{esc(title)}</h1>'
            f'<p class="lead">{tx(lead)}</p></header>' + nav(d, current))


def pager(d, current):
    """Edellinen osa / Seuraava osa at a page's end, along the course's order."""
    u = d["ui"]
    order = [(PAGE, u["nav_home"])] + [(s["page"], s["title"]) for s in d["sections"]] + [(TOOLS, u["nav_tools"])]
    i = [h for h, _ in order].index(current)
    prev = order[i - 1] if i > 0 else None
    nxt = order[i + 1] if i + 1 < len(order) else None
    return ('<nav class="lt-pager" aria-label="' + esc(u["nav_label"]) + '">'
            + (f'<a class="lt-pager-prev" href="{prev[0]}"><span class="lt-pager-k">{esc(u["prev"])}</span><span>{esc(prev[1])}</span></a>' if prev else '<span></span>')
            + (f'<a class="lt-pager-next" href="{nxt[0]}"><span class="lt-pager-k">{esc(u["next"])}</span><span>{esc(nxt[1])}</span></a>' if nxt else '')
            + '</nav>')


def done_box(d, part):
    return (f'<div class="lt-done"><h2 id="valmis">{esc(part["done_h"])}</h2>'
            + '<ul class="lt-checks">' + "".join(f"<li>{tx(x)}</li>" for x in part["done"]) + '</ul></div>')


def time_box(part):
    return f'<p class="lt-time">{icon("clock")}<span><strong>{esc(part["time_h"])}.</strong> {tx(part["time"])}</span></p>'


def form_html(blocks, fig=None, extra=None):
    """A template's blocks as a printable form. Lines: '# title' (print only), '## heading', '? field', '?? field with
    room', '[ ] check', '. text', '- item', '> monospace', '= a | b | c' (a table; following '- x' are its first cells,
    none gives blank rows), '{figure:name}' (fig(name)), any other '{token}' (extra(token))."""
    out, i, items = [], 0, []
    def flush():
        if items: out.append('<ul class="lt-form-list">' + "".join(items) + '</ul>'); items.clear()
    while i < len(blocks):
        b = blocks[i]
        if b.startswith("- "):
            items.append(f"<li>{tx(b[2:])}</li>"); i += 1; continue
        flush()
        if b.startswith("## "): out.append(f'<h3 class="lt-form-h">{tx(b[3:])}</h3>')
        elif b.startswith("# "): out.append(f'<p class="lt-form-title">{tx(b[2:])}</p>')
        elif b.startswith("?? "): out.append(f'<div class="lt-field lt-field-big"><span class="lt-field-q">{tx(b[3:])}</span><span class="lt-lines" aria-hidden="true"></span></div>')
        elif b.startswith("? "): out.append(f'<div class="lt-field"><span class="lt-field-q">{tx(b[2:])}</span><span class="lt-line" aria-hidden="true"></span></div>')
        elif b.startswith("[ ] "): out.append(f'<p class="lt-check"><span class="lt-box" aria-hidden="true"></span>{tx(b[4:])}</p>')
        elif b.startswith(". "): out.append(f'<p class="lt-form-p">{tx(b[2:])}</p>')
        elif b.startswith("> "): out.append(f'<p class="lt-mono">{esc(b[2:])}</p>')
        elif b.startswith("= "):
            cols = [c.strip() for c in b[2:].split("|")]
            rows = []
            while i + 1 < len(blocks) and blocks[i + 1].startswith("- "):
                i += 1; rows.append(blocks[i][2:])
            body = "".join(f'<tr><td>{tx(r)}</td>' + "<td></td>" * (len(cols) - 1) + '</tr>' for r in rows) if rows else \
                "".join('<tr>' + "<td></td>" * len(cols) + '</tr>' for _ in range(10))
            out.append(f'<table class="lt-table{"" if rows else " lt-table-log"}"><thead><tr>' + "".join(f'<th scope="col">{tx(c)}</th>' for c in cols)
                       + f'</tr></thead><tbody>{body}</tbody></table>')
        elif b.startswith("{figure:") and fig: out.append(fig(b[8:-1]))
        elif b.startswith("{") and extra: out.append(extra(b[1:-1]))
        else: out.append(f"<p>{tx(b)}</p>")
        i += 1
    flush()
    return "".join(out)


def form_text(blocks, extra=None):
    """The same blocks as a plain text file to copy or download (no LaTeX, no links)."""
    out, i = [], 0
    while i < len(blocks):
        b = blocks[i]
        if b.startswith("## "): out += ["", b[3:].upper(), ""]
        elif b.startswith("# "): out += [plain(b[2:]).upper(), "=" * len(b[2:]), ""]
        elif b.startswith("?? "): out += [plain(b[3:]), "", "", ""]
        elif b.startswith("? "): out += [plain(b[2:]) + ": ", ""]
        elif b.startswith("[ ] "): out.append("[ ] " + plain(b[4:]))
        elif b.startswith(". "): out += [plain(b[2:]), ""]
        elif b.startswith("- "): out.append("- " + plain(b[2:]))
        elif b.startswith("> "): out += [b[2:], ""]
        elif b.startswith("= "):
            cols = [plain(c.strip()) for c in b[2:].split("|")]
            out.append(" | ".join(cols))
            rows = []
            while i + 1 < len(blocks) and blocks[i + 1].startswith("- "):
                i += 1; rows.append(plain(blocks[i][2:]))
            out += [r + " |" * (len(cols) - 1) for r in rows] or [" |" * (len(cols) - 1) for _ in range(10)]
            out.append("")
        elif b.startswith("{figure:"): pass
        elif b.startswith("{") and extra: out += [extra(b[1:-1]), ""]
        else: out.append(plain(b))
        i += 1
    return re.sub(r"\n{3,}", "\n\n\n", "\n".join(out)).strip() + "\n"


def actions(d, tid, text, filename):
    u = d["ui"]
    return (f'<div class="lt-actions"><button type="button" class="kr-btn lt-btn" data-copy="lt-txt-{tid}" data-copied="{esc(u["copied"])}" hidden>{icon("copy")}{esc(u["copy"])}</button>'
            f'<a class="kr-btn lt-btn" href="data:text/plain;charset=utf-8,{quote(text)}" download="{esc(filename)}">{icon("download")}{esc(u["download"])}</a>'
            f'<button type="button" class="kr-btn lt-btn" data-print="{tid}" hidden>{icon("print")}{esc(u["print"])}</button>'
            f'<span class="kr-copied lt-copied" role="status" aria-live="polite"></span></div>'
            f'<pre id="lt-txt-{tid}" class="lt-src" hidden>{esc(text)}</pre>')


def cards_html(blocks):
    """The question cards: a card per question under its category, to cut out."""
    out, cat = [], ""
    for b in blocks:
        if b.startswith("## "): cat = b[3:]
        elif b.startswith("- "): out.append(f'<li class="lt-qcard"><span class="lt-qcard-k">{esc(cat)}</span><span class="lt-qcard-q">{tx(b[2:])}</span></li>')
    return '<ul class="lt-qcards">' + "".join(out) + '</ul>'


def template_section(d, t):
    text = form_text(t["blocks"])
    inner = (f'<p class="lt-tpl-use"><strong>{esc(d["ui"]["template_use"])}:</strong> {tx(t["use"])}</p>' + actions(d, t["id"], text, t["file"])
             + f'<div class="lt-form">{cards_html(t["blocks"]) if t.get("cards") else form_html(t["blocks"])}</div>')
    return (f'<section class="lt-tpl lt-printable" id="{t["id"]}" aria-labelledby="h-{t["id"]}"><h2 id="h-{t["id"]}">{esc(t["title"])}</h2>{inner}</section>')


def template_ref(d, tid):
    t = next(t for t in d["tyokalut"]["templates"] if t["id"] == tid)
    text = form_text(t["blocks"])
    return (f'<div class="lt-tpl-ref"><p><a href="{TOOLS}#{tid}">{icon("notebook")}{esc(t["title"])}</a> <span class="kr-note">{esc(d["ui"]["toolkit_lead_short"])}</span></p>'
            + re.sub(r'<button type="button" class="kr-btn lt-btn" data-print=.*?</button>', "", actions(d, f"{tid}-ref", text, t["file"])) + '</div>')


def ws_meta(d, w, tax):
    u = d["ui"]
    dur = u["minutes"].replace("{n}", str(w["minutes"]))
    return ('<dl class="lt-meta">'
            f'<div><dt>{esc(u["audience"])}</dt><dd>{esc(tax["audience"][w["audience"]])}</dd></div>'
            f'<div><dt>{esc(u["topic"])}</dt><dd>{esc(tax["topic"][w["topic"]])}</dd></div>'
            f'<div><dt>{esc(u["duration"])}</dt><dd>{tx(dur)}{(" (" + esc(u["w_planned"]) + ")") if w["status"] == "idea" else ""}</dd></div>'
            f'<div><dt>{esc(u["equipment"])}</dt><dd>{esc(", ".join(tax["equipment"][e] if i == 0 else tax["equipment"][e][0].lower() + tax["equipment"][e][1:] for i, e in enumerate(w["equipment"])))}</dd></div></dl>')


def part_head(d, sid, title, lead):
    s = section_of(d, sid); i = SECTION_IDS.index(sid) + 1
    eyebrow = f'{d["_course_title"]} · {d["ui"]["part_n"].replace("{n}", str(i))} · {lessons_label(d, s["lessons"])}'
    return page_head(d, title, lead, s["page"], eyebrow)


def decades_table(d, lang):
    u = d["ui"]; rows = ""
    for k, (m, n_, a, b) in decade_means().items():
        label = u["decade_label"].replace("{d}", str(k)) if n_ == 10 else u["decade_partial"].replace("{a}", str(a)).replace("{b}", str(b))
        rows += f'<tr><th scope="row">{esc(label)}</th><td>${num(m, 2, lang, True)}\\,{{}}^\\circ\\text{{C}}$</td></tr>'
    return (f'<table class="lt-table lt-decades"><caption>{esc(u["decade_h"])}</caption><thead><tr><th scope="col">{esc(u["decade_col"])}</th>'
            f'<th scope="col">{esc(u["mean_col"])}</th></tr></thead><tbody>{rows}</tbody></table>')


# --- the blocks ------------------------------------------------------------------------------------------------------
lohko = jaksot.lohko


def _cards(cls, cards, head="h3"):
    return f'<ul class="kr-cards {cls}">' + "".join(f'<li class="kr-card"><{head}>{esc(c["title"])}</{head}><p>{tx(c["text"])}</p></li>' for c in cards) + '</ul>'


@lohko("lt-otsake")
def _page_head(b): return page_head(b["d"], b["title"], b["lead"], b["current"], b.get("eyebrow"))


@lohko("lt-osan-otsake")
def _part_head(b): return part_head(b["d"], b["id"], b["title"], b["lead"])


@lohko("lt-navi")
def _menu(b): return nav(b["d"], b["current"])


@lohko("lt-selaus")
def _pages(b): return pager(b["d"], b["current"])


@lohko("lt-valmis")
def _done(b): return done_box(b["d"], b["part"])


@lohko("lt-aika")
def _time(b): return time_box(b["part"])


@lohko("lt-pohjaviite")
def _template_ref(b): return template_ref(b["d"], b["id"])


@lohko("lt-kappaleet")
def _paragraphs(b): return "".join(f"<p>{tx(p)}</p>" for p in b["texts"])


@lohko("lt-kappale")
def _paragraph(b): return f'<p{f" class={chr(34)}{b["cls"]}{chr(34)}" if b.get("cls") else ""}>{tx(b["value"])}</p>'


@lohko("lt-lista")
def _list(b): return ul(b["items"], b.get("cls", ""))


@lohko("lt-numerolista")
def _numbered(b): return f'<ol class="{b["cls"]}">' + "".join(f"<li>{tx(x)}</li>" for x in b["items"]) + '</ol>'


@lohko("lt-kortit")
def _card_grid(b): return _cards(b["cls"], b["cards"])


@lohko("lt-suunnitelma")
def _plan_note(b):
    """The course is a plan: a note, on the start page with its badge and the workshops that are ready."""
    text = tx(b["value"])
    if b.get("badge"):
        text = f'<span class="ahjo-badge planned">{esc(b["badge"])}</span> {text} {esc(b["label"])}: ' + ", ".join(esc(t) for t in b["titles"]) + '.'
    return f'<p class="ahjo-draft lt-plan" role="note">{icon("notebook")}<span>{text}</span></p>'


# --- the start page ----------------------------------------------------------------------------------------------------
@lohko("lt-rekisteriotsake")
def _course_head(b): return b["head"].replace('<p class="local-desc">', '<p class="local-desc lt-desc">', 1)


@lohko("lt-lyhyesti")
def _glance(b):
    h = b["hub"]
    return ('<section class="lt-glance" aria-labelledby="h-glance"><h2 id="h-glance">' + esc(h["glance_h"]) + '</h2><ul class="lt-glance-list">'
            + "".join(f'<li><a href="{esc(g["href"])}"><span class="lt-glance-q">{esc(g["q"])}</span><span class="lt-glance-a">{tx(g["a"])}</span></a></li>' for g in h["glance"])
            + '</ul></section>')


@lohko("lt-ajatus")
def _idea(b): return f'<figure class="lt-idea"><blockquote><p>{esc(b["idea"])}</p></blockquote><figcaption>{tx(b["note"])}</figcaption></figure>'


@lohko("lt-polku")
def _path(b):
    d = b["d"]; u = d["ui"]
    return ('<ol class="lt-path">' + "".join(
        f'<li class="lt-path-step"><a href="{s["page"]}"><span class="lt-path-n" aria-hidden="true">{i}</span>{icon(s["icon"], "ahjo-icon lt-path-icon")}'
        f'<span class="lt-path-t">{esc(s["title"])}</span><span class="lt-path-x">{tx(s["text"])}</span>'
        f'<span class="lt-path-w">{esc(u["lessons"])}: {tx(lessons_label(d, s["lessons"]))}</span></a></li>' for i, s in enumerate(d["sections"], 1)) + '</ol>'
        + f'<p class="lt-start"><a class="ahjo-cta lt-cta" href="{d["sections"][0]["page"]}">{esc(u["start"])}<span aria-hidden="true"> →</span></a> '
        f'<a class="lt-tools-link" href="{TOOLS}">{icon("tools")}{esc(u["nav_tools"])}</a></p>')


@lohko("lt-tyomaara")
def _workload(b):
    d = b["d"]; u = d["ui"]
    rows = "".join(f'<tr><th scope="row"><a href="{s["page"]}">{esc(s["workload"])}</a></th><td>{s["lessons"]}</td><td>{s["lessons"] * 75}</td></tr>' for s in d["sections"])
    total = sum(s["lessons"] for s in d["sections"])
    return (f'<table class="lt-table lt-workload"><thead><tr><th scope="col">{esc(u["time_part"])}</th><th scope="col">{esc(u["time_lessons"])}</th>'
            f'<th scope="col">{esc(u["time_minutes"])}</th></tr></thead><tbody>{rows}</tbody><tfoot><tr><th scope="row">{esc(u["time_total"])}</th>'
            f'<td>{total}</td><td>{big(total * 75)}</td></tr></tfoot></table>')


@lohko("lt-arvioinnin-otsikko")
def _assessment_head(b): return f'<h3 id="arviointi">{esc(b["value"])}</h3>'


@lohko("lt-turvahuomio")
def _safety_note(b): return f'<p class="notice lt-safety-note" role="note">{icon("shield")}<span>{tx(b["value"])}</span></p>'


@lohko("lt-yhteyspalstat")
def _link_columns(b):
    cols = "".join(f'<div class="kr-ahjo-col"><h3>' + (f'<a href="{c["href"]}">{esc(c["title"])}</a>' if c["href"] else esc(c["title"])) + f'</h3>{ul(c["items"])}</div>' for c in b["cols"])
    return f'<div class="kr-ahjo">{cols}</div>'


@lohko("lt-esikuvat")
def _models(b):
    d, h = b["d"], b["d"]["hub"]
    return ('<ul class="lt-models">' + "".join(
        f'<li>{ext_link(d, m["name"], m["url"])} <span class="lt-model-org">{esc(m["org"])}</span><span class="lt-model-idea">{tx(m["idea"])}</span></li>' for m in h["models"])
        + f'</ul><p class="kr-note">{esc(h["models_checked"])}</p>')


# --- the five parts ----------------------------------------------------------------------------------------------------
@lohko("lt-tapaamiset")
def _meetings(b):
    p = b["part"]; titles = {t["id"]: t["title"] for t in p["topics"]}
    return '<ol class="lt-meetings">' + "".join(
        f'<li class="kr-card"><h3>{esc(m["title"])}</h3><p>{tx(m["text"])}</p><ul class="lt-meet-topics">'
        + "".join(f'<li><a href="#{t}">{esc(titles[t])}</a></li>' for t in m["topics"]) + '</ul></li>' for m in p["meetings"]) + '</ol>'


@lohko("lt-aiheet")
def _topics(b):
    p = b["part"]
    out = '<ol class="kr-stage-index lt-topic-index">' + "".join(f'<li><a href="#{t["id"]}">{esc(t["title"])}</a></li>' for t in p["topics"]) + '</ol>'
    for i, t in enumerate(p["topics"], 1):
        out += (f'<section class="kr-stage lt-topic" id="{t["id"]}" aria-labelledby="h-{t["id"]}"><header class="kr-stage-head"><span class="kr-stage-n" aria-hidden="true">{i}</span>'
                f'<h2 id="h-{t["id"]}">{esc(t["title"])}</h2></header>'
                + "".join(f"<p>{tx(x)}</p>" for x in t["text"])
                + f'<div class="kr-stage-grid"><div class="lt-points">{ul(t["points"], "lt-keypoints")}</div><div class="kr-stage-do">'
                f'<div class="kr-box kr-box-practice"><h3>{esc(t["practice"]["title"])}</h3><p>{tx(t["practice"]["text"])}</p></div>'
                f'<div class="kr-box kr-box-mentor"><h3>{icon("bulb")}{esc(t["case"]["title"])}</h3><p>{tx(t["case"]["text"])}</p></div></div></div></section>')
    return out


@lohko("lt-vaiheet")
def _three_steps(b): return '<div class="lt-steps3">' + "".join(f'<div class="lt-step3"><h3>{esc(s["title"])}</h3>{ul(s["items"])}</div>' for s in b["steps"]) + '</div>'


@lohko("lt-kysytyt")
def _questions_answered(b):   # numbered items with a heading and a text each
    head, text = b.get("head", "title"), b.get("body", "text")
    return f'<ol class="{b["cls"]}">' + "".join(f'<li><h3>{esc(x[head])}</h3><p>{tx(x[text])}</p></li>' for x in b["items"]) + '</ol>'


@lohko("lt-vastuulista")
def _responsibility(b): return f'<div class="notice lt-safety-note" role="note">{icon("shield")}{ul(b["items"])}</div>'


@lohko("lt-portfolio")
def _portfolio(b):
    return '<ol class="lt-portfolio">' + "".join(
        f'<li class="kr-card"><h3>{esc(x["title"])}</h3><p class="lt-when">{icon("clock")}{esc(x["when"])}</p>{ul(x["items"])}</li>' for x in b["parts"]) + '</ol>'


@lohko("lt-tyoajat")
def _time_targets(b):
    d, p = b["d"], b["part"]
    rows = "".join(f'<tr><th scope="row">{esc(s["title"])}</th><td>{s["lessons"] * 75}</td></tr>' for s in d["sections"])
    return (f'<table class="lt-table lt-targets"><caption>{esc(p["time_targets_h"])}</caption><thead><tr><th scope="col">{esc(d["ui"]["time_part"])}</th>'
            f'<th scope="col">{esc(d["ui"]["time_minutes"])}</th></tr></thead><tbody>{rows}</tbody><tfoot><tr><th scope="row">{esc(d["ui"]["time_total"])}</th>'
            f'<td>{big(sum(s["lessons"] for s in d["sections"]) * 75)}</td></tr></tfoot></table>')


@lohko("lt-tarkista")
def _check(b):
    p = b["part"]
    return f'<div class="lt-done"><h2 id="tarkista">{esc(p["check_h"])}</h2><ul class="lt-checks">' + "".join(f"<li>{tx(x)}</li>" for x in p["check"]) + '</ul></div>'


@lohko("lt-pohjat")
def _templates(b):
    d, p = b["d"], b["d"]["tyokalut"]
    return (f'<p class="lt-how">{tx(p["how"])}</p>'
            + '<ol class="lt-tpl-index">' + "".join(f'<li><a href="#{t["id"]}">{esc(t["title"])}</a></li>' for t in p["templates"]) + '</ol>'
            + "".join(template_section(d, t) for t in p["templates"]))


@lohko("lt-tyopajapankki")
def _bank(b):
    """The workshop bank: the filters, the ready cards and the ideas."""
    d, ws, ref = b["d"], b["ws"], b["ref"]; p, u, tax = d["suunnittele"], d["ui"], d["taxonomy"]
    def opts(key, values):
        return (f'<label class="lt-f"><span>{esc(u["filter_" + key])}</span><select data-f="{key}"><option value="">{esc(u["filter_all"])}</option>'
                + "".join(f'<option value="{k}">{esc(v)}</option>' for k, v in values) + '</select></label>')
    used = lambda key: [k for k in tax[key] if any(w[key] == k for w in ws)]
    filt = (f'<div class="lt-filter" hidden role="group" aria-labelledby="lt-filter-h"><p id="lt-filter-h" class="lt-filter-h">{esc(u["filter_h"])}</p><div class="lt-filter-row">'
            + opts("topic", [(k, tax["topic"][k]) for k in used("topic")])
            + opts("audience", [(k, tax["audience"][k]) for k in used("audience")])
            + opts("duration", [(k, u["duration_" + k]) for k in ("short", "mid", "long")])
            + opts("equipment", [(k, v) for k, v in tax["equipment"].items() if any(k in w["equipment"] for w in ws)])
            + f'<button type="button" class="kr-btn lt-btn lt-reset">{esc(u["filter_reset"])}</button></div>'
            f'<p class="lt-filter-n" role="status" aria-live="polite" data-shown="{esc(u["filter_shown"])}" data-none="{esc(u["filter_none"])}"></p></div>')
    def card(w):
        attrs = f'data-topic="{w["topic"]}" data-audience="{w["audience"]}" data-duration="{duration_key(w["minutes"])}" data-equipment="{" ".join(w["equipment"])}"'
        badge = f'<span class="ahjo-badge{"" if w["status"] == "ready" else " planned"}">{esc(u["status_ready_short"] if w["status"] == "ready" else u["status_idea"])}</span>'
        if w["status"] == "ready":
            return (f'<li class="lt-wcard lt-ready" id="tp-{w["id"]}" {attrs}><a class="lt-wcard-link" href="{ws_page(w["id"])}"><span class="lt-wcard-head">{badge}</span>'
                    f'<span class="lt-wcard-t">{esc(w["title"])}</span><span class="lt-wcard-x">{tx(w["short"])}</span>{ws_meta(d, w, tax)}'
                    f'<span class="lt-wcard-go">{esc(u["open_card"])}<span aria-hidden="true"> →</span></span></a></li>')
        refs = lesson_links(w, ref)
        more = ([f'<a href="{esc(w["link"]["href"])}">{esc(w["link"]["title"])}</a>'] if w.get("link") else []) + [f'<a href="{href}">{esc(t)}</a>' for t, href in refs]
        return (f'<li class="lt-wcard lt-idea-card" id="tp-{w["id"]}" {attrs}><div class="lt-wcard-head">{badge}</div><h4 class="lt-wcard-t">{esc(w["title"])}</h4>'
                f'<p class="lt-wcard-x">{tx(w["short"])}</p>{ws_meta(d, w, tax)}<p><strong>{esc(u["w_idea"])}:</strong> {tx(w["idea"])}</p>'
                f'<p class="lt-wcard-sub">{esc(u["w_open"])}</p>{ul(w["open"])}<p class="lt-wcard-sub">{esc(u["w_safety_notes"])}</p>{ul(w["safety"])}'
                + (f'<p class="kr-note">' + " · ".join(more) + '</p>' if more else "") + '</li>')
    ready = [w for w in ws if w["status"] == "ready"]; ideas = [w for w in ws if w["status"] == "idea"]
    bank = (filt + f'<div class="lt-wgroup"><h3 id="valmiit">{esc(p["ready_h"])}</h3><ul class="lt-wcards">' + "".join(card(w) for w in ready) + '</ul></div>'
            + f'<div class="lt-wgroup"><h3 id="jatkokehitys">{esc(p["ideas_h"])}</h3><p>{tx(p["ideas_lead"])}</p><ul class="lt-wcards lt-ideas">' + "".join(card(w) for w in ideas) + '</ul></div>'
            + f'<p class="lt-filter-none kr-note" hidden>{esc(u["filter_none"])}</p>')
    return bank


# --- a workshop's own page ---------------------------------------------------------------------------------------------
def _ws_tools(b):
    """(the workshop, its filled-in values, text with tokens -> HTML, the figure drawer)."""
    d, w, lang = b["d"], b["w"], b["lang"]
    t = tokens(w, d, lang); mod = figure_module()
    return d, w, t, (lambda s: tx(fill(s, t))), (lambda name: f'<div class="fig lt-fig">{draw(name, lang, mod)[0]}</div>')


@lohko("lt-tp-otsake")
def _ws_head(b):
    d, w, t, F, fig = _ws_tools(b); u, tax = d["ui"], d["taxonomy"]
    return (f'<header class="kr-head lt-head lt-ws-head"><p class="ahjo-eyebrow"><a href="{section_of(d, "suunnittele")["page"]}#tp-{w["id"]}">{esc(d["suunnittele"]["bank_h"])}</a></p>'
            f'<h1>{esc(w["title"])}</h1><p class="lead">{F(w["short"])}</p>'
            f'<p class="lt-status"><span class="ahjo-badge planned">{esc(u["status_ready"])}</span></p>{ws_meta(d, w, tax)}'
            f'<p class="lt-group">{icon("people")}{esc(w["group"])}</p></header>' + nav(d, section_of(d, "suunnittele")["page"]).replace(' aria-current="page"', ' aria-current="true"'))


@lohko("lt-tp-sisallys")
def _ws_toc(b):
    u = b["d"]["ui"]
    parts = [("tavoitteet", u["w_goals"]), ("valineet", u["w_materials"]), ("valmistelut", u["w_prep"]), ("turvallisuus", u["w_safety"]), ("toteutus", u["w_steps"]),
             ("tausta", u["w_background"]), ("kysymykset", u["w_questions"]), ("ongelmat", u["w_problems"]), ("eriyttaminen", u["w_variations"]),
             ("lopetus", u["w_closing"]), ("itsearviointi", u["w_self"]), ("osallistujille", u["participant_side"])]
    return (f'<nav class="lt-toc" aria-labelledby="h-toc"><h2 id="h-toc" class="lt-toc-h">{esc(u["card_parts_h"])}</h2><ol>'
            + "".join(f'<li><a href="#{i}">{esc(n_)}</a></li>' for i, n_ in parts) + '</ol>'
            + f'<p class="lt-toc-print"><button type="button" class="kr-btn lt-btn" data-print-all hidden>{icon("print")}{esc(u["print_page"])}</button> '
            f'<button type="button" class="kr-btn lt-btn" data-print="osallistujille" hidden>{icon("print")}{esc(u["print"])}: {esc(u["participant_side"])}</button></p></nav>')


@lohko("lt-tp-ohjaajalle")
def _ws_tutor(b):
    """The tutor's side: its twelve parts."""
    d, w, t, F, fig = _ws_tools(b); u = d["ui"]; ref = b["ref"]
    s = lambda id_, title, inner, cls="": f'<section class="lt-part{" " + cls if cls else ""}" id="{id_}" aria-labelledby="h-{id_}"><h3 id="h-{id_}">{esc(title)}</h3>{inner}</section>'
    lst = lambda xs, cls="": jaksot._ul(xs, cls, text=F)
    steps = '<ol class="lt-timeline">' + "".join(
        f'<li><span class="lt-tl-time">{tl_time(st["time"])}</span><div class="lt-tl-body"><h4>{esc(st["title"])}</h4><p>{F(st["do"])}</p>'
        + (f'<p class="lt-say"><span class="lt-say-k">{esc(u["w_say"])}:</span> ”{F(st["say"])}”</p>' if st.get("say") else "") + '</div></li>' for st in w["steps"]) + '</ol>'
    refs = lesson_links(w, ref)
    bg = "".join(f"<p>{F(x)}</p>" for x in w["background"]) + "".join(fig(f) for f in w.get("figures", []))
    if refs: bg += f'<p class="kr-note">Ruukkilabra: ' + ", ".join(f'<a href="{href}">{esc(ti)}</a>' for ti, href in refs) + '</p>'
    if w.get("data"):
        cd = climate()
        bg += (f'<div class="lt-data"><h4>{esc(u["data_h"])}</h4><ul>'
               + "".join(f'<li>{esc(u["data_title_" + k])}. {ext_link(d, u["data_source_" + k], cd[k]["source_url"])} '
                         f'<a class="kr-btn lt-btn" href="data:text/csv;charset=utf-8,{quote(csv_text(cd[k]["series"], u["csv_" + k]))}" download="{esc(u["csv_file_" + k])}">{icon("download")}{esc(u["data_download"])}</a></li>'
                         for k in ("co2", "temp")) + f'</ul><p class="kr-note">{esc(u["data_retrieved"].replace("{d}", cd["retrieved"]))}</p></div>')
    probs = '<dl class="lt-problems">' + "".join(f'<div><dt>{F(x["p"])}</dt><dd>{F(x["f"])}</dd></div>' for x in w["problems"]) + '</dl>'
    var = '<ul class="kr-cards lt-vars">' + "".join(f'<li class="kr-card"><h4>{esc(v["title"])}</h4><p>{F(v["text"])}</p></li>' for v in w["variations"]) + '</ul>'
    answers = (f'<details class="lt-answers"><summary>{esc(u["w_answers"])}</summary>{lst(w["answers"])}</details>' if w.get("answers") else "")
    srcs = ("".join(f"<li>{ext_link(d, x['title'], x['url'])}</li>" for x in w.get("sources", [])))
    tutor = (f'<section class="lt-side lt-tutor" aria-labelledby="h-tutor"><h2 id="h-tutor"><span class="lt-side-badge">{esc(u["tutor_side"])}</span></h2>'
             f'<p class="lt-side-note">{esc(u["tutor_side_note"])}</p>'
             + s("tavoitteet", u["w_goals"], lst(w["goals"]))
             + '<div class="kr-two">' + s("valineet", u["w_materials"], lst(w["materials"])) + s("valmistelut", u["w_prep"], lst(w["prep"], "lt-checks")) + '</div>'
             + s("turvallisuus", u["w_safety"], f'<div class="lt-safety-box">{icon("shield")}{lst(w["safety"])}</div>', "lt-part-safety")
             + s("toteutus", u["w_steps"], steps)
             + s("tausta", u["w_background"], bg + answers)
             + s("kysymykset", u["w_questions"], '<ol class="lt-q3">' + "".join(f"<li>{F(q)}</li>" for q in w["questions"]) + '</ol>')
             + s("ongelmat", u["w_problems"], probs)
             + s("eriyttaminen", u["w_variations"], var)
             + s("lopetus", u["w_closing"], lst(w["closing"]))
             + s("itsearviointi", u["w_self"], lst(w["self"]) + f'<p class="kr-note"><a href="{TOOLS}#itsearviointi">{esc(next(x["title"] for x in d["tyokalut"]["templates"] if x["id"] == "itsearviointi"))}</a></p>')
             + (s("lahteet", u["w_sources"], f'<ul>{srcs}</ul>') if srcs else "") + '</section>')
    return tutor


@lohko("lt-tp-osallistujille")
def _ws_participant(b):
    d, w, t, F, fig = _ws_tools(b); u = d["ui"]; lang = b["lang"]
    pb = [fill(x, t) for x in w["participant"]["blocks"]]
    extra = lambda tok: decades_table(d, lang) if tok == "decades" else ""
    ptext = form_text(pb, lambda tok: decades_text(d, lang) if tok == "decades" else "")
    part = (f'<section class="lt-side lt-participant lt-printable" id="osallistujille" aria-labelledby="h-osallistujille"><h2 id="h-osallistujille"><span class="lt-side-badge">{esc(u["participant_side"])}</span> {esc(w["participant"]["title"])}</h2>'
            f'<p class="lt-side-note">{esc(u["participant_side_note"])}</p>' + actions(d, "osallistujille", ptext, f'{w["id"]}-osallistujille.txt').replace(' data-print="osallistujille" hidden', ' data-print="osallistujille" hidden')
            + f'<div class="lt-form lt-handout">{form_html(pb, fig, extra)}</div></section>')
    return part


@lohko("lt-tp-paluu")
def _ws_back(b):
    d = b["d"]
    return f'<p class="lt-back"><a href="{section_of(d, "suunnittele")["page"]}#pankki"><span aria-hidden="true">← </span>{esc(d["ui"]["back_bank"])}</a></p>'
