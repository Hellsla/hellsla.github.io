"""The Kiviruukki CSI simulations (work queue 81, pilot PR 1): kuvamittari and jaahtyminen.
Usage: python scripts/test_csi_simit.py [--shots DIR]     (needs no built site; no unit embeds them yet)
1. A unit that names "csi/<sim>" gets the simulation's texts from lang/ (units.sim_block), and they are part of its hash;
   a simulation with its own strings.json (FY14) keeps that.
2. In a browser, on a page put together as build.py puts a unit's simulation (site.css, KaTeX, p5, sim-embed.js, model.js,
   sim.js, #fl-strings): the assertions of tests/sims/csi-<sim>.json, and at 390 and 1280 px the generic sweep of
   test_sims.py (finite numbers, no label outside the canvas or over another one, no sideways scroll, no page error).
--shots writes a screenshot of each simulation at 390 and 1280 px into DIR. Exit status 1 on any failure."""
import ast, itertools, json, pathlib, shutil, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import i18n, units
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright

SIMS = ("kuvamittari", "jaahtyminen")
fails = []


def check(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok: fails.append(msg)


real_load = units.load
try:
    for name in SIMS:
        units.load = lambda uid, lang=None, _n=name: {"sim": f"csi/{_n}"}
        for lang in i18n.languages():
            got = units.sim_block("csi99-x", lang)
            check(bool(got) and got == i18n.sim_strings(name, lang), f"{name} [{lang}]: a unit gets the lang/ block of the simulation")
    units.load = lambda uid, lang=None: {"sim": "fy14/magnetic"}
    check(units.sim_block("fy14-x", "en") == json.loads((ROOT / "assets/sims/fy14/magnetic/strings.json").read_text())["en"], "a folder with strings.json keeps its own strings")
finally:
    units.load = real_load

SWEEP_JS = next(ast.literal_eval(n.value) for n in ast.parse((ROOT / "scripts/test_sims.py").read_text()).body
                if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "SWEEP_JS")
TEX_JS = """() => { const c=document.querySelector('#sim-root canvas').getBoundingClientRect();
  const L=[...document.querySelectorAll('#sim-root .sim-tex')].filter(e=>e.offsetParent).map(e=>({s:e.textContent,r:e.getBoundingClientRect()})), bad=[];
  for (const a of L) if (a.r.left < c.left-1 || a.r.right > c.right+1 || a.r.top < c.top-1 || a.r.bottom > c.bottom+1) bad.push(a.s+' leaves the canvas');
  for (let i=0;i<L.length;i++) for (let j=i+1;j<L.length;j++) { const a=L[i].r,b=L[j].r;
    if (a.left < b.right-1 && b.left < a.right-1 && a.top < b.bottom-1 && b.top < a.bottom-1) bad.push(L[i].s+' overlaps '+L[j].s); }
  return bad; }"""


def page_of(name, site):
    """The unit simulation section of build.py, in a page of its own."""
    shutil.copytree(ROOT / "assets/sims/csi" / name, site / "sims/csi" / name, dirs_exist_ok=True)
    T = i18n.T("fi")
    block = json.dumps({"js": T("js"), "format": {"decimal": T("format.decimal")}, "sim": i18n.sim_strings(name, "fi")}, ensure_ascii=False).replace("</", "<\\/")
    model = f'<script src="sims/csi/{name}/model.js"></script>'
    (site / f"{name}.html").write_text(
        '<!doctype html><html lang="fi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<link rel="stylesheet" href="vendor/katex/katex.min.css"><link rel="stylesheet" href="site.css">'
        '<script src="vendor/katex/katex.min.js"></script><script src="vendor/katex/contrib/auto-render.min.js"></script></head><body><main style="max-width:753px;margin:auto">'
        f'<script id="fl-strings" type="application/json">{block}</script><section id="sim"><div id="sim-root" data-base="sims/csi/{name}/"></div>'
        f'<script src="vendor/p5.min.js"></script><script src="sim-embed.js"></script>{model}<script src="sims/csi/{name}/sim.js"></script></section></main></body></html>')
    return (site / f"{name}.html").as_uri()


def combos(page):
    r = page.evaluate("[...document.querySelectorAll('#sim-root input[type=range]')].map(e => [+e.min, (+e.min + +e.max) / 2, +e.max])")
    s = page.evaluate("[...document.querySelectorAll('#sim-root select')].map(e => e.options.length)")
    all_ = [{"r": list(a), "s": list(b), "c": []} for a in itertools.product(*r) for b in itertools.product(*map(range, s))]
    return all_[::max(1, len(all_) // 120)]


def main(shots=None):
    site = pathlib.Path(tempfile.mkdtemp())
    shutil.copytree(ROOT / "templates/vendor", site / "vendor")
    for f in ("site.css", "sim-embed.js"): shutil.copy(ROOT / "templates" / f, site / f)
    with sync_playwright() as pw:
        b = launch(pw)
        for name in SIMS:
            url = page_of(name, site)
            for width in (1280, 390):
                page = b.new_page(viewport={"width": width, "height": 900})
                errs = []
                page.on("pageerror", lambda e: errs.append(str(e)))
                page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                page.goto(url); page.wait_for_function("window.simState"); page.wait_for_timeout(1500)
                if shots:
                    shots.mkdir(parents=True, exist_ok=True)
                    page.screenshot(path=str(shots / f"{name}-{width}.png"), full_page=True)
                if width == 1280:
                    for i, t in enumerate(json.loads((ROOT / f"tests/sims/csi-{name}.json").read_text())):
                        if t.get("setup"): page.evaluate(t["setup"]); page.wait_for_timeout(200)
                        got = page.evaluate(t["expr"])
                        check(abs(got - t["expected"]) <= t["tol"] * max(1, abs(t["expected"])), f"{name} assertion {i}: {t['note']} (got {got})")
                res = page.evaluate(SWEEP_JS, combos(page))
                check(not res["bad"], f"{name} {width} px sweep: {res['bad'][:5]}")
                tex = page.evaluate(TEX_JS)
                check(not tex, f"{name} {width} px KaTeX labels: {tex[:5]}")
                check(page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"{name} {width} px: no sideways scroll")
                if name == "jaahtyminen":
                    gap = page.evaluate("document.querySelector('#sim-root').clientWidth - document.querySelector('#sim-root canvas').getBoundingClientRect().width")
                    check(abs(gap) <= 2, f"{name} {width} px: the drawing is as wide as its box (gap {gap} px)")
                check(not errs, f"{name} {width} px: no page errors {errs[:3]}")
                page.close()
        b.close()


main(pathlib.Path(sys.argv[2]) if sys.argv[1:2] == ["--shots"] else None)
print(f"{len(fails)} failures" if fails else "ok")
sys.exit(1 if fails else 0)
