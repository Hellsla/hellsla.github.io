"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures of
this chapter (figures.py): sound blue, anti-noise orange, harmful red."""
import math
import re
import pathlib
import importlib.util
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT,
                    IRON, ALUMINIUM, METAL_EDGE, COPPER, SAND, SAND_LIGHT, n)


def page():
    spec = importlib.util.spec_from_file_location("fy516_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def title():
    # the page's hero with more evening sky above, so that it fills the title slide's box
    svg = page().hero()
    svg = re.sub(r"(<svg[^>]*>)", lambda m: m[1] + f'<rect x="215" y="-192" width="770" height="194" fill="{COLD}"/>', svg, count=1)
    return crop(svg, 215, -190, 770, 790)


def decay():
    """The page's decay graph with the legend above the plot, so that the enlarged labels do not collide."""
    f = Fig("kal-decay", 440, "Kuvaaja: äänitaso ajan funktiona lähteen vaiettua. Paljaiden pintojen luokassa (sininen) taso "
            "putoaa 90 desibelistä 30 desibeliin 1,2 sekunnissa, akustiikkalevyillä (vihreä) 0,6 sekunnissa.", size=30)
    ax = Axes(f, (100, 390), (480, 172), x=(0, 1.4), y=(0, 100), xticks=[0.6, 1.2], yticks=[30, 60, 90],
              xlabel=r"t\ (\text{s})", ylabel=r"L\ (\text{dB})")
    for T, col in ((1.2, COLD), (0.6, GOOD)):
        ax.line([(0, 90), (T, 30)], col, 4)
        f.line(ax.X(T), ax.Y(30), ax.X(T), ax.Y(0), MUTED, 2, "6 5")
        ax.point(T, 30, col)
    ax.line([(0, 30), (1.2, 30)], MUTED, 2, "6 5")
    ax.point(0, 90, INK)
    f.tex(90, 24, r"\text{paljaat pinnat: } T = 1{,}2\,\text{s}", "start", COLD, 30, 500)
    f.tex(90, 68, r"\text{levyt katossa: } T = 0{,}6\,\text{s}", "start", GOOD, 30, 500)
    return crop(f.svg(), 10, 0, 590, 440)


def wave(f, x0, x1, y, amp, periods, col, w=4, dash=""):
    pts = " ".join(f"{n(x0 + k * (x1 - x0) / 200)},{n(y - amp * math.sin(2 * math.pi * periods * k / 200))}" for k in range(201))
    f.add(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"'
          + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")


def arcs(f, x, y, radii, col=COLD, w=5, left=False, half=40):
    for r in radii:
        c, s = math.cos(math.radians(half)), math.sin(math.radians(half))
        sx = -1 if left else 1
        f.path(f"M{n(x + sx * r * c)},{n(y - r * s)} A{r},{r} 0 0 {0 if left else 1} {n(x + sx * r * c)},{n(y + r * s)}",
               stroke=col, w=w, extra='stroke-linecap="round"')


def _clock(fid, hours, text, aria):
    f = Fig(fid, 300, aria, size=54)
    cx, cy, R = 300, 112, 100
    f.circle(cx, cy, R, WHITE, INK, 5)
    a = 2 * math.pi * hours / 8
    x, y = cx + R * math.sin(a), cy - R * math.cos(a)
    f.path(f"M{cx},{cy} L{cx},{cy - R} A{R},{R} 0 {1 if a > math.pi else 0} 1 {n(x)},{n(y)} Z", COLD, INK, 3)
    for k in range(8):
        b = 2 * math.pi * k / 8
        f.line(cx + (R - 12) * math.sin(b), cy - (R - 12) * math.cos(b), cx + R * math.sin(b), cy - R * math.cos(b), INK, 3)
    f.tex(cx, 260, text, "middle", INK, 56, 400)
    return crop(f.svg(), 150, 0, 300, 300)


def opt7():
    return _clock("kal-t7", 7, r"7\,\text{h}", "Kello, jossa seitsemän tuntia kahdeksasta on väritetty.")


def opt4():
    return _clock("kal-t4", 4, r"4\,\text{h}", "Kello, jossa neljä tuntia kahdeksasta on väritetty.")


def opt1():
    return _clock("kal-t1", 1, r"1\,\text{h}", "Kello, jossa yksi tunti kahdeksasta on väritetty.")


def opt15():
    return _clock("kal-t15", 0.25, r"15\,\text{min}", "Kello, jossa viisitoista minuuttia kahdeksasta tunnista on väritetty.")


def haircells():
    f = Fig("kal-hair", 420, "Kaavakuva: sisäkorvan aistinkarvasoluja. Vasemmalla terveet solut, joiden karvat ovat pystyssä; "
            "oikealla vaurioituneet solut, joiden karvat ovat taipuneet ja osittain katkenneet.", size=36)
    f.rect(30, 300, 250, 24, SAND, INK, 2.5, 4)
    f.tex(155, 368, r"\text{terveet}", "middle", INK, 36, 220)
    for side, x0 in ((0, 40), (1, 330)):
        if side:   # the damaged cells answer the slide's question: a step of their own with their text
            f.add('<g class="f" data-f="vaur">')
            f.rect(320, 300, 250, 24, SAND, INK, 2.5, 4)
        for k in range(3):
            x = x0 + 80 * k
            f.rect(x, 190, 70, 112, SAND_LIGHT, INK, 3, 26)
            f.circle(x + 35, 262, 15, COPPER if not side else MUTED, INK, 2)
            for j in range(4):
                hx = x + 14 + 14 * j
                if not side:
                    f.line(hx, 190, hx, 104 - 10 * j, INK, 5)
                else:
                    if (k + j) % 3 == 0:
                        f.line(hx, 190, hx + 4, 168, HOT, 5)
                    else:
                        f.path(f"M{hx},190 q{2 + j * 3},-40 {26 if j % 2 else -24},{-44 - 6 * k}", stroke=HOT, w=5, extra='stroke-linecap="round"')
    f.tex(445, 368, r"\text{vaurioituneet}", "middle", HOT, 36, 260)
    f.add("</g>")
    return crop(f.svg(), 20, 50, 560, 350)


def loud():
    f = Fig("kal-loud", 420, "Kaavakuva: suuri kaiutin lähettää ääniaaltoja kuulijan korvaa kohti; melutaso korvalla on 115 desibeliä.", size=40)
    f.rect(40, 80, 150, 250, IRON, INK, 4, 10)
    f.circle(115, 140, 36, ALUMINIUM, INK, 3); f.circle(115, 140, 12, INK)
    f.circle(115, 250, 56, ALUMINIUM, INK, 3); f.circle(115, 250, 20, INK)
    arcs(f, 140, 205, (110, 160, 210), half=36)
    f.circle(480, 205, 62, SAND_LIGHT, INK, 3.5)
    f.add(f'<ellipse cx="424" cy="212" rx="13" ry="22" fill="{SAND}" stroke="{INK}" stroke-width="3"/>')
    f.tex(470, 345, r"115\,\text{dB}", "middle", HOT, 46, 240)
    return crop(f.svg(), 25, 55, 545, 330)


def limits():
    f = Fig("kal-limits", 440, "Kaavakuva: desibeliasteikko, johon on merkitty työmelun alempi toiminta-arvo 80 dB(A), ylempi "
            "toiminta-arvo 85 dB(A) ja raja-arvo 87 dB(A). Korkeudet mittakaavassa.", size=36)
    def Y(L): return 400 - (L - 77) * 33
    f.rect(130, Y(88.5), 34, Y(80) - Y(88.5), HEAT_LIGHT, None, 0, 0)
    f.rect(130, Y(80), 34, Y(77.5) - Y(80), WHITE)
    f.rect(130, Y(88.5), 34, Y(85) - Y(88.5), HOT_LIGHT)
    f.rect(130, Y(88.5), 34, Y(77.5) - Y(88.5), "none", INK, 3, 4)
    for L, col, word in ((80, HEAT, "alempi toiminta-arvo"), (85, HOT, "ylempi toiminta-arvo"), (87, INK, "raja-arvo")):
        f.line(112, Y(L), 200, Y(L), col, 5)
        f.tex(102, Y(L), str(L), "end", col, 36, 80)
        f.tex(212, Y(L), r"\text{" + word + "}", "start", col, 32, 380)
    f.tex(147, Y(88.5) - 30, r"\text{dB(A)}", "middle", INK, 32, 160)
    return crop(f.svg(), 25, 0, 560, 410)


def drummer():
    f = Fig("kal-drummer", 420, "Tilannekuva: rumpali soittaa rumpusettiä kuulonsuojaimet päässä. Melutaso hänen korvallaan on "
            "100 desibeliä, ja harjoitus kestää 2,0 tuntia päivässä.", size=38)
    # player
    f.path("M175,330 L188,215 Q230,190 272,215 L285,330 Z", COLD, INK, 3)
    f.circle(230, 150, 46, SAND_LIGHT, INK, 3)
    f.path("M182,146 Q230,74 278,146", stroke=INK, w=8, extra='stroke-linecap="round"')
    for x in (182, 278):
        f.add(f'<ellipse cx="{x}" cy="155" rx="15" ry="27" fill="{HOT}" stroke="{INK}" stroke-width="3"/>')
    # arms and sticks
    f.path("M196,232 L140,268 L112,238", stroke=INK, w=9, extra='stroke-linecap="round" fill="none"')
    f.path("M264,232 L330,262 L372,238", stroke=INK, w=9, extra='stroke-linecap="round" fill="none"')
    f.line(112, 238, 66, 212, COPPER, 6); f.line(372, 238, 428, 220, COPPER, 6)
    # drums
    f.circle(230, 325, 66, ALUMINIUM, INK, 4); f.circle(230, 325, 48, WHITE, INK, 2.5)
    for x in (96, 366):
        f.rect(x - 46, 262, 92, 46, "#c0563a", INK, 3, 8)
        f.line(x, 308, x, 390, INK, 5)
    f.line(455, 214, 455, 390, INK, 5)
    f.add(f'<ellipse cx="452" cy="218" rx="56" ry="10" fill="{HEAT_LIGHT}" stroke="{INK}" stroke-width="3"/>')
    f.line(30, 392, 540, 392, INK, 4)
    f.tex(420, 50, r"\text{ilman suojaimia}", "middle", INK, 30, 300)
    f.tex(420, 92, r"100\,\text{dB}", "middle", HOT, 44, 240)
    f.tex(420, 145, r"2{,}0\,\text{h}", "middle", INK, 44, 240)
    return crop(f.svg(), 25, 25, 530, 385)


def transducers():
    """The page's figure without the two energy lines at the bottom (they wrap when enlarged; the slide says them)."""
    svg = page().transducers()
    svg, k = re.subn(r"<foreignObject(?:(?!</foreignObject>).)*?\\to(?:(?!</foreignObject>).)*</foreignObject>", "", svg, flags=re.S)
    assert k == 4, k
    return crop(svg, 0, 0, 600, 320)


def _opt(fid, aria):
    return Fig(fid, 300, aria, size=40)


def anc_mask():
    f = _opt("kal-oa", "Kuvake: kaiutin soittaa toista ääntä, joka kulkee melun päällä.")
    wave(f, 80, 520, 100, 26, 5, COLD)
    wave(f, 80, 520, 205, 55, 2, GOOD, 6)
    f.path("M280,60 v-28 l40,-10 v30", stroke=GOOD, w=6)
    f.circle(271, 62, 11, GOOD); f.circle(311, 54, 11, GOOD)
    return crop(f.svg(), 60, 0, 480, 290)


def anc_phase():
    f = _opt("kal-ob", "Kuvake: melun aalto ja sille vastakkaisessa vaiheessa oleva toinen aalto.")
    wave(f, 80, 520, 85, 45, 2.5, COLD, 6)
    wave(f, 80, 520, 215, -45, 2.5, HEAT, 6, "14 8")
    return crop(f.svg(), 60, 0, 480, 290)


def anc_cups():
    f = _opt("kal-oc", "Kuvake: paksu kuulokkeen kupu estää ääniaaltojen pääsyn korvaan.")
    arcs(f, 60, 150, (80, 130, 180), half=34)
    f.add(f'<ellipse cx="335" cy="150" rx="55" ry="115" fill="{IRON}" stroke="{INK}" stroke-width="5"/>')
    f.rect(370, 62, 42, 176, SAND, INK, 4, 20)
    f.circle(470, 150, 55, SAND_LIGHT, INK, 4)
    return crop(f.svg(), 80, 0, 480, 290)


def hall():
    """The page's figure fy5-16/room without the pale fill: the background is the slide's own colour (teacher, B 825)."""
    return re.sub(r'(<rect\b[^>]*?)fill="#eef5f9"', r'\1fill="none"', page().room())


def exposure():
    """The page's bars with the box of "+3 dB ⇒ …" wide enough for one line."""
    svg, k = re.subn(r'(<foreignObject x="296" y="[\d.]+" width=")[\d.]+(")', r"\g<1>290\2", page().exposure())
    assert k == 1, k
    return svg


FIGURES = {"exposure": exposure, "hall": hall, "title": title, "clock-7": opt7, "clock-4": opt4, "clock-1": opt1, "clock-15": opt15, "haircells": haircells,
           "loud": loud, "limits": limits, "drummer": drummer, "decay": decay, "transducers": transducers, "anc-mask": anc_mask, "anc-phase": anc_phase, "anc-cups": anc_cups}
