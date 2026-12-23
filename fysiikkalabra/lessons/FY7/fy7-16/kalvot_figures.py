"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the chapter's figures:
field lines green, current violet, light rays pink, copper, iron."""
import math
import pathlib
import importlib.util
from figlib import Fig, Axes, INK, MUTED, RULE, WHITE, GLASS, WATER_LIGHT, ALUMINIUM, IRON, COPPER, GOOD, HEAT, ICE, n

RAY, FIELD, CURRENT = "#e64980", "#2b8a3e", "#7048e8"


def mark(f, x, y, into, fill, r=13):
    """A wire in cross-section: × current into the page, • out of it."""
    f.circle(x, y, r, fill, INK, 2)
    if into:
        d = r * 0.5
        f.line(x - d, y - d, x + d, y + d, WHITE, 3.5); f.line(x - d, y + d, x + d, y - d, WHITE, 3.5)
    else:
        f.circle(x, y, r * 0.3, WHITE)


def charger():
    """The chapter's charger panels with their own clip ids (the page's figure is also this deck's simulation poster) and
    large labels placed clear of the parts."""
    spec = importlib.util.spec_from_file_location("fy716_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    f = Fig("kal16-charger", 390, "Langaton laturi sivulta leikattuna kahdella etäisyydellä. 3 millimetrin päässä puhelimen vastaanotinkäämin läpi kulkee monta kenttäviivaa, 20 millimetrin päässä vain harva.", size=34)
    page._panel(f, 150, 3.0, "kal-c", label=False)
    page._panel(f, 450, 20.0, "kal-d", label=False)
    f.line(300, 20, 300, 370, RULE, 2, "7 6")
    f.tex(150, 30, r"z = 3\,\text{mm}", "middle", w=220)
    f.tex(450, 30, r"z = 20\,\text{mm}", "middle", w=230)
    f.tex(150, 185, r"\text{puhelin}", "middle", w=170, bg=True)
    f.tex(450, 115, r"\text{puhelin}", "middle", w=170, bg=True)
    f.tex(150, 345, r"\text{laturi}", "middle", w=150)
    f.tex(450, 345, r"\text{laturi}", "middle", w=150)
    return f.svg()


def title():
    f = Fig("kal16-title", 570, "Kolme laitetta: kattila induktioliedellä, puhelin langattomalla laturilla ja valokuitu, jossa valo heijastuu ytimessä.", size=34)
    # pot on the hob
    f.path("M170,40 L185,190 H415 L430,40", ALUMINIUM, INK, 4)
    f.rect(183, 172, 234, 22, IRON, INK, 3, 4)
    f.rect(70, 198, 460, 26, "#2f3640", INK, 3, 6)
    for x in (225, 265, 305, 345, 385):
        f.circle(x - 5, 246, 14, COPPER, INK, 2)
    for x in (250, 300, 350):
        f.path(f"M{x},150 q-18,-22 0,-44 t0,-44", "none", HEAT, 6, 'stroke-linecap="round"')
    # phone on the charger
    f.rect(30, 420, 240, 46, ALUMINIUM, INK, 3, 14)
    f.rect(50, 372, 200, 32, IRON, INK, 3, 8)
    for x in (85, 215):
        f.circle(x, 411, 7, COPPER, INK, 1.5); f.circle(x, 432, 7, COPPER, INK, 1.5)
    # loops round each wire (same direction everywhere inside the coil, back outside it) and the line on the axis
    for x, out in ((85, -1), (215, 1)):
        for rx, ry, shift in ((24, 24, 4), (44, 46, 14)):
            f.add(f'<ellipse cx="{x + out * shift}" cy="432" rx="{rx}" ry="{ry}" fill="none" stroke="{FIELD}" stroke-width="3"/>')
    f.line(150, 345, 150, 492, FIELD, 3)
    # fibre
    f.rect(320, 350, 260, 120, GLASS, INK, 3, 8)
    f.rect(320, 385, 260, 50, WATER_LIGHT, INK, 2)
    f.path("M320,410 L352,435 L414,385 L476,435 L538,385 L580,417", "none", RAY, 6)
    f.tex(300, 285, r"\text{induktioliesi}", "middle", w=300)
    f.tex(150, 520, r"\text{laturi}", "middle", w=200)
    f.tex(450, 520, r"\text{valokuitu}", "middle", w=220)
    return f.svg()


def _share(fid, frac, word):
    f = Fig(fid, 320, "Pylväs: jännitteestä jää jäljelle " + word + ".", width=300, size=40)
    top, h = 45, 190
    f.rect(90, top, 120, h, WHITE, INK, 4, 8)
    if frac > 0:
        f.rect(94, top + h * (1 - frac), 112, h * frac - 3, FIELD)
    f.line(60, top + h, 240, top + h, INK, 4)
    f.tex(150, 282, r"\text{%s}" % word, "middle", w=300)
    return f.svg()


def share_all(): return _share("kal16-s1", 0.95, "lähes kaikki")
def share_half(): return _share("kal16-s2", 0.5, "noin puolet")
def share_fifth(): return _share("kal16-s3", 0.2, "noin viidesosa")
def share_none(): return _share("kal16-s4", 0.0, "ei mitään")


def sine():
    f = Fig("kal16-sine", 500, "Kaksi kuvaajaa samalla ajan akselilla: sinimuotoinen magneettivuo ja sen indusoima jännite. Jännite on itseisarvoltaan suurin silloin, kun vuo muuttuu nopeimmin eli kulkee nollan kautta.", size=36)
    x0, x1 = 90, 540
    for yc, color, fun, lab, peak in ((130, FIELD, lambda t: math.sin(t), r"\Phi", r"\Phi_0"),
                                      (370, CURRENT, lambda t: -math.cos(t), "e", "e_0")):
        A = 80
        f.arrow(x0, yc, x1 + 30, yc, INK, 3, 16)
        f.arrow(x0, yc + 105, x0, yc - 120, INK, 3, 16)
        f.line(x0, yc - A, x1, yc - A, MUTED, 2, "8 7")
        pts = [(x0 + (x1 - x0) * i / 120, yc - A * fun(4 * math.pi * i / 120)) for i in range(121)]
        f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), "none", color, 6)
        f.tex(x0 - 18, yc - A, peak, "end", color, 36)
        f.tex(x0 + 20, yc - 112, lab, "start", color, 40)
        f.tex(x1 + 30, yc + 34, "t", "middle", INK, 36)
    for k in (0, 1, 2, 3, 4):
        x = x0 + (x1 - x0) * k / 4
        if k: f.line(x, 50, x, 460, RULE, 2, "5 7")
    return f.svg()


def _coil(fid, label, phi, tex_phi):
    f = Fig(fid, 500, label, size=36)
    # phone with the receiver coil
    f.rect(80, 70, 440, 60, IRON, INK, 3, 12)
    f.circle(170, 145, 13, COPPER, INK, 2); f.circle(430, 145, 13, COPPER, INK, 2)
    # charger with the transmitter coil
    f.rect(80, 355, 440, 70, ALUMINIUM, INK, 3, 14)
    mark(f, 430, 355, True, COPPER); mark(f, 170, 355, False, COPPER)
    for x in phi:
        f.arrow(x, 320, x, 180, FIELD, 6, 22)
    f.tex(300, 35, r"\text{puhelin}:\ N = 14", "middle", w=340)
    f.tex(300, 462, r"\text{laturi}:\ f = 120\,\text{kHz}", "middle", w=380)
    f.tex(300, 250, tex_phi, "middle", FIELD, 36, 200, bg=True)
    return f.svg()


def rx():
    return _coil("kal16-rx", "Puhelimen vastaanotinkäämi laturin lähetinkäämin yläpuolella; magneettivuo kulkee käämin läpi.",
                 (205, 395), r"\Phi_0")


def rx_side():
    f = Fig("kal16-rxs", 500, "Puhelin on siirretty sivuun laturin keskeltä, ja vastaanotinkäämin läpi kulkee vähemmän vuota.", size=36)
    f.rect(170, 70, 400, 60, IRON, INK, 3, 12)
    f.circle(260, 145, 13, COPPER, INK, 2); f.circle(520, 145, 13, COPPER, INK, 2)
    f.rect(40, 355, 400, 70, ALUMINIUM, INK, 3, 14)
    mark(f, 370, 355, True, COPPER); mark(f, 110, 355, False, COPPER)
    f.arrow(200, 320, 200, 180, FIELD, 6, 22)
    f.arrow(310, 320, 310, 180, FIELD, 6, 22)
    f.tex(370, 35, r"\text{puhelin sivussa}", "middle", w=340)
    f.tex(240, 462, r"\text{laturi}", "middle", w=200)
    return f.svg()


def hob():
    f = Fig("kal16-hob", 470, "Induktioliesi sivulta leikattuna: lasilevyn alla kelan vaihtovirta, lasin päällä teräskattila, jonka pohjassa kiertää pyörrevirta vastakkaiseen suuntaan kuin kelan virta. Kuvan hetkellä kelan virta kasvaa.", size=36)
    cx = 300
    f.rect(152, 80, 296, 160, WATER_LIGHT)
    f.path("M140,60 V264 H460 V60 H444 V226 H156 V60 Z", IRON, INK, 3)
    f.rect(40, 270, 520, 34, GLASS, INK, 3, 4)
    for sgn in (-1, 1):
        for w, h in ((70, 50), (105, 112)):
            f.add(f'<ellipse cx="{cx + sgn * 112}" cy="345" rx="{w}" ry="{h}" fill="none" stroke="{FIELD}" stroke-width="3"/>')
    for x in (150, 190, 230):
        mark(f, x, 345, False, COPPER, 15); mark(f, 2 * cx - x, 345, True, COPPER, 15)
        mark(f, x + 15, 245, True, CURRENT); mark(f, 2 * cx - x - 15, 245, False, CURRENT)
    for x in (240, 300, 360):
        f.block_arrow(x, 210, x, 140, HEAT, shaft=14, head=34, headlen=26)
    f.tex(300, 30, r"\text{teräskattila}", "middle", w=280)
    f.tex(20, 228, r"\text{lasi}", "start", w=100)
    f.line(50, 258, 60, 280, MUTED, 2)
    f.tex(585, 140, r"\text{vesi}", "end", w=100)
    f.line(510, 140, 436, 140, MUTED, 2)
    f.tex(300, 345, r"\text{kela}", "middle", w=100, bg=True)
    return f.svg()


def pans():
    f = Fig("kal16-pans", 520, "Kahden kattilan pohjan poikkileikkaus. Teräspohjassa pyörrevirta kulkee ohuessa pintakerroksessa, jonka resistanssi on suuri. Alumiinipohjassa se leviää paksummalle alueelle, ja resistanssi jää pieneksi.", size=36)
    for key, y, lab, depth, res, col in (("fe", 70, r"\text{teräs}", 22, r"R\ \text{suuri}", IRON), ("al", 330, r"\text{alumiini}", 82, r"R\ \text{pieni}", ALUMINIUM)):
        f.rect(60, y, 480, 110, col, INK, 4, 6)
        f.tex(60, y - 34, lab, "start", w=240)
        f.arrow(300, y + 170, 300, y + 116, MUTED, 4, 18)
        f.add(f'<g class="f" data-f="{key}">')
        f.rect(66, y + 104 - depth, 468, depth, CURRENT, extra='fill-opacity="0.55"')
        f.tex(540, y - 34, res, "end", w=240)
        f.add("</g>")
    f.tex(325, 232, r"\text{kelan kenttä}", "start", w=250)
    return f.svg()


def energy():
    f = Fig("kal16-energy", 480, "Pylväskuvaaja: puhelimen lataaminen tyhjästä täyteen otti pistorasiasta johdolla 14,26 wattituntia, latausalustalla 21,01 wattituntia ja sivussa olevalla alustalla 25,62 wattituntia.", size=34)
    base, k = 390, 12.5
    for x, v, lab, tex, col in ((115, 14.26, r"\text{johto}", r"14{,}26", IRON), (300, 21.01, r"\text{alusta}", r"21{,}01", FIELD),
                                (485, 25.62, r"\text{sivussa}", r"25{,}62", HEAT)):
        f.rect(x - 60, base - k * v, 120, k * v, col, INK, 3)
        f.tex(x, base - k * v - 30, tex, "middle", INK, 36, 160)
        f.tex(x, base + 40, lab, "middle", w=180)
    f.line(30, base, 570, base, INK, 4)
    f.tex(20, 30, r"E\ (\text{Wh})", "start", w=200)
    return f.svg()


def fibre():
    f = Fig("kal16-fibre", 420, "Valokuitu pitkittäin leikattuna: valo etenee ytimessä ja heijastuu kokonaan ytimen ja kuoren rajapinnasta.", size=36)
    f.rect(20, 80, 560, 260, GLASS, INK, 3, 10)
    f.rect(20, 160, 560, 100, WATER_LIGHT, INK, 3)
    f.path("M20,210 L75,260 L185,160 L295,260 L405,160 L515,260 L580,201", "none", RAY, 7)
    for x, y, dx, dy in ((130, 210, 1, -0.909), (240, 210, 1, 0.909), (460, 210, 1, 0.909)):
        L = math.hypot(dx, dy)
        f.arrow(x - 14 * dx / L, y - 14 * dy / L, x + 14 * dx / L, y + 14 * dy / L, RAY, 7, 26)
    f.tex(40, 120, r"\text{kuori}", "start", w=160)
    f.tex(300, 40, r"\text{kokonaisheijastus}", "middle", w=420)
    f.line(350, 65, 402, 154, MUTED, 2.5)
    f.tex(40, 385, r"\text{ydin}", "start", w=160)
    f.tex(580, 385, r"\text{ei mittakaavassa}", "end", w=330)
    f.line(95, 362, 110, 252, MUTED, 2.5)
    return f.svg()


def link():
    f = Fig("kal16-link", 540, "Kuituyhteys lähettimestä vastaanottimeen: pituus 65 kilometriä, lähetetty teho 3,0 milliwattia, vaimennuskerroin 0,22 desibeliä kilometrillä.", width=460, size=36)
    f.rect(30, 20, 120, 100, ALUMINIUM, INK, 3, 10); f.circle(90, 70, 18, RAY)
    f.rect(30, 420, 120, 100, ALUMINIUM, INK, 3, 10); f.path("M58,445 a30,30 0 0 0 0,50 Z", INK)
    f.path("M90,120 C90,190 40,210 85,270 S125,360 90,420", "none", RAY, 9)
    f.tex(170, 40, r"\text{lähetin}", "start", w=200)
    f.tex(170, 95, r"3{,}0\,\text{mW}", "start", w=220)
    f.tex(170, 235, r"L = 65\,\text{km}", "start", w=280)
    f.tex(170, 305, r"a = 0{,}22\,\text{dB/km}", "start", w=290)
    f.tex(170, 445, r"\text{vastaanotin}", "start", w=230)
    f.tex(170, 500, r"P = \,?", "start", w=200)
    return f.svg()


def loss():
    f = Fig("kal16-loss", 500, "Kuvaaja: kuidussa jäljellä oleva teho prosentteina pituuden funktiona vaimennuskertoimella 0,18 desibeliä kilometrillä. Teho puolittuu noin 17 kilometrin matkalla.", size=34)
    ax = Axes(f, (110, 410), (550, 80), x=(0, 40), y=(0, 100), xticks=[10, 20, 30, 40], yticks=[50, 100],
              xlabel=r"", ylabel=r"")
    ax.curve(lambda L: 100 * 10 ** (-0.018 * L), 0, 40, RAY, 6)
    Lh = 10 * math.log10(2) / 0.18
    ax.guide(Lh, 50); ax.point(Lh, 50, RAY)
    f.tex(ax.X(Lh) + 16, ax.Y(50) - 34, r"\approx 17\,\text{km}", "start", w=220)
    f.tex(20, 35, r"P : P_0\ (\%)", "start", w=240)
    f.tex(550, 35, r"a = 0{,}18\,\text{dB/km}", "end", w=310)
    f.tex(550, 470, r"L\ (\text{km})", "end", w=200)
    return f.svg()


FIGURES = {"charger": charger, "title": title, "share-all": share_all, "share-half": share_half, "share-fifth": share_fifth, "share-none": share_none,
           "sine": sine, "rx": rx, "rx-side": rx_side, "hob": hob, "pans": pans, "energy": energy, "fibre": fibre, "link": link, "loss": loss}
