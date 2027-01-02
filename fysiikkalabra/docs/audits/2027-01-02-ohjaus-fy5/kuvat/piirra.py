"""Kuvaluonnokset viiteen tehtäväluonnokseen (../ehdotukset.md). Aja kansiossa fysiikkalabra:
python docs/audits/2027-01-02-ohjaus-fy5/kuvat/piirra.py
Kirjoittaa kuvat SVG:nä (scripts/figlib.py) ja PNG:nä, puhelimen leveydellä (390 px). Luonnoksia: ei content/-kansiossa."""
import math, pathlib, sys
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, COLD, COLD_LIGHT, IRON, METAL_EDGE, ALUMINIUM, SAND, SAND_LIGHT, SAND_DARK, GOOD, GOOD_LIGHT, n


def pos(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def arc(cx, cy, r, d0, d1, steps=60):
    return "M" + " L".join(f"{n(x)},{n(y)}" for x, y in (pos(cx, cy, r, d0 + (d1 - d0) * k / steps) for k in range(steps + 1)))


def tanko():
    f = Fig("ehd-tanko", 330, "Vaakasuora tanko on tuen varassa kohdassa O. Vasempaan päähän A on ripustettu punnus, jonka "
            "paino on G1, ja oikeaan päähän B punnus, jonka paino on G2. Etäisyys AO on r1 ja OB on r2.", size=28)
    a, o, b, y = 70, 370, 530, 120
    f.rect(a - 10, y - 8, b - a + 20, 16, ALUMINIUM, INK, 2, 3)
    f.path(f"M{o},{y + 8} L{o - 30},{y + 62} L{o + 30},{y + 62} Z", fill=METAL_EDGE, stroke=INK, w=2)
    f.line(o - 55, y + 62, o + 55, y + 62, INK, 3)
    for x, w, h, lab in ((a, 74, 66, r"G_1"), (b, 90, 84, r"G_2")):
        f.line(x, y + 8, x, y + 70, INK, 2)
        f.rect(x - w / 2, y + 70, w, h, SAND_LIGHT, INK, 2.5, 6)
        f.tex(x, y + 70 + h / 2, lab, "middle")
    f.tex(a, y - 28, r"\text{A}", "middle"); f.tex(o, y - 28, r"\text{O}", "middle"); f.tex(b, y - 28, r"\text{B}", "middle")
    yd = 300
    for x in (a, o, b):
        f.line(x, yd - 16, x, yd + 16, MUTED, 2)
    for x1, x2, lab in ((a, o, r"r_1"), (o, b, r"r_2")):
        mid = (x1 + x2) / 2
        f.arrow(mid - 30, yd, x1 + 2, yd, MUTED, 2, 12); f.arrow(mid + 30, yd, x2 - 2, yd, MUTED, 2, 12)
        f.tex(mid, yd, lab, "middle")
    return f.svg()


def kaari():
    f = Fig("ehd-kaari", 420, "Pöytä ylhäältä katsottuna. Kaareva reuna muodostaa kolme neljäsosaa ympyrästä ja päättyy "
            "kohtaan P. Kiekko liukuu reunan sisäpintaa pitkin kohti kohtaa P.", size=28)
    cx, cy, R, r = 280, 210, 160, 22
    f.rect(40, 16, 520, 388, SAND_LIGHT, SAND_DARK, 2, 14)
    f.path(arc(cx, cy, R, 90, 360), stroke=IRON, w=12, extra='stroke-linecap="round"')
    inner = R - 6 - r
    f.path(arc(cx, cy, inner, 278, 322), stroke=MUTED, w=3, extra='stroke-dasharray="8 8"')
    x, y = pos(cx, cy, inner, 338)
    f.circle(x, y, r, COLD_LIGHT, INK, 2.5)
    px, py = pos(cx, cy, R, 0)
    f.circle(px, py, 6, INK)
    f.tex(px + 24, py + 4, r"\text{P}")
    f.tex(cx - R + 40, cy + R - 4, r"\text{reuna}", "middle")
    return f.svg()


def pyora():
    f = Fig("ehd-pyora", 460, "Telineeseen nostettu pyörä sivulta. Pyörä pyörii myötäpäivään. Renkaan ylimmässä kohdassa "
            "on kurapisara.", size=28)
    cx, cy, R = 300, 230, 160
    f.circle(cx, cy, R, "none", INK, 18); f.circle(cx, cy, R - 17, "none", METAL_EDGE, 5)
    for k in range(12):
        x, y = pos(cx, cy, R - 19, 30 * k + 15)
        f.line(cx, cy, x, y, METAL_EDGE, 2)
    f.line(cx, cy, cx - 80, 432, IRON, 10, cap="round"); f.line(cx, cy, cx + 80, 432, IRON, 10, cap="round")
    f.line(60, 436, 540, 436, INK, 3)
    f.circle(cx, cy, 13, IRON, INK, 2.5)
    y = cy - R - 9
    f.path(f"M{cx},{y - 30} C{cx + 6},{y - 18} {cx + 14},{y - 12} {cx + 14},{y - 3} A14,14 0 1 1 {cx - 14},{y - 3} "
           f"C{cx - 14},{y - 12} {cx - 6},{y - 18} {cx},{y - 30} Z", fill="#8a5a2b", stroke=INK, w=2)
    f.tex(cx + 34, y - 20, r"\text{kurapisara}")
    # the direction of rotation, on the left low side, away from the drop (clockwise: upwards there)
    ra = R + 34
    f.path(arc(cx, cy, ra, 220, 178, 24), stroke=INK, w=3)
    (x0, y0), (x1, y1) = pos(cx, cy, ra, 181), pos(cx, cy, ra, 170)
    f.arrow(x0, y0, x1, y1, INK, 3, 18)
    return f.svg()


def ympyra():
    f = Fig("ehd-liikenneympyra", 460, "Liikenneympyrä ylhäältä katsottuna. Auto on ympyrän oikeassa reunassa kohdassa P, "
            "ja sen nopeus osoittaa kuvassa ylöspäin.", size=28)
    cx, cy = 270, 240
    f.circle(cx, cy, 200, ALUMINIUM, INK, 2.5)
    f.circle(cx, cy, 90, GOOD_LIGHT, INK, 2.5)
    f.path(arc(cx, cy, 152, 0, 360, 90), stroke=WHITE, w=4, extra='stroke-dasharray="16 16"')
    x = cx + 152
    f.arrow(x, cy - 40, x, cy - 136, COLD, 6, 22)
    f.rect(x - 25, cy - 42, 50, 84, SAND, INK, 2.5, 12)
    f.rect(x - 18, cy - 24, 36, 20, COLD_LIGHT, INK, 1.5, 4); f.rect(x - 18, cy + 18, 36, 12, COLD_LIGHT, INK, 1.5, 4)
    f.circle(x, cy + 2, 6, INK)
    f.tex(x - 38, cy + 2, r"\text{P}", "middle")
    f.tex(x + 40, cy - 125, r"\overline{v}", color=COLD)
    return f.svg()


def spektri():
    f = Fig("ehd-spektri", 400, "Spektri: vaaka-akselilla taajuus, pystyakselilla amplitudi. Pylväät taajuuksilla 200, 400 "
            "ja 600 hertsiä; 200 hertsin pylväs on korkein ja 600 hertsin matalin.", size=28)
    x0, y0 = 90, 320
    for x, h, lab in ((210, 220, "200"), (340, 140, "400"), (470, 70, "600")):
        f.rect(x - 22, y0 - h, 44, h, COLD_LIGHT, COLD, 3)
        f.line(x, y0, x, y0 + 8, INK, 2)
        f.tex(x, y0 + 30, lab, "middle")
    f.arrow(x0, y0, 570, y0, INK, 3, 16); f.arrow(x0, y0, x0, 40, INK, 3, 16)
    f.tex(x0, 22, r"A", "middle")
    f.tex(590, y0 + 66, r"f\ (\text{Hz})", "end")
    return f.svg()


FIGS = {"fy5-2-L1-09": tanko, "fy5-3-L1-14": kaari, "fy5-3-L2-09": pyora, "fy5-4-L1-09": ympyra, "fy5-12-L1-10": spektri}


def main():
    v = (ROOT / "templates/vendor/katex").as_uri()
    with sync_playwright() as p:
        exe = pathlib.Path("/opt/pw-browsers/chromium")
        b = p.chromium.launch(executable_path=str(exe)) if exe.is_file() else p.chromium.launch()
        page = b.new_page(viewport={"width": 390, "height": 600}, device_scale_factor=2)
        for name, fn in FIGS.items():
            svg = fn()
            (HERE / f"{name}.svg").write_text(svg + "\n")
            tmp = HERE / "_sivu.html"
            tmp.write_text(f'<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="{v}/katex.min.css">'
                           f'<style>body{{margin:0;padding:12px;background:#fff;color:#1f2933;font-family:sans-serif}}svg{{width:100%;height:auto;display:block}}.katex{{font-size:1em}}</style>'
                           f'<div id="k">{svg}</div><script src="{v}/katex.min.js"></script><script src="{v}/contrib/auto-render.min.js"></script>'
                           '<script>renderMathInElement(document.body,{delimiters:[{left:"$",right:"$",display:false}]})</script>')
            page.goto(tmp.as_uri()); page.wait_for_timeout(500)
            page.locator("#k").screenshot(path=str(HERE / f"{name}.png"))
            tmp.unlink()
        b.close()


if __name__ == "__main__":
    main()
