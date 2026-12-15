"""Concept map of the unit fy9-sailymislait, Mekaaninen energia ja liikemäärä (draft, work queue 95.0): the model for
the other units. `python3 render.py fy9-sailymislait` draws and checks it."""
from kasitekartta import *

def p_liike(f):                      # a cart rolling: mass and velocity
    floor(f, 46); cart(f, 16, 46.5, 30, 16)
    t(f, 31, 33, "m"); vel(f, 52, 34, 80, 34); t(f, 66, 22, r"\overline{v}", VELOCITY)
def p_korkeus(f):                    # a crate on a ledge at height h
    floor(f, 52); f.rect(10, 28, 40, 24, GREY, INK, 1.6); crate(f, 18, 27, 24, 17); t(f, 30, 18, "m")
    f.line(50, 28, 70, 28, MUTED, 1.2, "3 3"); dim_v(f, 66, 28, 52, "h")
def p_tyo(f):                        # a force pulls a crate the distance s
    floor(f, 31); crate(f, 12, 30, 24, 17); force(f, 36, 21, 64, 21); t(f, 74, 20, r"\overline{F}", FORCE)
    dim_h(f, 24, 64, 41, "s")
def p_periaate_e(f):                 # a crate slides down a rough slope: friction, along the surface, does work
    f.path("M8,30 L84,55 L8,55 Z", GREY, INK, 1.6)
    for k in range(1, 8): x = 8 + k * 9.5; y = 30 + k * 3.125; f.line(x, y + 1, x - 2, y + 6, MUTED, 1.5, cap="round")
    group(f, 46, 42.5, 18.2)
    crate(f, -11, -1, 22, 15)
    force(f, -11, -3, -33, -3)                       # friction: from the contact surface, up the slope
    vel(f, -12, -23, 12, -23)                        # velocity: over the middle of the crate, down the slope
    end(f)
    t(f, 25, 19, r"\overline{F}_{\mu}", FORCE); t(f, 73, 30, r"\overline{v}", VELOCITY)
def p_sailyy_e(f):                   # a ball in a smooth half-pipe: at rest on top, fast at the bottom
    f.path("M10,6 C10,62 82,62 82,6", "none", INK, 1.9)
    f.add(f'<circle cx="17" cy="13" r="5" fill="{WHITE}" stroke="{GRAIN}" stroke-width="2" stroke-dasharray="3 2"/>')
    ball(f, 46, 41.5, 5); vel(f, 44, 26, 68, 26); t(f, 56, 15, r"\overline{v}", VELOCITY)
def p_impulssi(f):                   # a (t, F) graph: the impulse is the area under the curve
    f.path("M22,50 C36,50 36,14 48,14 C60,14 60,50 74,50 Z", FORCE_LIGHT, FORCE, 1.6)
    axes(f, "t", "F"); t(f, 48, 37, "I")
def p_periaate_p(f):                 # a ball hits a wall and comes back: the momentum changes
    f.rect(78, 6, 9, 48, ALUMINIUM, INK, 1.6, 1); ball(f, 68, 30, 7)
    vel(f, 16, 21, 50, 21); t(f, 33, 10, r"\overline{v}", VELOCITY)
    vel(f, 50, 38, 16, 38); t(f, 33, 49, r"\overline{v}'", VELOCITY)
def p_sailyy_p(f):                   # two carts towards each other
    floor(f, 48); crate(f, 10, 47, 26, 18, COLD_LIGHT); crate(f, 56, 47, 26, 18)
    t(f, 23, 37, "m_1", size=12); t(f, 69, 37, "m_2", size=12)
    vel(f, 12, 20, 38, 20); t(f, 24, 9, r"\overline{v}_1", VELOCITY); vel(f, 80, 20, 54, 20); t(f, 68, 9, r"\overline{v}_2", VELOCITY)
def p_kimmoisa(f):                   # two balls bounce apart
    ball(f, 37, 36, 8, COLD_LIGHT); ball(f, 55, 36, 8)
    vel(f, 26, 36, 5, 36); t(f, 15, 22, r"\overline{v}_1'", VELOCITY); vel(f, 66, 36, 87, 36); t(f, 77, 22, r"\overline{v}_2'", VELOCITY)
def p_kimmoton(f):                   # two wagons coupled, one common velocity
    floor(f, 48); cart(f, 10, 48, 26, 18, COLD_LIGHT); cart(f, 37, 48, 26, 18)
    vel(f, 26, 18, 62, 18); t(f, 72, 17, r"\overline{v}'", VELOCITY)

MAINS = [
    {"title": ["MEKAANINEN", "ENERGIA"], "branches": [
        {"label": [T("on summa")], "boxes": [
            {"k": "concept", "n": "liike-energia", "f": r"E_\text{k} = \tfrac12 mv^2", "pic": p_liike},
            {"k": "concept", "n": "potentiaalienergia", "f": r"E_\text{p} = mgh", "pic": p_korkeus}]},
        {"label": [T("muuttuu, kun muu voima"), T("kuin paino tekee työtä")], "boxes": [
            {"k": "concept", "n": "työ", "f": r"W = F_\parallel\,s", "pic": p_tyo},
            {"k": "law", "n": "mekaniikan energiaperiaate", "f": r"E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}", "arrow": True, "pic": p_periaate_e}]},
        {"label": [r"\text{säilyy, kun }W = 0"], "boxes": [
            {"k": "law", "n": "mekaaninen energia säilyy", "f": r"E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}", "pic": p_sailyy_e}]},
    ]},
    {"title": ["LIIKEMÄÄRÄ"], "f": r"\overline{p} = m\overline{v}", "branches": [
        {"label": [T("muuttuu, kun voima"), r"\text{vaikuttaa ajan }\Delta t"], "boxes": [
            {"k": "concept", "n": "voiman impulssi", "f": r"\overline{I} = \overline{F}\Delta t", "pic": p_impulssi},
            {"k": "law", "n": "impulssi-liikemääräperiaate", "f": r"\overline{I} = \Delta\overline{p}", "arrow": True, "pic": p_periaate_p}]},
        {"label": [T("säilyy, kun ulkoisten"), T("voimien impulssi on"), T("merkityksettömän pieni")], "boxes": [
            {"k": "law", "n": "liikemäärä säilyy", "f": r"m_1 v_1 + m_2 v_2 = m_1 v_1' + m_2 v_2'", "pic": p_sailyy_p}]},
        {"label": [T("törmäyksessä lisäksi")], "boxes": [
            {"k": "concept", "n": "kimmoisa törmäys", "f": r"\Delta E_\text{k} = 0", "pic": p_kimmoisa},
            {"k": "concept", "n": "täysin kimmoton törmäys", "f": r"v_1' = v_2' = v'", "pic": p_kimmoton}]},
    ]},
]
