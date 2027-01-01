"""Draft figures of the 12 FY7 task drafts marked "kyllä" in ../ehdotukset.md (work queue 115.B). No figure shows its
answer. Shapes are borrowed from the FY7 chapters' own figures (lessons/FY7/<id>/figures.py).

  python docs/audits/2027-01-02-ohjaus-fy7/kuvat/kuvat.py <built site> [chromium]     (run in fysiikkalabra/)

writes <task id>.svg and <task id>.png (390 px wide, 2x) next to this file; the built site gives KaTeX and site.css."""
import importlib.util, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from figlib import Fig, INK, MUTED, WHITE, RULE, GOOD, IRON, COPPER, ALUMINIUM, METAL_EDGE, SAND, SAND_LIGHT, SAND_DARK, n


def lesson(i):
    spec = importlib.util.spec_from_file_location(f"fy7_{i}", ROOT / f"lessons/FY7/fy7-{i}/figures.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


L1, L3, L4, L5, L6 = (lesson(i) for i in (1, 3, 4, 5, 6))
FIELD, CURRENT, FORCE = GOOD, "#7048e8", L4.FORCE


def text(f, x, y, words, anchor="middle", w=None, color=INK):
    f.tex(x, y, r"\text{" + words + "}", anchor, color, w=w)


def head(f, x, y, ang, color, s=13):
    """A filled arrowhead with its tip at (x, y), pointing at ang (radians, screen coordinates)."""
    c, s_, hw = math.cos(ang), math.sin(ang), s * 0.45
    bx, by = x - c * s, y - s_ * s
    f.path(f"M{n(x)},{n(y)} L{n(bx - s_ * hw)},{n(by + c * hw)} L{n(bx + s_ * hw)},{n(by - c * hw)} Z", color)


def magnet_field():
    f = Fig("d1", 400, "Periaatekuva merkitsemättömästä sauvamagneetista ja sen kenttäviivoista. Nuolenkärkien mukaan viivat "
            "lähtevät magneetin oikeasta päästä, kaartuvat magneetin ympäri ja palaavat vasempaan päähän. Piste P on "
            "magneetin oikean pään vieressä, missä viivat ovat tiheässä. Piste Q on magneetin keskikohdan yläpuolella, "
            "missä viivat ovat harvassa.")
    cx, cy, hw, hh = 300, 200, 80, 20
    poles = [(cx + 62, cy, 1), (cx - 62, cy, -1)]
    inside = lambda x, y: cx - hw <= x <= cx + hw and cy - hh <= y <= cy + hh
    for deg in (12, 30, 50, 72, 98, 128):
        for sg in (1, -1):
            a = math.radians(deg) * sg
            pts = L1.trace(poles, cx + 62 + 26 * math.cos(a), cy - 26 * math.sin(a), inside, box=(14, 14, 586, 386))
            L1.polyline(f, pts)
            if inside(*pts[-1]) or math.hypot(pts[-1][0] - (cx - 62), pts[-1][1] - cy) < 30: L1.head_on(f, pts, 0.5)
            else:
                L1.head_on(f, pts, 0.6)
                mirror = [(2 * cx - px, py) for px, py in reversed(pts)]
                L1.polyline(f, mirror); L1.head_on(f, mirror, 0.4)
    for pts in ([(cx + hw, cy), (586, cy)], [(14, cy), (cx - hw, cy)]):
        L1.polyline(f, pts); L1.head_on(f, pts, 0.55 if pts[0][0] > cx else 0.45)
    L1.bar(f, cx - hw, cy - hh, 2 * hw, 2 * hh, plain=True)
    # Q: above the middle, on the sparse part of the pattern; P: 8 units clear of the right end, on the axis line in the dense
    # bundle, its label up in a free spot with a leader
    f.circle(cx + hw + 14, cy, 6, INK)
    f.line(cx + hw + 16, cy - 6, cx + hw + 40, cy - 46, INK, 1.2)
    f.tex(cx + hw + 43, cy - 57, "P", "middle")
    f.circle(cx, cy - 105, 6, INK)
    f.tex(cx, cy - 129, "Q", "middle")
    return f.svg()


def wire_below():
    f = Fig("d2", 340, "Periaatekuva: pitkä vaakasuora johdin pöydän yläpuolella etelä–pohjois-suunnassa. Virta kulkee "
            "pohjoiseen. Piste P on suoraan johtimen alapuolella. Kuvassa on ilmansuuntaristi: pohjoinen oikealle, itä "
            "viistosti katsojaa kohti ja ylös ylöspäin.")
    f.path("M40,300 L150,190 H585 L475,300 Z", SAND_LIGHT, SAND_DARK, 1.5)
    f.line(90, 110, 545, 110, COPPER, 9, cap="round")
    f.arrow(250, 84, 360, 84, CURRENT, 3.5, 14); f.tex(372, 84, "I", "start", CURRENT)
    f.line(310, 116, 310, 245, MUTED, 1.5, "5 4")
    f.circle(310, 245, 6, INK); f.tex(325, 245, "P", "start")
    ox, oy = 470, 246
    f.arrow(ox, oy, ox + 90, oy, INK, 2.5, 12); text(f, 580, 270, "pohjoinen", "end", 120)
    f.arrow(ox, oy, ox - 38, oy + 38, INK, 2.5, 12); text(f, ox - 44, oy + 56, "itä", "middle", 50)
    f.arrow(ox, oy, ox, oy - 60, INK, 2.5, 12); text(f, ox + 12, oy - 56, "ylös", "start", 60)
    return f.svg()


def coil_side_view():
    f = Fig("d3", 320, "Periaatekuva käämistä etelästä katsottuna. Akseli on itä–länsi-suuntainen: länsi on vasemmalla ja "
            "itä oikealla. Käämin näkyvällä etupuolella virta kulkee jokaisessa kierroksessa alaspäin.")
    x0, dx, cy, rx, ry = 170, 44, 150, 16, 70
    for k in range(7):
        x = x0 + k * dx
        f.path(f"M{x},{cy - ry} A{rx},{ry} 0 0 1 {x},{cy + ry}", stroke=METAL_EDGE, w=2.5)   # far half
    for k in range(7):
        x = x0 + k * dx
        f.path(f"M{x},{cy - ry} A{rx},{ry} 0 0 0 {x},{cy + ry}", stroke=COPPER, w=5)        # near half
        head(f, x - rx, cy + 12, math.pi / 2, CURRENT, 20)
    f.tex(x0 - rx - 26, cy + 12, "I", "middle", CURRENT)
    f.line(x0, cy - ry, x0 - 50, cy - ry - 30, COPPER, 4); f.line(x0 + 6 * dx, cy - ry, x0 + 6 * dx + 50, cy - ry - 30, COPPER, 4)
    f.arrow(300, 275, 100, 275, INK, 2.5, 12); f.arrow(300, 275, 500, 275, INK, 2.5, 12)
    text(f, 100, 298, "länsi", "middle", 80); text(f, 500, 298, "itä", "middle", 80)
    return f.svg()


def three_wires():
    f = Fig("d4", 360, "Periaatekuva: kolme pitkää pystysuoraa johdinta samassa tasossa yhtä suurin välein. Vasemmassa ja "
            "keskimmäisessä johtimessa virta kulkee ylöspäin ja oikeassa alaspäin.")
    for x, up in ((150, True), (300, True), (450, False)):
        f.line(x, 30, x, 290, COPPER, 8, cap="round")
        if up: f.arrow(x + 26, 200, x + 26, 110, CURRENT, 3.5, 15)
        else: f.arrow(x + 26, 110, x + 26, 200, CURRENT, 3.5, 15)
        f.tex(x + 36, 155, "I", "start", CURRENT)
    for x, name in ((150, "vasen"), (300, "keskimmäinen"), (450, "oikea")):
        text(f, x, 325, name, "middle", 150)
    return f.svg()


def motor_loop():
    f = Fig("d5", 360, "Periaatekuva tasavirtamoottorin virtasilmukasta akselin suunnasta katsottuna. Vasemmalla on magneetin "
            "N-napa ja oikealla S-napa. Silmukan taso on vaakasuora eli kentän suuntainen. Vasemmassa sivussa virta kulkee "
            "paperiin päin ja oikeassa paperista ulos. Akseli on silmukan keskellä.")
    L4.pole(f, 30, 80, 70, 200, "N"); L4.pole(f, 500, 80, 70, 200, "S")
    for y in (105, 255): f.arrow(115, y, 485, y, FIELD, 2.5, 13)
    f.tex(470, 278, r"\overline{B}", "end", FIELD)
    f.line(200, 180, 400, 180, COPPER, 6)
    L4.into(f, 200, 180, 16); L4.out(f, 400, 180, 16)
    f.circle(300, 180, 8, INK); text(f, 300, 212, "akseli", "middle", 90)
    text(f, 300, 336, "virtasilmukka", "middle", 180)
    return f.svg()


def speaker_battery():
    f = Fig("d6", 420, "Kaiuttimen poikkileikkaus, periaatekuva: rautainen keskinapa, rengasmagneetti ja etulevy, raossa "
            "puhekela, johon kartio on kiinnitetty. Puhekelan johdot on kytketty paristoon, jonka plus- ja miinusnapa on "
            "merkitty.")
    ay = 160
    f.rect(40, 40, 24, 240, IRON, INK, 2, 3); f.rect(64, 130, 176, 60, IRON, INK, 2, 3)
    f.rect(64, 40, 56, 54, METAL_EDGE, INK, 2, 3); f.rect(64, 226, 56, 54, METAL_EDGE, INK, 2, 3)
    f.rect(120, 40, 56, 54, L4.SPOLE, INK, 2, 3); f.rect(120, 226, 56, 54, L4.SPOLE, INK, 2, 3)
    f.tex(208, ay, r"\text{N}", "middle", WHITE); f.tex(148, 67, r"\text{S}", "middle"); f.tex(148, 253, r"\text{S}", "middle")
    f.rect(126, 121, 142, 4, SAND_DARK); f.rect(126, 195, 142, 4, SAND_DARK)
    for y in (106, 200): f.rect(132, y, 26, 15, COPPER, INK, 1.5, 3)
    f.path("M268,121 L420,20 L434,20 L282,123 Z", SAND_LIGHT, INK, 2)
    f.path("M268,199 L420,300 L434,300 L282,197 Z", SAND_LIGHT, INK, 2)
    f.path("M268,121 Q306,160 268,199", stroke=INK, w=2)
    text(f, 446, 24, "kartio", "start", 90); text(f, 250, 72, "puhekela", "middle", 130); f.line(228, 86, 160, 110, MUTED, 1.5)
    # leads from the coil to the battery
    f.path("M158,114 H250 V345 H238", stroke=INK, w=2.5)
    f.path("M158,207 H190 V345 H208", stroke=INK, w=2.5)
    f.line(208, 325, 208, 365, INK, 3); f.line(238, 335, 238, 355, INK, 6)
    f.tex(192, 378, "+", "middle"); f.tex(256, 378, "-", "middle")
    text(f, 223, 402, "paristo", "middle", 110)
    return f.svg()


def moving_rod():
    f = Fig("d7", 340, "Periaatekuva ylhäältä: suora metallitanko, joka ei ole osa virtapiiriä, liikkuu oikealle nopeudella v "
            "homogeenisessa magneettikentässä. Kenttä osoittaa paperiin päin, mitä kuvaavat tasavälein piirretyt ristit.")
    for x in (90, 170, 250, 350, 430, 510):
        for y in (70, 140, 210, 280): L5.cross(f, x, y)
    f.rect(293, 70, 14, 210, COPPER, INK, 2, 3)
    f.arrow(320, 175, 400, 175, INK, 3.5, 15); f.tex(410, 175, r"\overline{v}", "start", bg=True)
    f.tex(550, 35, r"\overline{B}", "middle", FIELD)
    text(f, 300, 320, "metallitanko", "middle", 170)
    return f.svg()


def ring(f, cx, cy, broken):
    """The same ellipse whole or cut: the cut leaves out the angles 15–60 degrees (clockwise from +x), at the lower front."""
    if broken:
        at = lambda deg: f"{n(cx + 22 * math.cos(math.radians(deg)))},{n(cy + 70 * math.sin(math.radians(deg)))}"
        f.path(f"M{at(60)} A22,70 0 1 1 {at(15)}", stroke=COPPER, w=8)
    else:
        f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="22" ry="70" fill="none" stroke="{COPPER}" stroke-width="8"/>')


def two_rings():
    f = Fig("d8", 430, "Kaksi periaatekuvaa. Kummassakin sauvamagneettia työnnetään pohjoisnapa edellä kohti kuparirengasta. "
            "Ylemmässä kuvassa rengas on ehjä, alemmassa renkaassa on katkos.")
    for y, broken, name in ((110, False, "ehjä rengas"), (310, True, "katkaistu rengas")):
        L6.magnet_h(f, 60, y - 22, 180, 44)
        f.arrow(255, y, 345, y, INK, 3.5, 15); f.tex(300, y - 24, r"\overline{v}", "middle")
        ring(f, 440, y, broken)
        text(f, 440, y + 98, name, "middle", 220)
    return f.svg()


def falling_magnet():
    f = Fig("d9", 420, "Periaatekuva: pystyasennossa oleva sauvamagneetti putoaa kohti paikalleen kiinnitettyä vaakasuoraa "
            "kuparirengasta, jonka läpi se kulkee.")
    f.rect(272, 30, 56, 70, L4.SPOLE, INK, 2.5, 4); f.rect(272, 100, 56, 70, L4.NPOLE, INK, 2.5, 4)
    f.tex(300, 65, r"\text{S}", "middle"); f.tex(300, 135, r"\text{N}", "middle")
    f.arrow(365, 70, 365, 160, INK, 3.5, 15); f.tex(378, 115, r"\overline{v}", "start")
    f.line(300, 176, 300, 336, MUTED, 1.5, "5 4")
    f.add(f'<ellipse cx="300" cy="290" rx="120" ry="34" fill="none" stroke="{COPPER}" stroke-width="9"/>')
    f.rect(140, 280, 40, 20, IRON, INK, 2, 3); f.rect(420, 280, 40, 20, IRON, INK, 2, 3)
    text(f, 300, 358, "kuparirengas", "middle", 180)
    return f.svg()


def coil_end_view():
    f = Fig("d10", 380, "Periaatekuva pyörivästä käämistä akselin suunnasta katsottuna. Vasemmalla on magneetin N-napa ja "
            "oikealla S-napa. Käämin taso on sillä hetkellä vaakasuora eli kentän suuntainen. Käämi pyörii vastapäivään.")
    L4.pole(f, 30, 90, 70, 200, "N"); L4.pole(f, 500, 90, 70, 200, "S")
    for y in (115, 265): f.arrow(115, y, 485, y, FIELD, 2.5, 13)
    f.tex(470, 290, r"\overline{B}", "end", FIELD)
    f.line(210, 190, 390, 190, COPPER, 7)
    for x in (210, 390): f.circle(x, 190, 11, COPPER, INK, 2)
    f.circle(300, 190, 8, INK); text(f, 300, 222, "akseli", "middle", 90)
    r, a0, a1 = 115, math.radians(60), math.radians(120)
    f.path(f"M{n(300 + r * math.cos(a0))},{n(190 - r * math.sin(a0))} A{r},{r} 0 0 0 {n(300 + r * math.cos(a1))},{n(190 - r * math.sin(a1))}", stroke=INK, w=3)
    head(f, 300 + r * math.cos(a1 + 0.1), 190 - r * math.sin(a1 + 0.1), math.atan2(-math.cos(a1 + 0.05), -math.sin(a1 + 0.05)), INK, 16)
    text(f, 300, 40, "pyörimissuunta", "middle", 200)
    text(f, 300, 355, "käämi", "middle", 90)
    return f.svg()


def switch_transformer():
    f = Fig("d11", 420, "Periaatekuva muuntajasta: suljetun rautasydämen vasemmalle puolelle on kierretty ensiökäämi, joka on "
            "kytketty avoimen kytkimen kautta akkuun. Oikealle puolelle kierretty toisiokäämi on kytketty viisarimittariin, "
            "jonka nollakohta on asteikon keskellä.")
    f.path("M190,80 H410 V300 H190 Z M235,125 V255 H365 V125 Z", IRON, INK, 2.5, extra='fill-rule="evenodd"')
    for k in range(6): f.rect(177, 140 + 18 * k, 71, 10, COPPER, INK, 1.5, 4)
    for k in range(4): f.rect(352, 152 + 24 * k, 71, 10, COPPER, INK, 1.5, 4)
    # primary: switch on the upper lead, battery at the bottom of the left side
    f.path("M177,145 H140", stroke=INK, w=2.5); f.circle(140, 145, 5, INK); f.circle(90, 145, 5, INK)
    f.line(90, 145, 132, 115, INK, 3); f.path("M90,145 H60 V180", stroke=INK, w=2.5)
    f.line(40, 180, 80, 180, INK, 3); f.line(50, 196, 70, 196, INK, 6)
    f.path("M60,196 V235 H177", stroke=INK, w=2.5)
    text(f, 115, 85, "kytkin", "middle", 100); text(f, 60, 265, "akku", "middle", 80)
    f.path("M423,157 H510 V165", stroke=INK, w=2.5); f.path("M423,229 H450 V252 H510 V233", stroke=INK, w=2.5)
    L5.meter(f, 510, 195, 38, 0)
    text(f, 520, 282, "mittari", "middle", 100)
    text(f, 212, 340, "ensiökäämi", "middle", 150); text(f, 388, 340, "toisiokäämi", "middle", 150)
    return f.svg()


def rope_slit():
    f = Fig("d12", 380, "Periaatekuva: käsi pitää kiinni köyden päästä. Köysi kulkee levyssä olevan kapean pystysuoran raon "
            "läpi. Nuolet näyttävät kaksi heilutussuuntaa, pystysuunnan ja vaakasuunnan. Raon takana on kysymysmerkki.")
    # the board with its slit, drawn in a slant
    f.path("M330,60 L430,30 V300 L330,330 Z", SAND_LIGHT, SAND_DARK, 2)
    f.path("M376,100 L386,97 V262 L376,265 Z", WHITE, SAND_DARK, 2)
    f.line(90, 180, 381, 180, COPPER, 6, cap="round")
    f.line(434, 180, 540, 180, COPPER, 6, "10 8")
    f.circle(90, 180, 16, SAND, INK, 2); text(f, 90, 300, "käsi", "middle", 70)
    f.arrow(90, 160, 90, 85, INK, 3, 14); f.arrow(90, 200, 90, 270, INK, 3, 14)
    text(f, 106, 90, "pystysuunta", "start", 150)
    f.arrow(106, 178, 168, 134, INK, 3, 14); f.arrow(74, 182, 30, 214, INK, 3, 14)
    text(f, 176, 128, "vaakasuunta", "start", 160)
    f.tex(520, 135, "?", "middle")
    text(f, 385, 355, "rako", "middle", 70)
    return f.svg()


FIGURES = {"fy7-1-L2-10": magnet_field, "fy7-3-L1-10": wire_below, "fy7-3-L2-11": coil_side_view, "fy7-4-L2-10": three_wires,
           "fy7-4-L1-09": motor_loop, "fy7-4-L1-10": speaker_battery, "fy7-5-L1-10": moving_rod, "fy7-6-L1-09": two_rings,
           "fy7-6-L2-10": falling_magnet, "fy7-7-L2-09": coil_end_view, "fy7-8-L1-09": switch_transformer,
           "fy7-15-L1-12": rope_slit}


if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    site = pathlib.Path(sys.argv[1]).resolve()
    page_file = site / "_kuvat.html"
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": sys.argv[2]} if len(sys.argv) > 2 else {}))
        pg = b.new_page(viewport={"width": 390, "height": 800}, device_scale_factor=2)
        for task, draw in FIGURES.items():
            svg = draw()
            (HERE / f"{task}.svg").write_text(svg + "\n", encoding="utf-8")
            page_file.write_text('<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="vendor/katex/katex.min.css">'
                                 '<link rel="stylesheet" href="site.css"><body style="margin:0;background:#fff"><article style="margin:0;padding:10px">'
                                 f'{svg}</article><script src="vendor/katex/katex.min.js"></script><script src="vendor/katex/contrib/auto-render.min.js"></script>'
                                 '<script>renderMathInElement(document.body,{delimiters:[{left:"$",right:"$",display:false}]})</script>', encoding="utf-8")
            pg.goto(page_file.as_uri(), wait_until="load"); pg.evaluate("() => document.fonts.ready")
            pg.locator("article").screenshot(path=str(HERE / f"{task}.png"))
        b.close()
    page_file.unlink()
