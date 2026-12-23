"""Luonnosten piirtokoodi (FY3–FY4:n kuvakorjaukset). Ajetaan vain fysiikkalabran KOPIOON, ei koskaan oikeaan kansioon:

    git archive HEAD fysiikkalabra | tar x -C <tmp>
    python3 apply.py <tmp>/fysiikkalabra

Muutokset tehdään kopion figures.py-, sisältö-, sim.js- ja kuvatiedostoihin; sen jälkeen kopio rakennetaan
(scripts/build.py) ja kuvat kaapataan (capture.py). Jokaisen korvauksen on osuttava täsmälleen odotetun monta kertaa."""
import pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

ROOT = pathlib.Path(sys.argv[1]).resolve()
assert not (ROOT.parent / ".git").exists(), "aja vain kopioon"


def sub(path, old, new, count=1):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    assert s.count(old) == count, f"{path}: {s.count(old)} x {old[:70]!r}, odotettiin {count}"
    p.write_text(s.replace(old, new), encoding="utf-8")


def append(path, text):
    p = ROOT / path
    p.write_text(p.read_text(encoding="utf-8") + text, encoding="utf-8")


# ------------------------------------------------------------------ kuvatiedostojen apuvälineet
S = 4  # ylinäytteistys


def load(rel):
    return Image.open(ROOT / "assets/pics" / rel).convert("RGB")


def save(im, rel):
    im.save(ROOT / "assets/pics" / rel, "WEBP", quality=92, method=6)


def fill_rows(im, box, left=None, right=None):
    """Täyttää suorakulmion rivi kerrallaan vierestä otetulla värillä (vaakasuorat taustarakenteet säilyvät)."""
    a = np.array(im).astype(float)
    x0, y0, x1, y1 = box
    lx = x0 - 3 if left is None else left
    rx = x1 + 3 if right is None else right
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    a[y0:y1, x0:x1] = a[y0:y1, lx][:, None, :] * (1 - t) + a[y0:y1, rx][:, None, :] * t
    return Image.fromarray(a.round().astype(np.uint8))


def overlay(im, draw):
    """Piirtää muodot nelinkertaisena ja pienentää: tasoitetut reunat."""
    big = im.resize((im.width * S, im.height * S), Image.LANCZOS)
    d = ImageDraw.Draw(big)
    draw(d)
    out = big.resize(im.size, Image.LANCZOS)
    mask = Image.new("L", big.size, 0)
    m = ImageDraw.Draw(mask)

    class M:                                   # sama piirto maskiin: vain piirretyt kohdat vaihtuvat
        def polygon(self, pts, fill=None): m.polygon(pts, fill=255)
        def rectangle(self, b, fill=None, outline=None, width=1): m.rectangle(b, fill=255)
        def rounded_rectangle(self, b, radius=0, fill=None, outline=None, width=1): m.rounded_rectangle(b, radius, fill=255)
        def line(self, pts, fill=None, width=1): m.line(pts, fill=255, width=width)
    draw(M())
    mask = mask.resize(im.size, Image.LANCZOS).point(lambda v: 255 if v else 0)
    res = im.copy()
    res.paste(out, (0, 0), mask)
    return res


def arrow(d, x1, y1, x2, y2, color, shaft, head, headlen):
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    px, py = -uy, ux
    headlen = min(headlen, L * 0.65)
    bx, by = x2 - ux * headlen, y2 - uy * headlen
    pts = [(x1 + px * shaft / 2, y1 + py * shaft / 2), (bx + px * shaft / 2, by + py * shaft / 2),
           (bx + px * head / 2, by + py * head / 2), (x2, y2), (bx - px * head / 2, by - py * head / 2),
           (bx - px * shaft / 2, by - py * shaft / 2), (x1 - px * shaft / 2, y1 - py * shaft / 2)]
    d.polygon([(a * S, b * S) for a, b in pts], fill=color)


def figures(lesson):
    r = subprocess.run([sys.executable, "scripts/figures.py", lesson], cwd=ROOT, capture_output=True, text=True)
    print(lesson, r.stdout.strip().splitlines()[-1] if r.stdout else r.stderr[-800:])
    assert r.returncode == 0, r.stderr


# ================================================================== 1. virheet
# fy4-17 KUVA 2: alumiinikappale pienempi (sivu 36, puu 50): tilavuussuhde (36/50)^3 = 0,373
p = "lessons/FY4/fy4-17/figures.py"
sub(p, '''    block(f, ox + 50, by, 50, 50, kind, f"fy417-bl{ox}")''',
    '''    s = 36 if sub == "sink" else 50                                  # alumiini: V = (36/50)^3 = 0,37 puukappaleesta
    block(f, ox + 75 - s / 2, by, s, s, kind, f"fy417-bl{ox}")''')
sub(p, "Vasemmalla alumiinikappale on kokonaan veden alla", "Vasemmalla puukappaletta pienempi alumiinikappale on kokonaan veden alla")

# fy4-13 KUVA 31–32: kolme vaunua samassa mittakaavassa
append("lessons/FY4/fy4-13/figures.py", r'''

def vaunut():
    """Exercise L3-04: the three wagons' force diagrams on one scale (5 units per kN); G and N shortened."""
    f = Fig("fy413-vaunut", 620, "Kolmen vaunun voimakuviot allekkain samassa mittakaavassa, vaunu suorakulmiona, liike oikealle. "
            "Vaunu 1: veturin voima F = 27 kN oikealle ja kytkimen voima K12 = 15 kN vasemmalle. Vaunu 2: K12 = 15 kN oikealle, "
            "yhtä pitkänä kuin vaunussa 1, ja K23 = 6 kN vasemmalle. Vaunu 3: K23 = 6 kN oikealle, yhtä pitkänä kuin vaunussa 2. "
            "Jokaisessa vaunussa paino alas ja tukivoima ylös kumoavat toisensa; pystysuorat nuolet on piirretty lyhennettyinä. "
            "Kiihtyvyys 0,50 metriä sekunnissa toiseen oikealle.", width=510, size=26)
    S, w, h, cx = 5.0, 112, 58, 226
    kn = {"F": 27.0, "K12": 15.0, "K23": 6.0}
    for i, (m, gl) in enumerate(((24, 90), (18, 78), (12, 68))):
        cy = 82 + i * 206
        f.tex(8, cy - 66, r"\text{vaunu %d}" % (i + 1), "start", MUTED)
        ground(f, cx - 90, cx + 90, cy + h / 2)
        d = FBD(f, S, body=(cx, cy, w, h), m=m, a=(0.5, 0))
        g = gl / S                                                        # drawn length of G and N (shortened)
        d.force("G", (0, -g), (cx, cy), "gravity", tex=r"\overline{G}_%d" % (i + 1), lab=(-26, 6))
        d.force("N", (0, g), (cx + 26, cy + h / 2), "normal", surface=0, tex=r"\overline{N}", lab=(24, -6))
        if i == 0:
            d.force("F", (kn["F"], 0), (cx + w / 2, cy), "applied", tex=r"\overline{F}", lab=(22, -2))
            d.force("K12", (-kn["K12"], 0), (cx - w / 2, cy), "applied", tex=r"\overline{K}_{12}", lab=(-28, -2))
        elif i == 1:
            d.force("K12", (kn["K12"], 0), (cx + w / 2, cy), "applied", tex=r"\overline{K}_{12}", lab=(28, -2))
            d.force("K23", (-kn["K23"], 0), (cx - w / 2, cy), "applied", tex=r"\overline{K}_{23}", lab=(-28, -2))
        else:
            d.force("K23", (kn["K23"], 0), (cx + w / 2, cy), "applied", tex=r"\overline{K}_{23}", lab=(28, -2))
        d.draw()
        d.motion(r"\overline{a}", (1, 0), (424, cy - 66), 50)
    return f.svg()


FIGURES["vaunut"] = vaunut
''')
p = "content/fi/FY4/fy4-13/exercises/solutions.md"
s = (ROOT / p).read_text(encoding="utf-8")
a = s.index("```voimakuvio\npinta 0\nG_1 30")
b = s.index("**Kaava:**", a)
(ROOT / p).write_text(s[:a] + '<svg data-fig="fy4-13/vaunut"></svg>\n' + s[b:], encoding="utf-8")

# fy4-3 KUVA 29–30: paino ja tukivoima; ilmanvastukset työntöinä; kärry ja hevonen samassa vaakamittakaavassa
append("lessons/FY4/fy4-3/figures.py", r"""

class _ShortHeads(FBD):
    "Arrows shorter than 30 units: the head is 55 % of the true length, so that 40 N and 30 N stay different and have a shaft."
    def _arrow(self, x, solid, size):
        (x1, y1), (x2, y2) = self._ends(x)
        L = math.hypot(x2 - x1, y2 - y1)
        if L >= 30: return super()._arrow(x, solid, size)
        from fbd import FORCE
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        head, hw = 0.55 * L, 5.5
        bx, by = x2 - ux * head, y2 - uy * head
        self.f.line(x1, y1, bx + ux, by + uy, FORCE, 3)
        self.f.path(f"M{x2:.1f},{y2:.1f} L{bx - uy * hw:.1f},{by + ux * hw:.1f} L{bx + uy * hw:.1f},{by - ux * hw:.1f} Z", fill=FORCE)
        d = x["lab"]
        self.f.tex(x1 + d[0], y1 + d[1], x["tex"], "middle", FORCE, size=size)


def karry_hevonen():
    "Exercise L3-04: the cart and the horse, horizontal forces on one scale (0,45 units per newton); G and N shortened."
    f = Fig("fy43-karry-hevonen", 470, "Kaksi voimakuviota allekkain, vaakasuorat voimat samassa mittakaavassa, liike oikealle. "
            "Kärry: köyden voima T = 450 N oikealle, vierimisvastus Fr = 410 N vasemmalle tien pinnassa ja ilmanvastus Fk = 40 N, "
            "jonka kärki on kärryn etupinnassa. Hevonen: tien voima Ft = 480 N oikealle tien pinnassa, köyden voima T = 450 N "
            "vasemmalle, yhtä pitkänä kuin kärryn kuviossa, ja ilmanvastus Fh = 30 N, jonka kärki on etupinnassa. Kummassakin paino "
            "alas ja tukivoima ylös kumoavat toisensa; pystysuorat nuolet on piirretty lyhennettyinä.")
    S, w, h = 0.45, 96, 60
    for i, (name, cx, cy, gl) in enumerate(((r"\text{kärry}", 290, 100, 84), (r"\text{hevonen}", 282, 330, 84))):
        f.tex(14, cy - 70, name, "start", MUTED)
        ground(f, cx - 110, cx + 110, cy + h / 2)
        d = _ShortHeads(f, S, body=(cx, cy, w, h), a_dir=(0, 0))
        g = gl / S                                                 # drawn length of G and N (shortened)
        d.force("G", (0, -g), (cx, cy), "gravity", lab=(-24, -2))
        d.force("N", (0, g), (cx + 24, cy + h / 2), "normal", surface=0, tex=r"\overline{N}", lab=(22, -4))
        if i == 0:
            d.force("T", (450, 0), (cx + w / 2, cy - 8), "applied", tex=r"\overline{T}", lab=(16, -18))
            d.force("F_r", (-410, 0), (cx - w / 2, cy + h / 2), "friction", surface=0, tex=r"\overline{F}_\text{r}", lab=(-4, -24))
            d.force("F_k", (-40, 0), (cx + w / 2, cy + 14), "drag", v_rel=(1, 0), tex=r"\overline{F}_\text{k}", lab=(28, -8), push=True)
        else:
            d.force("F_t", (480, 0), (cx + w / 2, cy + h / 2), "friction", surface=0, tex=r"\overline{F}_\text{t}", lab=(-4, 24))
            d.force("T", (-450, 0), (cx - w / 2, cy - 8), "applied", tex=r"\overline{T}", lab=(-6, -24))
            d.force("F_h", (-30, 0), (cx + w / 2, cy + 4), "drag", v_rel=(1, 0), tex=r"\overline{F}_\text{h}", lab=(24, -10), push=True)
        d.draw()
    f.line(14, 205, 586, 205, RULE, 1.5, "6 6")
    return f.svg()


FIGURES["karry-hevonen"] = karry_hevonen
""")
p = "content/fi/FY4/fy4-3/exercises/solutions.md"
s = (ROOT / p).read_text(encoding="utf-8")
a = s.index("```voimakuvio\npinta 0\nT 450 oikea")
b = s.index("**Kaava:**", a)
(ROOT / p).write_text(s[:a] + '<svg data-fig="fy4-3/karry-hevonen"></svg>\n' + s[b:], encoding="utf-8")
sub(p, "Hevosen ja kärryn voimat ovat eri kuvioissa.",
    "Hevosen ja kärryn voimat ovat eri kuvioissa. Pystysuunnassa paino ja tien tukivoima kumoavat toisensa (pystynuolet on piirretty lyhennettyinä).")

# ================================================================== 2. vastauksen paljastavat
# fy4-6 KUVA 14: kaikkien neljän laatikon täyttö samaksi (#f6f1e6)
for k in "abcd":
    im = load(f"fy4/fy4-6-valitse-{k}.webp")
    a = np.array(im).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    light = (r > 200) & (g > 190) & (b > 170)          # ei ääriviivaa eikä punaista nuolta
    # täyttöalueet = vaaleat alueet, joihin ei pääse kuvan reunasta (tulvatäyttö)
    lm = Image.fromarray(np.where(light, 255, 0).astype(np.uint8)).copy()
    ImageDraw.floodfill(lm, (0, 0), 128)
    inside = np.array(lm) == 255
    a[inside] = (246, 241, 230)
    save(Image.fromarray(a.astype(np.uint8)), f"fy4/fy4-6-valitse-{k}.webp")
    print("valitse", k, int(inside.sum()), "px")

# fy4-2 KUVA 1: vaihtoteksti ei kerro suhdetta; nopeusnuolet 1 : 2 : 3 : 4
p = "lessons/FY4/fy4-2/figures.py"
sub(p, "välit kasvavat alaspäin suhteessa 1 : 3 : 5 : 7, ja", "välit kasvavat alaspäin, ja")
sub(p, "ovat kiven kulkemat matkat, ja ne kasvavat 1 : 3 : 5 : 7.", "ovat kiven kulkemat matkat, ja ne kasvavat alaspäin.")
sub(p, "Mittakaava ei ole tarkka, välien suhteet ovat.", "Mittakaava ei ole tarkka.")
for q in ("content/fi/FY4/fy4-2/lesson.md",):
    sub(q, "välit kasvavat alaspäin suhteessa 1 : 3 : 5 : 7, ja", "välit kasvavat alaspäin, ja")
    sub(q, "ovat kiven kulkemat matkat, ja ne kasvavat 1 : 3 : 5 : 7.", "ovat kiven kulkemat matkat, ja ne kasvavat alaspäin.")
    sub(q, "Mittakaava ei ole tarkka, välien suhteet ovat.", "Mittakaava ei ole tarkka.")
im = load("fy4/fy4-2-hero.webp")
# neljäs nuoli (106 px = 4 × 80/3) on jo oikean mittainen: sitä ei piirretä uudelleen (roiskerenkaat säilyvät)
for y0, y1 in ((212, 259), (314, 373), (464, 544)):
    im = fill_rows(im, (886, y0, 920, y1))
# kaiteen pystypuu ja ylin kaide ensimmäisten nuolten alta takaisin
post = (176, 92, 30)
im = overlay(im, lambda d: d.rectangle([900 * S, 212 * S, 904 * S, 318 * S], fill=post))
BLUE = (8, 104, 208)
u = 80 / 3                                    # v ∝ t: yksi aikaväli = 20 yksikköä 1200-levyisessä kuvassa
for n, cy in enumerate((246, 345, 503), 1):
    L = n * u
    im = overlay(im, lambda d: arrow(d, 902, cy - L / 2, 902, cy + L / 2, BLUE, 9, 24, 18))
save(im, "fy4/fy4-2-hero.webp")

# fy3-13 KUVA 5: tekstivastine antaa lähtötiedot, ei päätelmää
sub("content/fi/FY3/fy3-13/inquiry.json",
    "Suora s1 kulkee jokaisen ±1 kPa:n virhejanan kautta ja koskettaa janojen päitä lämpötiloissa 10 °C ja 85 °C. Suora s2 on vielä jyrkempi: se kulkee janojen alapuolelta lämpötilassa 10 °C ja yläpuolelta lämpötiloissa 70 °C, 85 °C ja 100 °C.",
    "Pisteet (°C; kPa): (10; 105), (25; 110), (40; 116), (55; 122), (70; 127), (85; 132), (100; 138), jokaisella virhejana ±1 kPa. Suora s1 kulkee pisteiden (10 °C; 104,0 kPa) ja (85 °C; 133,0 kPa) kautta. Suora s2 kulkee pisteiden (10 °C; 103,1 kPa) ja (100 °C; 140,9 kPa) kautta.")

# ================================================================== 3. fy4-3 kone
p = "lessons/FY4/fy4-3/figures.py"
sub(p, "    cx, cy, w, h = 410, 176, 110, 80\n", "    cx, cy, w, h = 440, 176, 110, 80\n")
for i, dy, lab in ((1, 2, "(-22, -12)"), (2, 30, "(-22, 10)")):
    old = "(22, -2)" if i == 1 else "(22, 4)"
    sub(p, f'd.force("F_{i}", (48, 0), (cx + w / 2, cy + {dy}), "applied", tex=r"\\overline{{F}}_{i}", lab={old})',
        f'd.force("F_{i}", (48, 0), (cx - w / 2, cy + {dy}), "applied", tex=r"\\overline{{F}}_{i}", lab={lab}, push=True)')
sub(p, "lähtevät rungon etureunasta \"\n            \"eteenpäin ja ovat yhtä pitkät.",
    "tulevat takaa, ja niiden kärjet \"\n            \"ovat rungon takareunassa; ne ovat yhtä pitkät.")

# ================================================================== 4. muut harhaanjohtavat
# fy3-1 KUVA 2: vain vaihtoteksti
sub("lessons/FY3/fy3-1/figures.py", 'Kunkin kappaleen paino G on "\n            "alaspäin osoittava nuoli.',
    'Alaspäin osoittava nuoli on vasemmalla kappaleen paino G "\n            "ja oikealla kahden kappaleen yhteinen paino 2G, kaksi kertaa niin pitkä.')
figures("fy3-1")

# fy3-4 KUVA 3: Δp, alaa A koskeva veden paine
p = "lessons/FY3/fy3-4/figures.py"
sub(p, '''f.tex(392, 130, r"\\text{paine pohjalla}", "start")''',
    '''f.tex(392, 118, r"\\text{veden paine}", "start")\n    f.tex(392, 148, r"\\text{alalla } A", "start")''')
sub(p, '''r"p = \\dfrac{G}{A} = \\rho g h", "start", size=28)''', '''r"\\Delta p = \\dfrac{G}{A} = \\rho g h", "start", size=28)''')
s=(ROOT / p).read_text(encoding="utf-8")
import re
s, n = re.subn(r'f\.tex\(392, (\d+), r"\\Delta p', lambda m: f'f.tex(392, {int(m[1]) + 14}, r"\\Delta p', s)
assert n == 1
(ROOT / p).write_text(s, encoding="utf-8")
s = (ROOT / p).read_text(encoding="utf-8")
assert "p = G/A = ρgh" in s
s = s.replace('painaa "\n            "pohjaa alaspäin, ja paine on paino jaettuna alalla, p = G/A = ρgh',
              'painaa "\n            "patsaan alapintaa alaspäin, ja veden aiheuttama paine on paino jaettuna alalla, Δp = G/A = ρgh')
assert "Δp = G/A = ρgh" in s
(ROOT / p).write_text(s, encoding="utf-8")
figures("fy3-4")

# fy3-6 KUVA 4: ei lämpönuolta lopputilassa
p = "lessons/FY3/fy3-6/figures.py"
sub(p, '            f.block_arrow(mx + 28, my + 23, mx + 84, my + 23, "url(#fy36-heat)", 14, 30, 24)\n'
       '            f.tex(mx + 56, my - 10, "Q", "middle", bg=True)\n', "")
save(fill_rows(load("fy3/fy3-6-calorimeter.webp"), (1054, 620, 1200, 700)), "fy3/fy3-6-calorimeter.webp")
figures("fy3-6")

# fy3-7 KUVA 11: vaakasuorat osat mittakaavassa (1 kg, jää −30 °C:sta höyry 120 °C:seen)
q = [2.09 * 30, 334, 4.19 * 100, 2260, 2.0 * 20]        # kJ: jää, sulaminen, vesi, höyrystyminen, höyry
x = [0]
for v in q: x.append(x[-1] + v * 380 / sum(q))
pts = [(round(x[i], 1), t) for i, t in enumerate((-30, 0, 0, 100, 100, 120))]
print("fy3-7 pisteet", pts)
p = "lessons/FY3/fy3-7/figures.py"
sub(p, "pts = [(0, -30), (18, 0), (54, 0), (174, 100), (360, 100), (372, 120)]", f"pts = {pts}")
sub(p, '''f.tex(ax.X(3), ax.Y(32), r"\\text{jää}", "start", bg=True)''', '''f.tex(ax.X(9), ax.Y(-12), r"\\text{jää}", "start")''')
sub(p, '''f.tex(ax.X(60), ax.Y(-17), r"\\text{sulaa}\\quad Q = sm", "start")''', '''f.tex(ax.X(22), ax.Y(-38), r"\\text{sulaa}\\quad Q = sm", "start")''')
sub(p, '''f.tex(ax.X(150), ax.Y(22), r"\\text{vesi}", "start")''', '''f.tex(ax.X(86), ax.Y(42), r"\\text{vesi}", "start")''')
sub(p, '''f.tex(ax.X(267), ax.Y(120), r"\\text{kiehuu}\\quad Q = rm", "middle")''', '''f.tex(ax.X(238), ax.Y(120), r"\\text{kiehuu}\\quad Q = rm", "middle")''')
s = (ROOT / p).read_text(encoding="utf-8")
old = 'osien jyrkkyys on noin kaksinkertainen veden osaan verrattuna; vaakasuorien osien pituudet eivät ole "\n            "mittakaavassa.'
assert old in s
s = s.replace(old, 'osien jyrkkyys on noin kaksinkertainen veden osaan verrattuna. Vaakasuorien osien pituudet ovat "\n            "mittakaavassa: kiehuminen vaatii noin 6,8 kertaa niin paljon energiaa kuin sulaminen.')
(ROOT / p).write_text(s, encoding="utf-8")
figures("fy3-7")

# fy3-9 KUVA 3: lämpö Q tulee ulkoa kuumaan sylinteriin; tilojen välinen nuoli on harmaa siirtymänuoli
p = "lessons/FY3/fy3-9/figures.py"
sub(p, '    f.block_arrow(128, 290, 164, 290, HEAT, 14, 26, 16)\n    f.tex(146, 318, r"Q", "middle")\n',
    '    f.arrow(138, 290, 166, 290, MUTED, 2.5, 11)\n    f.block_arrow(83, 382, 83, 342, HEAT, 14, 26, 16)\n    f.tex(114, 363, r"Q", "middle")\n')
sub(p, '    f.block_arrow(438, 290, 462, 290, HEAT, 14, 26, 14)\n    f.tex(450, 318, r"Q", "middle")\n',
    '    f.arrow(438, 290, 462, 290, MUTED, 2.5, 11)\n    f.block_arrow(383, 382, 383, 342, HEAT, 14, 26, 16)\n    f.tex(414, 363, r"Q", "middle")\n')
sub(p, 'f.tex(x + w / 2, base + 24, tn + r"\\text{, }" + vn, "middle")', 'f.tex(x + w / 2, base + (56 if vn == "V_1" else 24), tn + r"\\text{, }" + vn, "middle")')
sub(p, 'f.tex(x + w / 2, base + 24, tn + r"\\text{, }" + pn, "middle")', 'f.tex(x + w / 2, base + (56 if pn == "p_1" else 24), tn + r"\\text{, }" + pn, "middle")')
s = (ROOT / p).read_text(encoding="utf-8")
old = 'p₂ kohdalle.")'
assert s.count(old) == 1
(ROOT / p).write_text(s.replace(old, 'p₂ kohdalle. Lämpö Q tulee kaasuun ulkopuolelta: oranssi nuoli lämmitettävän (T₁) astian alla osoittaa astian pohjaan.")'), encoding="utf-8")
im = load("fy3/fy3-9-iso-processes.webp")
im = fill_rows(im, (330, 682, 426, 768), left=327, right=427)
im = fill_rows(im, (1083, 682, 1143, 768), left=1082, right=1143)
# astioiden pohja on y = 850 (kuvan korkeus 1049): lämpönuoli alta, kärki pohjassa
GREY, ORANGE = (107, 116, 128), (232, 89, 12)
def iso(d):
    for x1, x2 in ((344, 414), (1092, 1136)):
        arrow(d, x1, 725, x2, 725, GREY, 6, 22, 20)
    for cx in (209, 968):
        arrow(d, cx, 958, cx, 856, ORANGE, 35, 65, 40)
save(overlay(im, iso), "fy3/fy3-9-iso-processes.webp")
figures("fy3-9")

# fy3-11 KUVA 2: paineen voima kaasun puoleiselta pinnalta
p = "lessons/FY3/fy3-11/figures.py"
sub(p, "f.arrow(p2 + 9, 130, 536, 130, HOT, 5, 22)", "f.arrow(300, 142, p2 - 7, 142, HOT, 5, 22)")
sub(p, 'f.tex(478, 100, r"F = pA", "middle", HOT)', 'f.tex(350, 171, r"F = pA", "middle", HOT, bg=True)')
sub(p, 'f.tex(335, 130, r"\\Delta V", "middle", bg=True)', 'f.tex(335, 100, r"\\Delta V", "middle", bg=True)')
im = load("fy3/fy3-11-piston-work.webp")
im = fill_rows(im, (1133, 335, 1420, 402), left=1430, right=1435)
# vanhan nuolen jäänne männän ulkopinnalla: männän reuna kopioidaan puhtaalta riviltä
a = np.array(im)
a[335:402, 1125:1133] = a[320:321, 1125:1133]
im = Image.fromarray(a)
im = overlay(im, lambda d: arrow(d, 800, 379, 1090, 379, (196, 36, 40), 15, 52, 56))
save(im, "fy3/fy3-11-piston-work.webp")
figures("fy3-11")

# fy3-12 KUVA 9: umpiseinän läpi yksi nuoli
p = "lessons/FY3/fy3-12/figures.py"
sub(p, "f.arrow(28, 100, 272, 100, HEAT, 7, 24); f.arrow(272, 150, 28, 150, HEAT, 2.5, 12)", "f.arrow(28, 125, 272, 125, HEAT, 4, 18)")
sub(p, "Kaksi oranssia nuolta kulkee seinän läpi: paksu sisältä ulos ja ohut ulkoa sisälle.", "Yksi oranssi nuoli kulkee umpinaisen seinän läpi sisältä ulos.")
sub("content/fi/FY3/fy3-12/exercises/exercises.json", " Lämpösäteilyä lähtee kyllä myös kylmästä ulkoa sisälle, mutta lämpimämmästä lähtee enemmän.", "")

# fy3-13 KUVA 1: jää kelluu, noin 8 % pinnan yläpuolella
p = "lessons/FY3/fy3-13/figures.py"
sub(p, "((30, 300), (80, 296), (130, 304), (60, 330), (110, 336))", "((5, 287), (43, 287), (81, 287), (119, 287), (157, 287))")
im = load("fy3/fy3-13-hero.webp")
im = fill_rows(im, (135, 398, 340, 502), left=118, right=352)
def ice(d):
    for k in range(5):
        x0 = 117 + k * 50
        d.rounded_rectangle([x0 * S, 392.5 * S, (x0 + 46) * S, 434.5 * S], 9 * S, fill=(157, 212, 255), outline=(16, 34, 55), width=3 * S)
im = overlay(im, ice)
# vedenpinta näkyviin myös kappaleiden kohdalle: kappaleesta noin 8 % jää pinnan yläpuolelle
save(overlay(im, lambda d: d.rectangle([113 * S, 396 * S, 366 * S, 397 * S], fill=(35, 105, 170))), "fy3/fy3-13-hero.webp")

# fy3-10 KUVA 1: katto, jota pallo koskettaa
im = load("fy3/fy3-10-hero.webp")
a = np.array(im).astype(int)
top = a[3:27]
bg = (top[..., 0] > 200) & (top[..., 1] > 200)        # vain tausta, ei reunaviivaa eikä palloa
yy = np.arange(3, 27)[:, None]
top[bg & (yy < 22)] = (255, 255, 255)
top[bg & (yy >= 22)] = (178, 168, 146)
a[3:27] = top
save(Image.fromarray(a.astype(np.uint8)), "fy3/fy3-10-hero.webp")

# fy3-14 KUVA 3: s·m_j koskee koko sulatusta
p = "lessons/FY3/fy3-14/figures.py"
sub(p, "f.tex(401, 170.08, 's\\\\,m_\\\\text{j}', 'middle', w=90)", "f.tex(330, 250, 's\\\\,m_\\\\text{j}', 'end', w=70)")
sub(p, "    f.tex(472, 150.08, '\\\\text{jäätä jää}'", "    f.add('<path d=\"M345,124.3 H336 V320 H345\" fill=\"none\" stroke=\"#1f2933\" stroke-width=\"2.5\"/>')\n    f.tex(472, 150.08, '\\\\text{jäätä jää}'")
ink = (31, 41, 51)
def bracket(d):
    for b in ((862, 316, 886, 323), (862, 316, 869, 823), (862, 816, 886, 823)):
        d.rectangle([v * S for v in b], fill=ink)
save(overlay(load("fy3/fy3-14-energy-balance.webp"), bracket), "fy3/fy3-14-energy-balance.webp")
figures("fy3-14")

# fy4-3 KUVA 11: molemmat kuviot samaan mittakaavaan
p = "lessons/FY4/fy4-3/figures.py"
sub(p, "    s = 1.2\n    ax, ay, aw, ah = 150, 330, 70, 60", "    s = 0.76\n    ax, ay, aw, ah = 150, 330, 70, 60")
# vain systeemit-kuvion N_A-nimiö nuolen vasemmalle puolelle (pienemmässä mittakaavassa se osui F_BA:han)
s = (ROOT / p).read_text(encoding="utf-8")
j = s.index("s = 0.76\n    ax, ay, aw, ah = 150, 330, 70, 60")
k = s.index('lab=(26, 4))', j)
(ROOT / p).write_text(s[:k] + 'lab=(-26, -9))' + s[k + len('lab=(26, 4))'):], encoding="utf-8")
sub(p, "b = FBD(f, 0.76, body=(bx, by, bw, bh), a_dir=(0, 0))      # the sum of the two weights is long: a smaller scale",
    "b = FBD(f, s, body=(bx, by, bw, bh), a_dir=(0, 0))         # one scale for both diagrams")
figures("fy4-3")

# fy4-6 KUVA 19: kortin kitka = painon rinteen suuntainen komponentti; N = G cos α
# kitka ei ole työntö (B 820): nuoli alkaa kappaleesta, kosketuspinnan yläreunasta, ja osoittaa rinnettä ylös; pituus 31,8
for p in ("kortit/kuvat/fy4-kalteva-taso.svg", "../kuvat/fy4-kalteva-taso.svg"):
    if p.startswith("..") and not (ROOT / p).exists(): continue      # git archive fysiikkalabra: juuren kopio puuttuu
    sub(p, 'x1="185" y1="149.5" x2="158" y2="93"', 'x1="185" y1="149.5" x2="156.4" y2="90.4"')
    sub(p, "<!-- kitkavoima: tason suuntaisesti, kärki kappaleessa -->", "<!-- kitkavoima: alkaa kosketuspinnan yläreunasta, rinnettä ylös -->")
    sub(p, 'x1="108" y1="181" x2="157.5" y2="157"', 'x1="208.4" y1="132.6" x2="237" y2="118.8"')
    sub(p, '<text x="58" y="178"', '<text x="232" y="111"')

# fy4-16 KUVA 28: kitkat mittakaavassa (fbdspec ilman 15 %:n vähimmäispituutta tässä kuviossa)
p = "content/fi/FY4/fy4-16/exercises/solutions.md"
s = (ROOT / p).read_text(encoding="utf-8")
i = s.index("## fy4-16-L3-04")
a = s.index("```voimakuvio\n", i)
b = s.index("```\n", a + 5) + 4
spec = s[a + len("```voimakuvio\n"):b - 4]
(ROOT / p).write_text(s[:a] + '<svg data-fig="fy4-16/kitka-tosi"></svg>\n' + s[b:], encoding="utf-8")
append("lessons/FY4/fy4-16/figures.py", f'''

def kitka_tosi():
    """Exercise L3-04: the two sleds with every force on one linear scale (friction 5,82 and 15 of G = 100)."""
    import fbdspec
    old, fbdspec.MIN_SHOWN = fbdspec.MIN_SHOWN, 0
    try: return fbdspec.sized(fbdspec.draw({spec!r}, "fy416-tosi"))
    finally: fbdspec.MIN_SHOWN = old


FIGURES["kitka-tosi"] = kitka_tosi
''')

# fy4-17 (lesson.md:n SVG uudestaan)
figures("fy4-17")

# fy4-14 vaihtoehto A (varjo vetää yläpinnasta); vaihtoehto B on nykyinen kuva
p = "content/fi/FY4/fy4-14/exercises/solutions.md"
sub(p, "F_v 1500 ylös työntö @ala", "F_v 1500 ylös @ylä")
sub(p, "F_v 2239 ylös työntö @ala", "F_v 2239 ylös @ylä")
# A: myös kahden ratkaisun voimakuviolause (samat kuin alkuperäisen auditin korjausehdotus)
q = "content/fi/FY4/fy4-14/exercises/solutions.md"
s = (ROOT / q).read_text(encoding="utf-8")
for sid, end in (("## fy4-14-L1-08", "painoa pidempänä."), ("## fy4-14-L3-04", "painoa selvästi pidempänä.")):
    j = s.index(sid)
    a_ = "**Voimakuvio:** Hyppääjä suorakulmiona"
    k = s.index(a_, j)
    s = s[:k] + "**Voimakuvio:** Hyppääjä varjoineen suorakulmiona" + s[k + len(a_):]
    b_ = "alhaalta ylös alapintaan asti, " + end
    k = s.index(b_, j)
    s = s[:k] + "yläpinnasta ylös, " + end + s[k + len(b_):]
(ROOT / q).write_text(s, encoding="utf-8")

# ------------------------------------------------------------------ simulaatiot
p = "lessons/FY3/fy3-4/sim.js"
sub(p, "const PXM = (TANK.bottom - TANK.top) / H_MAX", "const PXM = (TANK.bottom - 40 - TANK.top) / H_MAX")
sub(p, "      if (sy > TANK.bottom) continue;                          // no arrow through the floor when the gauge rests on it\n", "")
sub("lessons/FY3/fy3-14/sim.js", "if (iceNow > 0.0005 && running && u < 0.97) {", "if (Qend > 0 && iceNow > 0.0005 && running && u < 0.97) {")
p = "assets/sims/fy4/fy4-4/sim.js"
sub(p, "const dir = Math.sign(val), room = dir > 0 ? W - 8 - x0 : x0 - 6;\n    const L = dir * Math.max(10, Math.min(Math.abs(val) * scale, room)), x2 = x0 + L;",
    "const dir = Math.sign(val), L = dir * Math.max(10, Math.abs(val) * scale);\n    x0 = dir > 0 ? Math.min(x0, W - 8 - L) : Math.max(x0, 6 - L);               // near the edge the tail moves, the length stays\n    const x2 = x0 + L;")
p = "assets/sims/fy4/fy4-12/sim.js"
sub(p, "(Math.abs(v) * 2.8 + 6)", "(Math.abs(v) * 3.6)")
sub(p, "arrow(cx, y + 11, cx + Math.sign(v) * (Math.abs(v) * 3.6), y + 11, BLUE)",                 # B:n nopeusnuoli pyöräilijän pään yli
    "arrow(cx, y + (who === 'A' ? 11 : 3), cx + Math.sign(v) * (Math.abs(v) * 3.6), y + (who === 'A' ? 11 : 3), BLUE)")
sub(p, "(Math.abs(cart.a) * 16 + 6)", "(Math.abs(cart.a) * 19)")
p = "assets/sims/fy4/fy4-13/sim.js"
s = (ROOT / p).read_text(encoding="utf-8")
import re
s, n1 = re.subn(r"(motion\([^;]*?, v, )(22|16)(, BLUE)", r"\g<1>14\3", s)
s, n2 = re.subn(r"(motion\([^;]*?, M\.a, )(12|9)(, ORANGE)", r"\g<1>5.8\3", s)
assert "arr(x, v, 16, BLUE" in s and "arr(x + side * 24, a, 9, ORANGE" in s
s = s.replace("arr(x, v, 16, BLUE", "arr(x, v, 14, BLUE").replace("arr(x + side * 24, a, 9, ORANGE", "arr(x + side * 24, a, 5.8, ORANGE")
print("fy4-13 sim motion-kertoimet", n1, n2)
old = "lab(name, xx, d > 0 ? y2 + 6 + fh * 0.8 : y2 - 6, 'c', fh, col);"
assert s.count(old) == 1                                             # a-kirjain nuolen viereen: alapuolella se osui lattiaviivaan
s = s.replace(old, "if (col === ORANGE) lab(name, xx + side * 7, (yc + y2) / 2 + fh * 0.36, side > 0 ? 'l' : 'r', fh, col);\n"
                   "      else " + old)
(ROOT / p).write_text(s, encoding="utf-8")
# fy3-1 simulaatio: vain käyttöohjeen teksti
sub("content/fi/FY3/fy3-1/inquiry.json",
    "Seuraa jousen venymää, punaista painon nuolta ja palkkikaaviota, jossa sama massa on punnittu kaikilla neljällä taivaankappaleella.",
    "Seuraa jousen venymää ja palkkikaaviota, jossa sama massa on punnittu kaikilla neljällä taivaankappaleella. Punainen nuoli näyttää painon suunnan; alle $70\\\\,\\\\text{N}$:n painoilla sen pituus ei ole mittakaavassa.")
# fy3-3 KUVA 10: vain teksti
sub("content/fi/FY3/fy3-3/exercises/solutions.md",
    "Pystyakselin leikkauspiste $p_0 = 75\\,\\text{kPa}$ luetaan ruudukon viivalta.",
    "Paine lämpötilassa $0\\,{}^\\circ\\text{C}$ on $p_0 = 75\\,\\text{kPa}$: ensimmäinen piste on ruudukon ristikohdassa. Kuvan pystyakseli on kohdassa $-150\\,{}^\\circ\\text{C}$, joten arvoa $p_0$ ei lueta siltä.")
print("valmis")
