"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The page's raster artwork is
embedded in the drawing (a slide lives one folder down, so the page's relative href would not resolve) and gets labels
of its own, large enough for a classroom. Colours as in the page's figures (figlib)."""
import base64
import pathlib
import re
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, SAND, SAND_LIGHT, GOOD, GOOD_LIGHT, GLASS, n

PICS = pathlib.Path(__file__).resolve().parents[3] / "assets/pics/fy3"


def pic(f, name, x, y, w, h):
    data = base64.b64encode((PICS / f"fy3-12-{name}.webp").read_bytes()).decode()
    f.add(f'<image href="data:image/webp;base64,{data}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" preserveAspectRatio="none"/>')


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """A group that appears together with the slide's step of the same name."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def title():
    f = Fig("kal12-title", 805, "Maa säteilee energiaa avaruuteen.", width=1600)
    # the hero's right half, on its own night sky so that it fills the tall box of the title slide
    f.rect(690, -90, 900, 980, "#1e2935", None, 0, 28)
    pic(f, "hero", 0, 0, 1600, 805)
    for k in range(14): f.circle(720 + (k * 211) % 830, -70 + (k * 17) % 55 + (855 if k % 2 else 0), 3, WHITE)
    return crop(f.svg(), 705, -70, 870, 940)


def night():
    f = Fig("kal12-night", 440, "Kaksi talviyötä: vasemmalla kirkas tähtitaivas, oikealla pilvinen taivas.", size=34)
    for x, cloudy in ((0, False), (305, True)):
        f.rect(x, 0, 295, 440, "#14263f" if not cloudy else "#3c4a5e", None, 0, 16)
        for k in range(26):
            if not cloudy: f.circle(x + 14 + (k * 83) % 268, 20 + (k * 47) % 250, 2.4, WHITE)
        if cloudy:
            for cx, cy, r in ((60, 100, 40), (105, 80, 52), (160, 100, 46), (215, 85, 48), (250, 108, 32), (90, 195, 34), (130, 180, 44), (180, 198, 34)):
                f.circle(x + cx, cy, r, "#cfd6de")
        else:
            f.circle(x + 220, 80, 34, "#f4ecd0"); f.circle(x + 206, 72, 30, "#14263f")
        f.path(f"M{x},350 q150,-22 295,0 V424 q0,16 -16,16 H{x + 16} q-16,0 -16,-16 Z", "#dbe9f7")
        f.rect(x + 95, 280, 105, 72, RULE_LIGHT, INK, 3)
        f.path(f"M{x + 82},282 L{x + 147},228 L{x + 213},282 Z", IRON, INK, 3)
        f.rect(x + 112, 298, 32, 28, HEAT_LIGHT, INK, 2.5)
        f.tex(x + 147, 404, r"\text{pilvinen}" if cloudy else r"\text{kirkas}", "middle", INK, 40, 220)
    return f.svg()


def modes():
    f = Fig("kal12-modes", 318, "Johtuminen metallitangossa, konvektio kattilassa ja säteily kuumasta kappaleesta.", size=30)
    pic(f, "heat-transfer", 6.2, 7.4, 594.1, 308.2)
    f.tex(14, 58, r"\text{kuuma}", "start", INK, 30, 100)
    f.tex(188, 196, r"\text{kylmä}", "end", INK, 30, 90)
    f.tex(100, 278, r"\text{johtuminen}", "middle", INK, 32, 190)
    f.tex(300, 278, r"\text{konvektio}", "middle", INK, 32, 170)
    f.tex(500, 278, r"\text{säteily}", "middle", INK, 32, 130)
    return f.svg()


def conduction():
    f = Fig("kal12-cond", 420, "Metallitanko: hiukkaset värähtelevät kuumassa päässä voimakkaammin kuin kylmässä, ja vapaat elektronit liikkuvat eri suuntiin ja siirtävät energiaa törmäyksissä.", size=34)
    f.rect(20, 110, 560, 190, "#eceef1", INK, 3, 16)
    for i in range(9):
        for j in range(3):
            x, y = 55 + i * 61, 148 + j * 57
            amp = 4 - i * 0.45
            col = [HOT, HOT, "#e8590c", "#e8590c", "#ef8a4c", HOT_LIGHT, ALUMINIUM, ALUMINIUM, ALUMINIUM][i]
            for s in (-1, 1):
                f.path(f"M{x + s * 21},{y - 10} q{s * (2 + amp * 2)},10 0,20", "none", INK, 2)
            f.circle(x, y, 17, col, INK, 2.5)
    # electrons move every way, faster (longer arrow) towards the hot end
    f.add('<g class="f" data-f="g1">')
    for x, y, dx, dy in ((86, 177, 52, 14), (147, 232, -50, -12), (205, 177, 30, -36), (266, 232, 40, 10),
                         (327, 177, -34, 12), (388, 232, -20, -24), (449, 177, 24, 6), (510, 232, -20, 4)):
        f.circle(x, y, 7, COLD); f.arrow(x, y, x + dx, y + dy, COLD, 4, 12)
    f.add("</g>")
    f.tex(40, 68, r"\text{kuuma}", "start", HOT, 40, 140)
    f.tex(560, 68, r"\text{kylmä}", "end", COLD, 40, 130)
    f.block_arrow(215, 68, 385, 68, HEAT, 14, 34, 28)
    f.circle(40, 355, 17, ALUMINIUM, INK, 2.5); f.tex(68, 355, r"\text{hiukkanen}", "start", INK, 32, 200)
    f.add('<g class="f" data-f="g1">')
    f.circle(285, 355, 8, COLD); f.tex(306, 355, r"\text{vapaa elektroni}", "start", COLD, 32, 290)
    f.add("</g>")
    return f.svg()


def conv_rad():
    f = Fig("kal12-convrad", 420, "Huone: patterin lämmittämä ilma nousee ja kiertää. Ikkunasta Auringon säteily tulee huoneeseen.", size=34)
    f.rect(10, 10, 580, 400, "#f4efe4", INK, 3, 12)
    f.rect(10, 350, 580, 60, SAND_LIGHT, INK, 3)
    f.rect(36, 240, 90, 100, ALUMINIUM, INK, 3, 8)
    for x in (58, 81, 104): f.line(x, 250, x, 330, METAL_EDGE, 6, cap="round")
    f.path("M80,226 C80,120 100,70 190,66 H250", "none", HEAT, 9); f.arrow(250, 66, 290, 66, HEAT, 9, 26)
    f.path("M290,66 C350,72 350,130 350,190 V250", "none", COLD, 9); f.arrow(350, 250, 350, 282, COLD, 9, 26)
    f.path("M350,282 C345,322 310,320 240,320 H180", "none", COLD, 9); f.arrow(180, 320, 140, 320, COLD, 9, 26)
    f.rect(470, 40, 100, 120, GLASS, INK, 4, 4); f.line(520, 40, 520, 160, INK, 3)
    f.circle(545, 68, 18, HEAT_LIGHT, HEAT, 3)
    for dy in (0, 36):
        f.arrow(505, 100 + dy, 420, 190 + dy, HEAT, 6, 20)
    f.tex(105, 185, r"\text{konvektio}", "start", INK, 36, 200)
    f.tex(480, 290, r"\text{säteily}", "middle", INK, 36, 160)
    return f.svg()


def sweater():
    f = Fig("kal12-sweater", 430, "Ihminen villapaidassa talvipakkasessa.", size=36)
    f.rect(10, 10, 580, 410, COLD_LIGHT, None, 0, 16)
    for k in range(34): f.circle(30 + (k * 97) % 545, 25 + (k * 61) % 370, 3.5, WHITE)
    f.circle(300, 100, 58, "#f0c9a6", INK, 3)
    f.path("M240,88 Q244,24 300,28 Q356,24 360,88 Q300,62 240,88 Z", HOT, INK, 3)
    f.circle(280, 105, 5, INK); f.circle(320, 105, 5, INK)
    f.path("M284,128 q16,12 32,0", "none", INK, 3)
    f.path("M248,168 Q300,190 352,168 L450,240 L424,300 L378,270 V390 H222 V270 L176,300 L150,240 Z", "#3d7a46", INK, 3.5)
    for y in (215, 250, 285, 320, 355):
        f.path(f"M232,{y} l17,14 17,-14 17,14 17,-14 17,14 17,-14 17,14 17,-14", "none", GOOD_LIGHT, 3)
    f.tex(80, 80, r"-15\,{}^\circ\text{C}", "middle", INK, 40, 180)
    return f.svg()


def wall():
    f = Fig("kal12-wall", 320, "Seinän poikkileikkaus: lämpötila laskee sisältä 21 asteesta ulos −15 asteeseen, ja lämpöteho P kulkee ulos.", size=30)
    pic(f, "wall-temperature", 0, 3.8, 600, 296.2)
    f.tex(120, 38, r"21\,{}^\circ\text{C}", "middle", INK, 34, 130)
    f.tex(120, 104, r"\text{sisällä}", "middle", INK, 32, 120)
    f.rect(248, 66, 136, 40, WHITE, None, 0, 6, 'fill-opacity="0.9"')
    f.tex(316, 86, r"\text{eriste}", "middle", INK, 28, 136)
    f.tex(500, 148, r"\text{ulkona}", "middle", INK, 32, 130)
    f.tex(500, 194, r"-15\,{}^\circ\text{C}", "middle", INK, 34, 150)
    f.tex(40, 143, r"\Delta T = 36\,\text{K}", "start", INK, 30, 180)
    f.tex(484, 272, "P", "start", HEAT, 46, 50)
    return f.svg()


def compare():
    """Wall and window side by side. The arrows (widths 0,17 : 1,0) come with the answer."""
    f = Fig("kal12-compare", 480, "Seinä ja ikkuna rinnakkain: U-arvot 0,17 ja 1,0, sama pinta-ala ja sama lämpötilaero.", size=34)
    f.tex(300, 30, r"1\,\text{m}^2,\ \ \text{sama }\Delta T", "middle", INK, 34, 400)
    f.rect(70, 70, 110, 270, SAND_LIGHT, INK, 3)
    for y in range(90, 330, 30): f.path(f"M84,{y} q20,-14 40,0 t40,0", "none", SAND, 3)
    f.rect(400, 70, 110, 270, ALUMINIUM, INK, 3); f.rect(428, 92, 20, 226, GLASS, METAL_EDGE, 2); f.rect(462, 92, 20, 226, GLASS, METAL_EDGE, 2)
    f.tex(125, 372, r"\text{seinä}", "middle", INK, 36, 120); f.tex(455, 372, r"\text{ikkuna}", "middle", INK, 36, 140)
    f.tex(125, 418, r"U = 0{,}17", "middle", INK, 34, 200); f.tex(455, 418, r"U = 1{,}0", "middle", INK, 34, 200)
    for x in (125, 455): f.tex(x, 462, r"\text{W/(m}^2\cdot\text{K)}", "middle", INK, 32, 200)
    def arrows():
        f.block_arrow(30, 205, 260, 205, HEAT, 8, 26, 24)
        f.block_arrow(340, 205, 590, 205, HEAT, 8 * 1.0 / 0.17, 86, 50)
    step(f, "v", arrows)
    return f.svg()


def house():
    f = Fig("kal12-house", 369, "Omakotitalo talviyönä: seinien ala 120 neliömetriä, ikkunoiden 20,0 neliömetriä, sisällä 21 ja ulkona −15 astetta.", size=34)
    pic(f, "scene", 0, 0, 600, 369)
    f.block_arrow(200, 288, 112, 292, HEAT, 10, 24, 18)
    f.block_arrow(400, 288, 488, 292, HEAT, 10, 24, 18)
    def box(cx, cy, w, tex, size=30):
        f.rect(cx - w / 2, cy - 24, w, 48, WHITE, INK, 1.5, 8, 'fill-opacity="0.94"')
        f.tex(cx, cy, tex, "middle", INK, size, w - 4)
    box(140, 36, 158, r"-15\,{}^\circ\text{C}")
    box(300, 154, 116, r"21\,{}^\circ\text{C}")
    box(180, 334, 224, r"\text{seinät }120\,\text{m}^2")
    box(419, 334, 248, r"\text{ikkunat }20{,}0\,\text{m}^2")
    return crop(f.svg(), 55, 5, 490, 364)


def frost():
    f = Fig("kal12-frost", 420, "Sama talo, jossa on sisällä 21 astetta: ulkona on ensin −15 ja sitten −25 astetta.", size=34)
    for x, t, lvl in ((0, -15, 70), (305, -25, 40)):
        f.rect(x, 0, 295, 420, "#14263f", None, 0, 16)
        f.path(f"M{x},340 q150,-20 295,0 V404 q0,16 -16,16 H{x + 16} q-16,0 -16,-16 Z", "#dbe9f7")
        f.rect(x + 40, 220, 150, 120, RULE_LIGHT, INK, 3)
        f.path(f"M{x + 26},222 L{x + 115},150 L{x + 204},222 Z", IRON, INK, 3)
        f.rect(x + 66, 250, 44, 40, HEAT_LIGHT, INK, 2.5)
        f.tex(x + 138, 305, r"21\,{}^\circ\text{C}", "middle", INK, 30, 110)
        # thermometer
        f.rect(x + 238, 130, 26, 170, WHITE, INK, 3, 13)
        f.rect(x + 244, 290 - lvl, 14, lvl + 10, COLD)
        f.circle(x + 251, 312, 24, COLD, INK, 3)
        f.rect(x + 40, 40, 215, 62, WHITE, None, 0, 10)
        f.tex(x + 147, 71, f"{t}" + r"\,{}^\circ\text{C}", "middle", INK, 44, 210)
    return f.svg()


def balance():
    f = Fig("kal12-balance", 440, "Maa avaruudessa: Auringosta imeytyvä teho ja Maasta avaruuteen lähtevä teho ovat yhtä suuret.", size=34)
    f.rect(0, 0, 600, 440, "#14263f", None, 0, 16)
    for k in range(40): f.circle(10 + (k * 137) % 580, 10 + (k * 89) % 420, 1.8, WHITE)
    f.circle(-55, 210, 125, HEAT_LIGHT, HEAT, 4)
    f.circle(330, 210, 92, "#3b86c8", COLD_LIGHT, 4)
    f.path("M290,150 q40,-22 66,4 q20,20 -6,34 q-26,6 -18,40 q-30,16 -40,-22 q-24,-24 -2,-56 Z", "#e9cf93")
    f.path("M366,226 q34,-10 38,18 q-8,30 -34,30 q-20,-24 -4,-48 Z", "#e9cf93")
    f.block_arrow(84, 210, 228, 210, HEAT_LIGHT, 34, 66, 34)
    f.block_arrow(432, 210, 576, 210, HEAT_LIGHT, 34, 66, 34)
    f.tex(156, 130, r"\text{sisään}", "middle", WHITE, 40, 150)
    f.tex(504, 130, r"\text{ulos}", "middle", WHITE, 40, 110)
    f.tex(330, 390, r"P_\text{tuleva} = P_\text{lähtevä}", "middle", WHITE, 44, 420)
    return f.svg()


def greenhouse():
    f = Fig("kal12-green", 355, "Kasvihuoneilmiö: auringonvalo tulee maanpintaan ja osa heijastuu; kasvihuonekaasu säteilee osan maanpinnan lämpösäteilystä takaisin alas.", size=30)
    pic(f, "energy-balance", -2.5, -2.5, 603, 353)
    f.tex(122, 50, r"\text{Aurinko}", "start", INK, 32, 150)
    f.tex(298, 40, r"\text{heijastuu}", "start", INK, 32, 160)
    f.tex(450, 80, r"\text{CO}_2", "middle", INK, 34, 90)
    f.tex(494, 226, r"\text{takaisin}", "end", INK, 26, 104)       # left of the ray coming down
    f.tex(312, 162, r"\text{lämpö-}", "middle", INK, 27, 100)      # above and left of the ray going up
    f.tex(312, 192, r"\text{säteily}", "middle", INK, 27, 100)
    f.tex(300, 310, r"\text{maanpinta}", "middle", INK, 32, 200)
    return f.svg()


def co2():
    f = Fig("kal12-co2", 475, "Pylväät: ilmakehän hiilidioksidipitoisuus on noussut noin 280 miljoonasosasta yli 420 miljoonasosaan.", size=34)
    f.tex(300, 34, r"\text{CO}_2\text{ ilmakehässä (ppm)}", "middle", INK, 36, 460)
    base, k = 370, 0.62
    f.tex(185, 448, r"\text{teollistumista}", "middle", INK, 32, 220)
    for x, val, lab, name, color in ((110, 280, r"\approx 280", r"\text{ennen}", METAL_EDGE), (340, 420, r"> 420", r"\text{nykyään}", HOT)):
        f.rect(x, base - val * k, 150, val * k, color, INK, 3)
        f.tex(x + 75, base - val * k - 28, lab, "middle", INK, 40, 180)
        f.tex(x + 75, 408, name, "middle", INK, 36, 180)
    f.line(70, base, 530, base, INK, 4)
    return f.svg()


def scene():
    f = Fig("kal12-scene", 369, "Omakotitalo talviyönä: lämpöä karkaa ulos ikkunoiden ja katon kautta.")
    pic(f, "scene", 0, 0, 600, 369)
    return f.svg()


FIGURES = {"title": title, "night": night, "modes": modes, "conduction": conduction, "conv-rad": conv_rad, "sweater": sweater,
           "wall": wall, "compare": compare, "house": house, "frost": frost, "balance": balance, "greenhouse": greenhouse,
           "co2": co2, "scene": scene}
