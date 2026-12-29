"""Pictures of the slide deck of fy14-iron-curtain (work queue 120.2): new drawings beside the page's own figures. Facts and numbers are
the page's own. Electron velocities blue, laser light red, scattered light purple."""
import base64, importlib.util, math, pathlib
from figlib import Fig, INK, HOT, HEAT, COLD, GOOD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14ic_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
PLASMA, LASER, SCAT, COIL = "#fcc2d7", "#e03131", "#862e9c", "#e8833a"


def tex(f, x, y, s, size=40, colour=INK, w=300, h=64):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def word(f, x, y, s, size=40, colour=INK, w=300, h=64):
    tex(f, x, y, r"\text{" + s + "}", size, colour, w, h)


def arrow(f, x0, y0, x1, y1, colour, w=8, head=26):
    a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a)
    bx, by = x1 - head * c, y1 - head * s
    f.line(x0, y0, x1 - head * .6 * c, y1 - head * .6 * s, colour, w)
    f.add(f'<path d="M{x1:.1f},{y1:.1f} L{bx - head * .55 * s:.1f},{by + head * .55 * c:.1f} L{bx + head * .55 * s:.1f},{by - head * .55 * c:.1f} Z" fill="{colour}"/>')


def electron(f, x, y, r=18):
    f.circle(x, y, r, COLD, WHITE, 3); f.line(x - r * .5, y, x + r * .5, y, WHITE, 5)


def ring(f, x, y, rx, ry):
    """A tokamak seen at an angle: the plasma ring with coils."""
    f.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{PLASMA}" stroke-width="{rx * .26:.0f}"/>')
    for k in range(10):
        a = 2 * math.pi * k / 10 + .3
        cx, cy = x + rx * math.cos(a), y + ry * math.sin(a)
        f.add(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx * .06 + rx * .09 * abs(math.sin(a)):.0f}" ry="{rx * .21:.0f}" fill="none" stroke="{COIL}" stroke-width="{rx * .06:.0f}"/>')


def curtain():
    f = Fig("fy14ic-kv-cur", 420, "A wall between East, with the Soviet T-3 machine, and West, with Culham. Below, a plasma ring losing particles quickly: the Bohm rate.", width=1100)
    for y in range(20, 300, 34):
        for x in (330 - 26 * ((y // 34) % 2), 330 + 26 - 26 * ((y // 34) % 2)):
            f.rect(x - 26, y, 50, 30, "#868e96", INK, 2)
    word(f, 140, 70, "West", 52, w=200); word(f, 520, 70, "East", 52, w=200)
    ring(f, 140, 220, 90, 40); ring(f, 520, 220, 90, 40)
    word(f, 140, 340, "Culham", 40); word(f, 520, 340, "T-3, Moscow", 40)
    ring(f, 880, 200, 130, 60)
    for a in range(0, 360, 45):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        arrow(f, 880 + 165 * c, 200 + 95 * s, 880 + 215 * c, 200 + 140 * s, INK, 5, 18)
    word(f, 880, 385, "Bohm: plasma lost fast", 38, w=440)
    return f.svg()


def claim():
    f = Fig("fy14ic-kv-cl", 380, "The claim: the Soviet T-3 tokamak has an electron temperature of about 1 keV, about ten million degrees. A large question mark.", width=1100)
    ring(f, 220, 190, 160, 74)
    word(f, 220, 340, "T-3, 1968", 42)
    tex(f, 700, 130, r"\approx 1\,\text{keV}", 78, w=420, h=110)
    word(f, 700, 240, "about ten million degrees", 40, w=520)
    tex(f, 1000, 180, "?", 160, HEAT, w=160, h=200)
    return f.svg()


def method():
    """The magnetic measurement; the runaway electrons come with the answer."""
    f = Fig("fy14ic-kv-me", 420, "A plasma column inside a magnetic coil connected to a meter that reads the total energy. With the answer: many slow electrons and a few extremely fast runaway electrons.", width=1100)
    f.rect(60, 110, 640, 180, PLASMA, METAL_EDGE, 6, 80)
    for x in (130, 630): f.add(f'<ellipse cx="{x}" cy="200" rx="34" ry="135" fill="none" stroke="{COIL}" stroke-width="16"/>')
    f.path("M630,335 C640,400 800,390 890,300", "none", INK, 4)
    f.circle(920, 210, 110, WHITE, INK, 7); arrow(f, 920, 250, 975, 150, HOT, 8, 24); f.circle(920, 250, 10, INK)
    word(f, 920, 60, "total energy", 44, w=360)
    word(f, 380, 40, "magnetic method", 40, w=420)
    f.add('<g class="f" data-f="g1">')
    for k in range(9):
        x, y = 210 + (k % 5) * 80 + 30 * (k // 5), 160 + 80 * (k // 5)
        electron(f, x, y, 14); arrow(f, x + 14, y, x + 40, y - 6 + 12 * (k % 2), COLD, 4, 12)
    electron(f, 210, 200, 18); arrow(f, 228, 200, 580, 200, COLD, 12, 40)
    word(f, 400, 360, "a few runaway electrons", 40, COLD, w=520)
    f.add("</g>")
    return f.svg()


def moscow():
    f = Fig("fy14ic-kv-mo", 400, "A route from Culham to Moscow, about five tonnes of equipment, and a ruby laser placed in the basement under the T-3 tokamak.", width=1200)
    f.circle(90, 130, 20, COLD, INK, 3); f.circle(470, 90, 20, HOT, INK, 3)
    f.path("M115,120 Q280,20 445,80", "none", INK, 6, 'stroke-dasharray="16 12"'); arrow(f, 420, 68, 450, 83, INK, 6, 26)
    word(f, 100, 185, "Culham", 40, w=220); word(f, 470, 145, "Moscow", 40, w=220)
    for x, y in ((180, 270), (260, 270), (220, 205)):
        f.rect(x, y, 76, 62, "#c99a5b", INK, 4, 6)
    word(f, 260, 372, "about 5 tonnes", 40, w=360)
    ring(f, 900, 110, 170, 60)
    f.rect(640, 215, 540, 12, METAL_EDGE)
    f.rect(720, 300, 230, 60, "#495057", INK, 3, 10)
    f.path("M950,330 H1040 V150", "none", LASER, 12)
    word(f, 835, 385, "ruby laser", 40, w=300, h=40); word(f, 640, 60, "T-3", 44, w=120)
    return f.svg()


def setup(f):
    f.circle(420, 210, 150, PLASMA, METAL_EDGE, 10)
    f.rect(30, 185, 130, 50, "#495057", INK, 3, 10)
    arrow(f, 165, 210, 690, 210, LASER, 12, 36)
    for k in range(-2, 3): arrow(f, 420 + 10 * k, 225, 420 + 60 * k, 385, SCAT, 4, 16)
    f.rect(330, 392, 180, 46, "#dee2e6", INK, 3, 8)


def spread():
    f = Fig("fy14ic-kv-sp", 450, "A laser beam passes through a plasma of electrons moving in all directions. A little light is scattered sideways into a detector. What happens to the range of wavelengths if the electrons are hotter?", width=1100)
    setup(f)
    for k in range(10):
        a = k * 2.4; d = 40 + 90 * ((k * 7) % 10) / 10
        x, y = 420 + d * math.cos(a), 205 + d * math.sin(a) * .9
        electron(f, x, y, 13); arrow(f, x, y, x + 44 * math.cos(a * 3), y + 44 * math.sin(a * 3), COLD, 4, 13)
    word(f, 95, 155, "laser", 40, LASER, w=160); word(f, 640, 420, "detector", 40, w=220)
    f.add('<path d="M700,120 q50,-80 100,0 t100,0 t100,0" fill="none" stroke="#862e9c" stroke-width="7"/>')
    tex(f, 850, 250, r"\text{range of }\lambda\ ?", 56, w=420, h=90)
    return f.svg()


def doppler():
    f = Fig("fy14ic-kv-do", 440, "Two electrons scatter laser light to a detector below. The electron moving towards the detector gives a shorter wavelength, drawn as a tight wave; the electron moving away gives a longer wavelength, a stretched wave.", width=1100)
    for x, down, n, label in ((270, True, 9, r"\text{shorter } \lambda"), (830, False, 4, r"\text{longer } \lambda")):
        electron(f, x, 110, 34)
        if down: arrow(f, x - 60, 110, x - 60, 230, COLD, 10, 32)
        else: arrow(f, x - 60, 150, x - 60, 30, COLD, 10, 32)
        pts = [(x + 22 * math.sin(2 * math.pi * n * t / 100), 160 + 1.7 * t) for t in range(101)]
        f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), "none", SCAT, 6)
        f.rect(x - 90, 345, 180, 30, "#dee2e6", INK, 3, 8)
        tex(f, x, 410, label, 46, SCAT, w=360)
        tex(f, x - 105, 90, r"\overline{v}", 42, COLD, w=80)
    word(f, 550, 360, "detector", 36, w=200)
    return f.svg()


def bell(f, x0, x1, base, peak, width_nm, colour, scale=2.2):
    mid, s = (x0 + x1) / 2, width_nm * scale / 2
    pts = [(x, base - peak * math.exp(-((x - mid) / s) ** 2)) for x in range(int(x0), int(x1) + 1, 4)]
    f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), "none", colour, 7)
    f.line(x0, base, x1, base, INK, 3)


def widths():
    """The page's table of widths, drawn: the wider spectrum, the hotter electrons; the measured 100 nm below."""
    f = Fig("fy14ic-kv-wi", 440, "Three scattered spectra: width 32 nanometres at 0.10 keV, 65 nanometres at 0.40 keV and 129 nanometres at 1.6 keV. In Moscow the width was about 100 nanometres.", width=1200)
    for x0, w_nm, t in ((20, 32, "0.10"), (420, 65, "0.40"), (820, 129, "1.6")):
        bell(f, x0, x0 + 360, 220, 160, w_nm, SCAT)
        tex(f, x0 + 180, 262, t + r"\,\text{keV}", 44)
        tex(f, x0 + 180, 320, str(w_nm) + r"\,\text{nm}", 44, SCAT)
    tex(f, 600, 408, r"\text{T-3, 1969: width about } 100\,\text{nm}", 48, w=900)
    return f.svg()


def kelvin():
    f = Fig("fy14ic-kv-k", 420, "A thermometer and the electron temperature 1.00 keV; the temperature in kelvins is asked.", width=500)
    f.rect(100, 30, 60, 300, WHITE, INK, 6, 30); f.circle(130, 340, 60, LASER, INK, 6); f.rect(116, 100, 28, 230, LASER)
    tex(f, 330, 120, r"k_\text{B}T = 1.00\,\text{keV}", 42, w=330)
    tex(f, 330, 240, r"T = \,?\,\text{K}", 56, w=330)
    return f.svg()


def evidence():
    f = Fig("fy14ic-kv-ev", 380, "Left, card A: a measured laser spectrum. Right, card B: a tank and a flag, the invasion of Czechoslovakia in August 1968.", width=1100)
    for x, t in ((40, "A"), (590, "B")):
        f.rect(x, 20, 470, 340, WHITE, METAL_EDGE, 4, 20)
        word(f, x + 45, 62, t, 52, w=70)
    bell(f, 90, 460, 260, 160, 100, SCAT, 1.8)
    word(f, 275, 315, "scattered laser light", 38, w=420)
    f.rect(680, 200, 240, 60, "#5c7f4f", INK, 4, 14); f.rect(740, 155, 110, 50, "#5c7f4f", INK, 4, 16); f.line(845, 175, 970, 165, "#5c7f4f", 16)
    for k in range(6): f.circle(700 + 40 * k, 268, 22, "#495057", INK, 3)
    word(f, 825, 325, "Prague, August 1968", 38, w=420)
    return f.svg()


def verify():
    f = Fig("fy14ic-kv-ve", 440, "Two independent methods measure the same T-3 plasma: the Soviet magnetic method and the British laser method. Both give about 1 keV.", width=1200)
    ring(f, 600, 150, 190, 85); word(f, 600, 150, "T-3", 56, w=200)
    for x, a, b in ((180, "Soviet team", "magnetic method"), (1020, "Culham team", "laser light")):
        word(f, x, 60, a, 44, w=340); word(f, x, 115, b, 40, MUTED, w=340)
    arrow(f, 300, 150, 385, 150, COIL, 12, 34); arrow(f, 900, 150, 815, 150, LASER, 12, 34)
    f.add('<g class="f" data-f="g1">')
    arrow(f, 210, 170, 470, 355, INK, 6, 24); arrow(f, 990, 170, 730, 355, INK, 6, 24)
    f.rect(420, 360, 360, 72, "#d3f9d8", GOOD, 6, 14); tex(f, 600, 396, r"\text{both} \approx 1\,\text{keV}", 46, w=360)
    f.add("</g>")
    return f.svg()


def after():
    f = Fig("fy14ic-kv-af", 380, "Princeton: the figure-eight stellarator Model C is shut down in December 1969 and rebuilt as the Symmetric Tokamak, started in May 1970.", width=1200)
    f.path("M80,110 C140,40 250,40 310,160 C370,280 480,280 520,200 C560,120 470,60 400,110 C330,160 280,260 180,250 C80,240 20,180 80,110 Z", "none", PLASMA, 40)
    word(f, 300, 335, "stellarator Model C", 42, w=460)
    arrow(f, 590, 170, 720, 170, INK, 14, 44)
    ring(f, 940, 160, 180, 90)
    word(f, 880, 335, "Symmetric Tokamak, 1970", 42, w=600)
    return f.svg()


def shape():
    f = Fig("fy14ic-kv-th", 420, "Scattered spectra around the laser wavelength 694 nanometres: a narrow one for cooler electrons and a wide dashed one for hotter electrons.", width=1100)
    f.line(80, 330, 1060, 330, INK, 4); arrow(f, 80, 330, 80, 30, INK, 4, 20); arrow(f, 1040, 330, 1085, 330, INK, 4, 20)
    for half, peak, colour, dash in ((80, 260, COLD, ""), (210, 130, HEAT, "18 12")):
        pts = [(x, 330 - peak * math.exp(-((x - 560) / half) ** 2)) for x in range(100, 1021, 4)]
        f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), "none", colour, 8, f'stroke-dasharray="{dash}"')
    word(f, 400, 110, "cooler", 48, COLD, w=220); word(f, 830, 200, "hotter", 48, HEAT, w=220)
    tex(f, 560, 380, r"694\,\text{nm}", 46); tex(f, 1055, 385, r"\lambda", 52, w=80); word(f, 220, 40, "intensity", 40, w=260)
    return f.svg()


def hero():
    """The page's own picture, cut at its edge (its cables run past it on a slide)."""
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def photo():
    data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / "assets/units/fy14/pics/artsimovich.jpg").read_bytes()).decode()
    return ('<svg viewBox="0 0 1600 1199" role="img" aria-label="Black-and-white photograph of Lev Artsimovich pointing at a large experimental machine while visitors look on.">'
            f'<image href="data:image/jpeg;base64,{data}" width="1600" height="1199"/></svg>')


FIGURES = {"curtain": curtain, "claim": claim, "method": method, "moscow": moscow, "spread": spread, "doppler": doppler, "widths": widths,
           "kelvin": kelvin, "evidence": evidence, "verify": verify, "after": after, "artsimovich": photo,
           "shape": shape, "hero": hero}
