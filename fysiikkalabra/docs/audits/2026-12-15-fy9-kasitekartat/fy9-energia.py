"""Concept map of the unit fy9-energia, Energia, teho ja hyötysuhde (draft, work queue 95.0).
`python3 render.py fy9-energia` draws and checks it."""
from kasitekartta import *

def p_sailyy(f):                     # a ball on a smooth track: at rest at height h, fast at the bottom
    f.path("M28,8 C30,48 42,54 58,54 L86,54", "none", INK, 1.9)
    f.add(f'<circle cx="33" cy="12" r="5" fill="{WHITE}" stroke="{GRAIN}" stroke-width="2" stroke-dasharray="3 2"/>')
    ball(f, 66, 48.5, 5); vel(f, 60, 34, 84, 34); t(f, 72, 22, r"\overline{v}", VELOCITY)
    dim_v(f, 12, 12, 54, "h")
def p_tyo(f):                        # a person pushes a crate the distance s with the force F
    floor(f, 36); person(f, 15, 36, 28, 1, "push"); crate(f, 26, 36, 24, 17)
    force(f, 27, 25, 62, 25); t(f, 72, 24, r"\overline{F}", FORCE)
    dim_h(f, 26, 66, 43, "s", 7)


def p_poltto(f):                     # a burning log gives heat Q
    f.rect(14, 46, 50, 9, "#b98750", "#7a5524", 1.6, 4); f.circle(16, 50.5, 4.5, SAND, "#7a5524", 1.6)
    f.path("M39,46 C31,38 36,32 39,20 C43,30 52,34 46,46 Z", HEAT, "#c2410c", 1.6)
    f.path("M39,46 C36,41 38,38 39,34 C42,38 45,41 43,46 Z", "#ffd43b")
    t(f, 39, 10, "m", INK); vel(f, 60, 34, 82, 18, HEAT); t(f, 76, 40, "Q", HEAT, "middle")
def p_teho(f):                       # energy delivered to a lamp during the time on a stopwatch
    f.circle(26, 24, 11, "#fff3bf", INK, 1.6); f.rect(21, 35, 10, 6, IRON, INK, 1.5, 1)
    for a in range(-60, 61, 40):
        sa, ca = math.sin(math.radians(a)), math.cos(math.radians(a))
        f.line(26 + 15 * sa, 24 - 15 * ca, 26 + 19 * sa, 24 - 19 * ca, HEAT, 1.6, cap="round")
    t(f, 26, 51, r"\Delta E", INK)
    f.circle(68, 28, 13, WHITE, INK, 1.6); f.rect(65, 11, 6, 4, INK); f.line(68, 28, 68, 19, INK, 1.6, cap="round"); f.line(68, 28, 74, 31, INK, 1.6, cap="round")
    t(f, 68, 51, r"\Delta t", INK)
def p_pt(f):                         # a (t, P) graph: the area under a constant P is the energy
    f.rect(12, 22, 58, 28, HEAT_LIGHT, None, 0, 0, 'fill-opacity="0.7"')
    axes(f, "t", "P"); f.line(12, 22, 70, 22, HEAT, 1.9); f.line(70, 22, 70, 50, INK, 1.5, "4 3"); t(f, 41, 36, "E")
def p_kwh(f):                        # an electricity meter
    f.rect(22, 6, 48, 48, WHITE, INK, 1.6, 6); f.rect(28, 12, 36, 14, GLASS, INK, 1.5, 2)
    t(f, 46, 19, r"\text{kWh}", INK, "middle", 12)
    f.circle(46, 41, 9, WHITE, INK, 1.6); f.line(46, 41, 52, 37, HEAT, 1.9, cap="round"); f.circle(46, 41, 2, INK)
def p_hyoty(f):                      # the energy taken splits into useful energy and losses
    f.block_arrow(4, 30, 34, 30, HEAT_LIGHT, 18, 16, 0)
    f.block_arrow(34, 22, 66, 22, HEAT, 10, 16, 10); f.block_arrow(34, 36, 58, 48, "#d0d5da", 6, 12, 8)
    t(f, 16, 14, r"W_\text{o}", INK); t(f, 80, 22, r"W_\text{a}", INK, "middle", 13); t(f, 74, 50, r"W_\text{h}", INK, "middle", 13)
def p_tehot(f):                      # two bars: the power taken and the smaller power given
    f.line(8, 52, 84, 52, INK, 1.9, cap="round")
    f.rect(16, 8, 24, 44, HEAT_LIGHT, HEAT, 1.6, 2); f.rect(52, 24, 24, 28, HEAT, "#c2410c", 1.6, 2)
    t(f, 28, 30, r"P_\text{o}", INK, "middle", 13); t(f, 64, 40, r"P_\text{a}", WHITE, "middle", 13)
def p_ketju(f):                      # three devices in a row, each with its own efficiency
    for k, cx in enumerate((20, 46, 72)):
        f.rect(cx - 8, 26, 16, 16, WHITE, INK, 1.6, 4); t(f, cx, 34, rf"\eta_{k + 1}", INK, "middle", 12)
    for x in (2, 28, 54, 80): force(f, x, 34, x + 10, 34, HEAT)

MAINS = [
    {"title": ["ENERGIA"], "branches": [
        {"label": [r"\text{säilyy, kun systeemi}", r"\text{on eristetty}"], "boxes": [
            {"k": "law", "n": "energian säilyminen", "f": r"E_\text{alussa} = E_\text{lopussa}", "pic": p_sailyy}]},
        {"label": [T("muuttuu, kun voima"), T("siirtää kappaleen")], "boxes": [
            {"k": "concept", "n": "voiman tekemä työ", "f": r"W = Fs", "pic": p_tyo}]},
        {"label": [T("vapautuu, kun"), T("polttoaine palaa")], "boxes": [
            {"k": "concept", "n": "palamisessa vapautuva lämpö", "f": r"Q = Hm", "pic": p_poltto}]},
    ]},
    {"title": ["TEHO"], "f": r"P = \frac{\Delta E}{\Delta t}", "branches": [
        {"label": [T("tasaisella teholla"), T("energia on")], "boxes": [
            {"k": "concept", "n": "energia", "f": r"E = P\,t", "pic": p_pt}]},
        {"label": [T("energian yksikkönä")], "boxes": [
            {"k": "concept", "n": "kilowattitunti", "f": r"1\,\text{kWh} = 3{,}6\,\text{MJ}", "pic": p_kwh}]},
    ]},
    {"title": ["HYÖTYSUHDE"], "f": r"\eta = \frac{W_\text{a}}{W_\text{o}}", "branches": [
        {"label": [T("otettu energia"), T("jakautuu")], "boxes": [
            {"k": "concept", "n": "häviöt", "f": r"W_\text{o} = W_\text{a} + W_\text{h}", "pic": p_hyoty}]},
        {"label": [T("tasaisella teholla")], "boxes": [
            {"k": "concept", "n": "hyötysuhde tehoista", "f": r"\eta = \frac{P_\text{a}}{P_\text{o}}", "pic": p_tehot}]},
        {"label": [T("energiaketjussa"), T("vaiheet kerrotaan")], "boxes": [
            {"k": "concept", "n": "koko ketjun hyötysuhde", "f": r"\eta = \eta_1\eta_2\eta_3", "pic": p_ketju}]},
    ]},
]
