"""Cover previews of all 29 parts (work queue 65.1): the front cover as scripts/print_book.py makes it (front_html), with the
approved illustrations (assets/shared/vihkokuvitus/) and the new ones waiting for the teacher (this folder) side by side.

    python docs/audits/2026-12-07-kansikuvitus-uudet/esikatselu.py <output folder>

Needs a built or linked site/ (site/vendor -> templates/vendor, site/brand -> assets/shared/brand is enough) and playwright.
Writes <C>-osa<k>-kansi.png for every part, kaikki-kannet.png (all 29 covers), uudet-<C>-osa<k>.png (each new illustration
large) and checks that nothing overflows the cover. Chapter titles come from curriculum.json (the maths in them is only roughly
set here; the real covers take the titles from the built pages)."""
import json, pathlib, re, shutil, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import print_book as pb  # noqa: E402
from _browser import launch  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

out = pathlib.Path(sys.argv[1]).resolve()
out.mkdir(parents=True, exist_ok=True)
cur = json.loads((ROOT / "curriculum.json").read_text(encoding="utf-8"))
parts = json.loads((ROOT / "booklets/booklets.json").read_text(encoding="utf-8"))
GREEK = {r"\Delta": "Δ", r"\rho": "ρ", r"\,": "", r"\;": " ", r"\mathrm": "", r"\cdot": "·"}


def plain(t):
    def m(x):
        s = x.group(1)
        for k, v in GREEK.items():
            s = s.replace(k, v)
        return "<i>" + re.sub(r"[\\{}]", "", s) + "</i>"
    return re.sub(r"\$(.+?)\$", m, t)


merged = pathlib.Path(tempfile.mkdtemp())       # the approved ones, then the new ones over them
for d in (pb.ILLU_DIR, HERE):
    for f in d.glob("FY*-osa*.svg"):
        shutil.copy(f, merged / f.name)
new = sorted(f.name for f in HERE.glob("FY*-osa*.svg"))

courses = sorted({v["course"] for v in parts.values()})
shots, bad = [], []
with sync_playwright() as pw:
    b = launch(pw, args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 560, "height": 794}, device_scale_factor=2)
    for c in courses:
        lessons = cur[c]["lessons"]
        info = sorted((v for k, v in parts.items() if v["course"] == c and v["lang"] == "fi"), key=lambda v: v["part"])
        bounds = [(v["first"] - 1, v["last"]) for v in info]
        titles = [plain(l.get("title") or l.get("name")) for l in lessons]
        starts = list(range(1, len(titles) + 1))
        ctitle = cur[c].get("title") or cur[c].get("name")
        for v in info:
            k = v["part"]
            f = out / f".{c}-{k}.html"
            f.write_text(pb.front_html(c, "fi", ctitle, titles, starts, bounds, k, illu_dir=merged), encoding="utf-8")
            pg.goto(f.as_uri(), wait_until="networkidle")
            png = out / f"{c}-osa{k}-kansi.png"
            el = pg.query_selector(".cover")
            el.screenshot(path=str(png))
            m = pg.evaluate("""() => { const c = document.querySelector('.cover'), i = document.querySelector('.illu'), s = document.querySelector('.school');
                const ch = document.querySelector('.chs').getBoundingClientRect();
                return {over: c.scrollHeight > c.clientHeight + 1, illu: i ? i.getBoundingClientRect().bottom : null, school: s.getBoundingClientRect().top,
                        chsBottom: ch.bottom, ill: !!i}; }""")
            f.unlink()
            if m["over"] or (m["illu"] and m["illu"] > m["school"] + 20):
                bad.append((c, k, m))
            shots.append((c, k, png, m["ill"]))
    # contact sheet
    cells = "".join(f'<div><img src="{p.as_uri()}"><i>{c} osa {k}{"" if has else " (ei hyväksyttyä kuvaa)"}</i></div>' for c, k, p, has in shots)
    sheet = out / "kaikki-kannet.html"
    sheet.write_text('<style>body{margin:0;padding:12px;background:#cfc9be;display:grid;grid-template-columns:repeat(6,280px);gap:10px;font:12px sans-serif}'
                     'img{width:280px;display:block}i{display:block;text-align:center;padding:2px;font-style:normal}</style>' + cells, encoding="utf-8")
    pg2 = b.new_page(viewport={"width": 1800, "height": 1000})
    pg2.goto(sheet.as_uri(), wait_until="networkidle")
    pg2.screenshot(path=str(out / "kaikki-kannet.png"), full_page=True)
    # each new illustration large, on the cover colour
    for n in new:
        big = out / f"uudet-{n[:-4]}.html"
        big.write_text(f'<body style="margin:0;background:#f7f3ec"><img src="{(HERE / n).as_uri()}" style="width:880px;height:720px;display:block">', encoding="utf-8")
        pg2.set_viewport_size({"width": 880, "height": 720})
        pg2.goto(big.as_uri())
        pg2.screenshot(path=str(out / f"uudet-{n[:-4]}.png"))
        big.unlink()
    b.close()
shutil.rmtree(merged)
print(f"{len(shots)} covers, {len(new)} new illustrations; problems: {bad or 'none'}")
