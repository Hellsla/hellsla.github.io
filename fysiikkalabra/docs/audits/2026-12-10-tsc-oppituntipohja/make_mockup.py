#!/usr/bin/env python3
"""Mockup generator (docs only, not part of the build): renders jaksot/transatlantic/jakso.json (all blocks, no text
dropped) into the proposed common lesson template, as static HTML. Run: python3 make_mockup.py"""
import json, html, pathlib, re
H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[2]
D = json.load(open(ROOT / "jaksot/transatlantic/jakso.json"))
e = html.escape
def t(s): return e(s).replace("&amp;", "&") if False else e(s, quote=False)

def paras(x): return "".join(f"<p>{t(s)}</p>" for s in (x if isinstance(x, list) else [x]))
def lead(b): return f'<p class="lead">{t(b["lead"])}</p>' if b.get("lead") else ""
def ul(items, ordered=False):
    tag = "ol" if ordered else "ul"
    return f"<{tag}>" + "".join(f"<li>{t(i)}</li>" for i in items) + f"</{tag}>"
def table(b):
    h = "".join(f"<th>{t(c)}</th>" for c in b["head"])
    rows = "".join("<tr>" + "".join((f"<th scope=row>{t(c)}</th>" if i == 0 else f"<td>{t(c)}</td>") for i, c in enumerate(r)) + "</tr>" for r in b["rows"])
    return f'<div class="tw"><table><caption>{t(b.get("caption",""))}</caption><thead><tr>{h}</tr></thead><tbody>{rows}</tbody></table></div>'
def vertailu(b):
    h = "".join(f"<th>{t(c)}</th>" for c in b["head"])
    def cell(c):
        if isinstance(c, dict): return f'<td>{t(c["t"])}<i class="bar" style="width:{int(c.get("rel",0)*100)}%"></i></td>'
        return f"<td>{t(c)}</td>"
    rows = "".join(f"<tr><th scope=row>{t(r['label'])}</th>" + "".join(cell(c) for c in r["cells"]) + "</tr>" for r in b["rows"])
    return f'<div class="tw"><table><thead><tr><th></th>{h}</tr></thead><tbody>{rows}</tbody></table></div><p class="note">{t(b.get("note",""))}</p>'
def kuva(b):
    f = ROOT / "jaksot/transatlantic/kuvat" / b["file"]
    if f.suffix == ".svg": img = f.read_text()
    else: img = f'<img src="../../../jaksot/transatlantic/kuvat/{b["file"]}" alt="{e(b["alt"])}" width="{b.get("width",800)}" height="{b.get("height",450)}">'
    return f'<figure id="{b.get("id","")}" role="img" aria-label="{e(b["alt"])}">{img}<figcaption>{t(b["caption"])}</figcaption></figure>'
def details(summary, inner, count=None, cls=""):
    c = f'<span class="cnt">{count}</span>' if count else ""
    return f'<details class="more {cls}"><summary>{t(summary)}{c}</summary><div>{inner}</div></details>'
def kortit(b):
    return '<div class="cards">' + "".join(f'<div class="card"><h4>{t(c["title"])}</h4><p>{t(c["text"])}</p></div>' for c in b["cards"]) + "</div>"
def inner(b):  # content of any block without its title
    k = b["type"]
    if k == "teksti": return paras(b["text"])
    if k == "kappale": return paras(b.get("text") or b.get("p"))
    if k == "lista": return ul(b["items"], b.get("ordered"))
    if k == "taulukko": return table(b)
    if k == "vertailu": return vertailu(b)
    if k == "kortit": return kortit(b)
    if k == "kuva": return kuva(b)
    if k == "avattava": return details(b["summary"], "".join(inner(x) for x in b["blocks"]))
    if k == "linkit": return "<ul class=links>" + "".join(f'<li><a href="{e(l.get("url") or l.get("href","#"))}">{t(l["title"])}</a>{(" — "+t(l["text"])) if l.get("text") else ""}</li>' for l in b["links"]) + "</ul>"
    if k == "simulaatio":
        return ('<div class="sim"><div class="simbox">[simulation canvas: Cool a cup with insulation]<br><small>speed: slow · normal · fast</small></div>'
                + details("Käyttöohje / How to use", ul(b["howto"])) + details("Mallin oletukset / Model assumptions", ul(b["model"])) + details("Laskennan selitys / Calculation", ul(b["calc"])) + "</div>")
    raise SystemExit(k)
def block(b, as_details=False, count=None, h="h3"):
    if b["type"] in ("kuva",): return inner(b)
    if b["type"] == "avattava": return inner(b)
    title = b.get("title", "")
    body = lead(b) + inner(b)
    if as_details: return details(title, body, count)
    return f'<section class="blk" id="{b.get("id","")}"><{h}>{t(title)}</{h}>{body}</section>'

def stage_bar(stages, cur=None):
    chips = "".join(f'<a href="#s{i}"{" aria-current=true" if i==1 else ""}><b>{i}</b>{t(n)}</a>' for i, n in enumerate(stages, 1))
    return f'<nav class="stagebar" aria-label="Lesson stages"><div class="chips">{chips}</div><button class="phone-stage">1/{len(stages)} {t(stages[0])} ▾</button></nav>'

CSS = (H / "mockup.css").read_text()
def page(title, body, stages):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t(title)}</title><link rel="stylesheet" href="../../../templates/vendor/katex/katex.min.css"><style>{CSS}</style></head>
<body class="theme-kiviruukki"><header class="site">Ruukkilabra · <span>Lukion fysiikka</span></header>
<div class="crumbs">Ruukkilabra › Transatlantic Space Camp › {t(title)}</div>
{stage_bar(stages)}<main>{body}</main>
<script src="../../../templates/vendor/katex/katex.min.js"></script><script src="../../../templates/vendor/katex/contrib/auto-render.min.js"></script>
<script>renderMathInElement(document.body,{{delimiters:[{{left:"$$",right:"$$",display:true}},{{left:"$",right:"$",display:false}}]}})</script></body></html>'''

# ---------- Lesson 2 ----------
P = D["pages"][4]; B = P["blocks"]
S = ["Start", "Learn", "Investigate", "Challenge", "Exercises", "Wrap-up"]
def sec(i, name, inner_): return f'<section class="stage" id="s{i}"><h2><b>{i}</b>{t(name)}</h2>{inner_}</section>'
o = []
# 1 Start: opening = figure beside the objectives card, Essential question as the "Why" quote, activities as a phase strip
act = B[2]
steps = "".join(f'<li><span class="n">{i}</span><span>{t(x)}</span></li>' for i, x in enumerate(act["items"], 1))
start = (f'<div class="why"><b>{t(B[1]["title"])}</b> {t(B[1]["text"][0])}</div>'
         f'<div class="open"><div>{kuva(B[0])}</div><aside class="goals"><h3>{t(B[3]["title"])}</h3><p class="mini">{t(B[3]["lead"])}</p>{ul(B[3]["items"])}</aside></div>'
         f'{paras(B[1]["text"][1:])}'
         f'<section class="blk phases"><h3>{t(act["title"])}</h3><p class="lead">{t(act["lead"])}</p><ol class="strip">{steps}</ol></section>'
         + details(B[4]["title"], lead(B[4]) + ul(B[4]["items"]), len(B[4]["items"])))
o.append(sec(1, S[0], start))
# 2 Learn
learn = [details(B[5]["title"], lead(B[5]) + table(B[5]), len(B[5]["rows"]) - 0, "vocab"),
         block(B[6]), block(B[7]), block(B[8]),
         f'<section class="blk"><h3>{t(B[9]["title"])}</h3>{lead(B[9])}{kortit(B[9])}</section>',
         block(B[10]), block(B[11]), block(B[12]),
         block(B[13], True), block(B[14], True),
         block(B[15]), block(B[16]), block(B[17]), block(B[18], True)]
o.append(sec(2, S[1], "".join(learn)))
# 3 Investigate
eq = block(B[23]); sf = block(B[24])
inv = [block(B[19]), block(B[20], True) if False else block(B[20]), block(B[21]),
       block(B[22]), f'<div class="pair">{eq}{sf}</div>', block(B[25]), block(B[26], True), block(B[27]), block(B[28]), block(B[29]),
       block(B[30]), block(B[31]), block(B[32], True)]
o.append(sec(3, S[2], "".join(inv)))
# 4 Challenge
o.append(sec(4, S[3], block(B[33]) + block(B[34], True) + block(B[35])))
# 5 Exercises: six level cards, solution inside the card, example data inside exercise 3
ex = ""
for k in range(6):
    q, s = B[40 + 2*k], B[41 + 2*k]
    lvl = re.search(r"Level (\d)", q["title"]).group(1)
    extra = ""
    if k == 2: extra = details(B[39]["title"], table(B[39]))
    ex += (f'<article class="task" id="{q["id"]}"><header><h3>{t(q["title"].split(" · ")[0])}</h3><span class="lvl l{lvl}">Level {lvl}</span></header>'
           f'{paras(q["text"])}{extra}<p class="mini">{t(q.get("lead",""))}</p>{inner(s)}</article>')
o.append(sec(5, S[4], ex))
# 6 Wrap-up
wrap = block(B[36]) + f'<section class="blk"><h3>{t(B[37]["title"])}</h3>{lead(B[37])}{ul(B[37]["items"])}{inner(B[38])}</section>' + block(B[52]) + block(B[53]) + block(B[54], True)
o.append(sec(6, S[5], wrap))
head = f'<header class="kr-head"><p class="eyebrow">Transatlantic Space Camp</p><h1>{t(P["title"])}</h1><p class="lead">{t(P["lead"])}</p></header>'
(H / "mockup-lesson2.html").write_text(page(P["title"], head + "".join(o), S))

# ---------- Mission Projects (overview page type) ----------
P2 = D["pages"][2]; B2 = P2["blocks"]
S2 = ["Missions", "Choosing", "Beyond", "Links"]
def card_sec(b, first=False):
    return (f'<details class="mission"{" open" if first else ""}><summary><span><b>{t(b["title"])}</b><small>{t(b.get("lead",""))}</small></span><span class="cnt">{len(b["cards"])}</span></summary>{kortit(b)}</details>')
miss = [b for b in B2 if b["type"] == "kortit"]
ov = []
ov.append(sec(1, S2[0], f'<p class="lead">{t(P2["lead"])}</p>' + kuva(B2[2]) + "".join(card_sec(b, i == 0) for i, b in enumerate(miss[:4]))))
ov.append(sec(2, S2[1], block(B2[1]) + block(B2[9]) + block(B2[11], True)))
ov.append(sec(3, S2[2], card_sec(miss[4])))
ov.append(sec(4, S2[3], block(B2[10]) + block(B2[12])))
head2 = f'<header class="kr-head"><p class="eyebrow">Transatlantic Space Camp</p><h1>{t(P2["title"])}</h1></header>'
(H / "mockup-mission-projects.html").write_text(page(P2["title"], head2 + "".join(ov), S2))
print("ok")
