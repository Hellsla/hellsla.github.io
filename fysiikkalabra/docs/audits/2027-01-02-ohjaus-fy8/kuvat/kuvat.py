"""Draft figures for three of the proposed FY8 tasks (ehdotukset.md), drawn with scripts/figlib.py in the colours of the
chapter PET (photons orange and wavy). Not used by any page: after approval the chosen ones move into the figures.py of
their chapters. `python kuvat.py` writes the SVG files and, through Playwright and the built page's KaTeX
(site-local/, see build.py BUILD_SITE_DIR), the PNG files."""
import math, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from figlib import Fig, n, INK, MUTED, WHITE, ALUMINIUM, HEAT, COLD, HOT, HOT_LIGHT


def photon(f, x1, y1, x2, y2, w=3, amp=6, head=14):
    """A wavy arrow, as in lessons/FY8/fy8-14/figures.py."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; px, py = -uy, ux
    shaft = L - head; waves = max(2, round(shaft / 24)); pts = []
    for i in range(121):
        t = i / 120 * shaft
        s = amp * math.sin(2 * math.pi * waves * t / shaft) * min(1, t / 6, (shaft - t) / 6)
        pts.append(f"{n(x1 + ux * t + px * s)},{n(y1 + uy * t + py * s)}")
    f.path("M" + " L".join(pts), stroke=HEAT, w=w, extra='stroke-linecap="round"')
    bx, by = x2 - ux * head, y2 - uy * head; hw = head * 0.5
    f.path(f"M{n(x2)},{n(y2)} L{n(bx + px * hw)},{n(by + py * hw)} L{n(bx - px * hw)},{n(by - py * hw)} Z", fill=HEAT)


def kieli():
    f = Fig("d-kieli", 330, "Kitaran kieli, joka on kiinnitetty molemmista päistään, kolmessa seisovan aallon muodossa: "
            "yksi kupu, kaksi kupua ja kolme kupua. Katkoviiva näyttää kielen toisen ääriasennon.")
    x0, x1, A = 150, 560, 34
    for k, y in ((1, 60), (2, 165), (3, 270)):
        for sgn, dash in ((1, None), (-1, "8 6")):
            pts = [f"{n(x0 + (x1 - x0) * i / 150)},{n(y - sgn * A * math.sin(math.pi * k * i / 150))}" for i in range(151)]
            f.path("M" + " L".join(pts), stroke=COLD, w=3.5 if sgn > 0 else 2.5,
                   extra=f'stroke-dasharray="{dash}"' if dash else "")
        for x in (x0, x1): f.rect(x - 5, y - 26, 10, 52, INK)
        f.tex(128, y, rf"\text{{{k} {'kupu' if k == 1 else 'kupua'}}}", "end")
    return f.svg()


def ring(f, C, R, lit, ND=36):
    for d in range(ND):
        a0, a1 = 2 * math.pi * d / ND + 0.02, 2 * math.pi * (d + 1) / ND - 0.02
        pts = [(C[0] + r * math.cos(a), C[1] + r * math.sin(a)) for a, r in ((a0, R), (a1, R), (a1, R + 16), (a0, R + 16))]
        f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts) + " Z", HEAT if d in lit else ALUMINIUM, INK, 1.5)


def rengas():
    """No source, line or photon: they would show the answer."""
    f = Fig("d-rengas", 400, "Kaavakuva, ei mittakaavassa: PET-laitteen ilmaisinrengas ja sen keskellä potilaan "
            "poikkileikkaus. Kaksi vastakkaista ilmaisinta on väritetty: kumpikin on havainnut 511 kiloelektronivoltin fotonin.")
    C, R = (300, 196), 150
    ring(f, C, R, {2, 20})
    f.add(f'<ellipse cx="{C[0]}" cy="{C[1]}" rx="110" ry="82" fill="{HOT_LIGHT}" stroke="{INK}" stroke-width="2.5"/>')
    for d, anchor, dx in ((2, "start", 12), (20, "end", -12)):
        a = 2 * math.pi * (d + 0.5) / 36
        f.tex(C[0] + (R + 16) * math.cos(a) + dx, C[1] + (R + 16) * math.sin(a), r"511\,\text{keV}", anchor, HEAT)
    return f.svg()


def aika():
    """A and B 80 cm apart, the annihilation 22 cm from A, drawn to scale; no times and no 58 cm."""
    f = Fig("d-aika", 250, "Ilmaisimet A ja B ovat 80 senttimetrin päässä toisistaan. Annihilaatio tapahtuu niiden "
            "välisellä janalla 22 senttimetrin päässä ilmaisimesta A, ja siitä lähtee kaksi fotonia vastakkaisiin suuntiin.")
    xa, xb, y = 60, 540, 100
    xs = xa + (xb - xa) * 22 / 80
    f.line(xa, y, xb, y, MUTED, 1.5, "7 5")
    for x, nm, ex in ((xa, "A", -22), (xb, "B", 0)):
        f.rect(x + ex, y - 42, 22, 84, ALUMINIUM, INK, 2)
        f.tex(x + ex + 11, y - 66, rf"\text{{{nm}}}", "middle")
    photon(f, xs - 10, y, xs - 100, y); photon(f, xs + 10, y, xs + 100, y)
    f.circle(xs, y, 7, HOT, WHITE, 2)
    for x0, x1, yy, label in ((xa, xs, 160, r"22\,\text{cm}"), (xa, xb, 214, r"80\,\text{cm}")):
        f.arrow((x0 + x1) / 2, yy, x0, yy, INK, 2, 11); f.arrow((x0 + x1) / 2, yy, x1, yy, INK, 2, 11)
        for x in (x0, x1): f.line(x, yy - 10, x, yy + 10, INK, 2)
        f.tex((x0 + x1) / 2, yy - 18, label, "middle")
    return f.svg()


FIGURES = {"fy8-5-L1-10": kieli, "fy8-14-L1-10": rengas, "fy8-14-L2-10": aika}

RENDER = r"""
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 640, height: 700 }, deviceScaleFactor: 2 });
  for (const name of process.argv.slice(3)) {
    await p.goto('file://' + process.argv[2] + '/fy8-14.html');
    const fonts = await p.evaluate((svg) => { document.body.innerHTML = '<div id="k" style="width:600px;padding:16px;background:#fff">' + svg + '</div>';
      renderMathInElement(document.body, { delimiters: [{ left: '$', right: '$', display: false }] }); return document.fonts.ready.then(() => document.querySelectorAll('#k .katex').length); },
      fs.readFileSync(path.join(__dirname, name + '.svg'), 'utf8'));
    await p.waitForTimeout(500); await (await p.$('#k')).screenshot({ path: path.join(__dirname, name + '.png') }); console.log(name, fonts);
  }
  await b.close(); })();
"""

if __name__ == "__main__":
    for name, fn in FIGURES.items():
        (HERE / f"{name}.svg").write_text(fn() + "\n", encoding="utf-8")
    js = HERE / "_render.js"; js.write_text(RENDER)
    try:
        subprocess.run(["node", str(js), str(ROOT / "site-local"), *FIGURES], check=True)
    finally:
        js.unlink()
