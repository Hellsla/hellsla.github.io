"""The measurements of scripts/sim_mobile.py on made-up pages with known geometry (work queue 53.2).

  python scripts/test_sim_mobile.py

Each page is a tiny copy of a lesson page's simulation card (nav.toc, #sim-root > .sim-canvas > canvas, .readout,
.controls), so every metric is checked against a value worked out by hand: no build, a few seconds."""
import pathlib, sys, tempfile
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from _browser import launch
import sim_mobile

PAGE = """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0;font:16px sans-serif}nav.toc{position:sticky;top:0;height:40px;background:#eee;z-index:9}
.pad{height:1500px}canvas{display:block}.sim-canvas{position:sticky;top:40px;background:#fff}
.sim-canvas canvas{width:100%%;height:%(canvas)spx}button,select,input{height:%(touch)spx;min-width:48px}
.readout{height:30px}.controls{margin-top:%(gap)spx}</style>
<nav class="toc">vaiheet</nav>%(pre)s<section id="sim" class="sim-fits"><div id="sim-root">
<div class="sim-canvas"><canvas width="%(cw)s" height="100"></canvas></div>
%(ro_before)s<div class="controls"><label>m<input type="range" min="0" max="1" value="0.5" style="width:200px"></label></div>
%(ro_after)s%(extra)s</div></section><div class="pad"></div>
<script>window.simState={t:0};
const c=document.querySelector('canvas'),x=c.getContext('2d');x.font='%(font)spx sans-serif';
setTimeout(()=>x.fillText('A',5,20),30);</script>"""
RO = '<div class="readout"><b>v = 1 m/s</b></div>'
BASE = dict(canvas=200, touch=44, gap=0, cw=360, font=14, extra="", ro_before=RO, ro_after="", pre="")

passed = failed = 0


def check(name, ok, detail=""):
    global passed, failed
    if ok: passed += 1
    else: failed += 1; print(f"FAIL {name}" + (f": {detail}" if detail else ""))


def run(b, d, name, vary=(), **kw):
    f = pathlib.Path(d) / f"{name}.html"
    f.write_text(PAGE % {**BASE, **kw})
    return sim_mobile.measure_page(b, f, 360, 740, list(vary))


with sync_playwright() as pw, tempfile.TemporaryDirectory() as d:
    b = launch(pw)
    r = run(b, d, "ok")
    check("a short picture passes M1-M3", r["problems"] == [], str(r))
    check("M1 share is canvas height over window minus bar", abs(r["share"] - 200 / (740 - 40)) < 0.01, str(r))
    r = run(b, d, "tall", canvas=400)
    check("M1: a picture over 45 % of the window is reported", any(p.startswith("M1") for p in r["problems"]), str(r))
    r = run(b, d, "far", gap=600)
    check("M2: a control too far from the picture to be seen with it is reported", any(p.startswith("M2") for p in r["problems"]), str(r))
    r = run(b, d, "below", ro_before="", ro_after=RO, pre='<div style="height:900px"></div>')
    check("a readout under the controls is fine when both fit under the picture", r["problems"] == [], str(r))
    r = run(b, d, "wide", extra='<div style="width:500px;height:5px">x</div>')
    check("M3: horizontal scrolling is reported", any("vaakavieritys" in p for p in r["problems"]), str(r))
    r = run(b, d, "small", font=8)
    check("M3: canvas text under 11 px is reported", any("teksti" in p for p in r["problems"]), str(r))
    r = run(b, d, "tiny", touch=30)
    check("M3: a touch target under 40 px is reported", any("kosketus" in p for p in r["problems"]), str(r))
    r = run(b, d, "vary", vary=["input[type=range]"], gap=600)
    check("M2 names the experiment's vary control", any("kokeen säädin" in p for p in r["problems"]), str(r))
    b.close()

print(f"{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
