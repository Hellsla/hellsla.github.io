"""Captures (360 and 1280 px) and one contact sheet per course for the teacher (task text beside the 1280 px picture).
Run from fysiikkalabra/ after figures.py:  python docs/audits/2026-12-23-tehtavakuvat-era2/capture.py"""
import html, json, pathlib, re, subprocess
import figures

HERE = figures.HERE
ROOT = figures.ROOT
KATEX = ROOT / "templates" / "vendor" / "katex"
CSS = (".fig-tex{font-size:.85em;line-height:1.25;white-space:nowrap}.fig-tex .katex{font-size:1.1em}"
       ".fig-tex[style*=font-size] .katex{font-size:1em}body{margin:0;background:#fff;color:#1f2933;font:17px/1.55 sans-serif}"
       "svg{display:block;width:100%;height:auto}")
RENDER = ('<script src="{k}/katex.min.js"></script><script src="{k}/contrib/auto-render.min.js"></script>'
          '<script>renderMathInElement(document.body,{{delimiters:[{{left:"$$",right:"$$",display:true}},{{left:"$",right:"$",display:false}}]}});'
          'document.fonts.ready.then(()=>document.title="ok")</script>')


def task(tid):
    course, chapter = tid.split("-")[0].upper(), "-".join(tid.split("-")[:2])
    data = json.loads((ROOT / "content" / "fi" / course / chapter / "exercises" / "exercises.json").read_text(encoding="utf-8"))
    return next(e for level in data.values() for e in level if e["id"] == tid)


def page_html(body, extra=""):
    return (f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="{KATEX.as_uri()}/katex.min.css"><style>{CSS}{extra}</style>'
            f'<body>{body}{RENDER.format(k=KATEX.as_uri())}')


JOBS = []


def shot(src, width, out, selector="body"):
    """Queue one capture; Node's Playwright (the one installed here) takes them all at once."""
    tmp = HERE / f"_tmp{len(JOBS)}.html"
    tmp.write_text(src, encoding="utf-8")
    JOBS.append([tmp.as_uri(), width, 2 if width < 500 else 1, selector, str(out)])


NODE = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [url,w,s,sel,out] of JSON.parse(process.argv[1])){const p=await b.newPage({viewport:{width:w,height:600},deviceScaleFactor:s});
await p.goto(url);await p.waitForFunction("document.title==='ok'");await p.locator(sel).screenshot({path:out});await p.close();}
await b.close();})();"""


def take():
    subprocess.run(["node", "-e", NODE, json.dumps(JOBS)], check=True)
    for url, *_ in JOBS: pathlib.Path(url[7:]).unlink()
    JOBS.clear()


def text_html(e):
    t = e["text"]
    parts = "".join(f"<p>{p}</p>" for p in t.split("\n") if p.strip())
    if e.get("options"):
        opts = [o if isinstance(o, str) else o.get("text", "") for o in e["options"]]
        parts += "<ul>" + "".join(f"<li>{o}</li>" for o in opts) + "</ul>"
    return parts


def label(svg):
    return html.unescape(re.search(r'aria-label="([^"]*)"', svg).group(1))


if __name__ == "__main__":
    (HERE / "shots").mkdir(exist_ok=True)
    svgs = {tid: (HERE / "svg" / f"{tid}.svg").read_text(encoding="utf-8") for tid, _ in figures.FIGS}
    for tid, svg in svgs.items():
        # 360 px phone: the column is 328 px; 1280 px laptop: the reading column, 38 rem
        shot(page_html(f'<div style="padding:8px 16px">{svg}</div>'), 360, HERE / "shots" / f"{tid}-360.png", "body>div")
        shot(page_html(f'<div style="width:646px;margin:0 auto;padding:8px 0">{svg}</div>'), 1280, HERE / "shots" / f"{tid}-1280.png", "body>div")
    take()
    for c in ("fy1", "fy2", "fy3", "fy8"):
        rows = "".join(
            f'<div class="row"><div><h2>{tid}</h2>{text_html(task(tid))}<p class="alt"><b>Vaihtoteksti:</b> {html.escape(label(svg))}</p></div>'
            f'<div><img src="shots/{tid}-1280.png"></div></div>' for tid, svg in svgs.items() if tid.startswith(c))
        extra = (".sheet{width:1280px;padding:24px 32px;box-sizing:border-box}.row{display:grid;grid-template-columns:520px 646px;gap:40px;"
                 "border-top:2px solid #c9c2b2;padding:18px 0}.row img{width:646px}h1{margin:0 0 6px;font-size:24px}h2{margin:0;font-size:18px}"
                 ".alt{font-size:14px;color:#52606d}")
        sheet = f'<div class="sheet"><h1>{c.upper()}: tehtäväkuvaluonnokset, erä 2 (ei liitetty tehtäviin)</h1>{rows}</div>'
        shot(page_html(sheet, extra), 1280, HERE / f"arkki-{c}.png", ".sheet")
    take()
