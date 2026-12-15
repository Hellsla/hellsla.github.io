"""Concept map of the unit fy9-voimat, Newtonin lait ja voimakuvio (draft, work queue 95.0).
`python3 render.py fy9-voimat` draws and checks it."""
from kasitekartta import *

def p_laki1(f):                      # a crate slides at constant velocity: v over the middle
    floor(f, 46); crate(f, 30, 46, 28, 18); t(f, 44, 37, "m", size=12)
    vel(f, 22, 22, 66, 22); t(f, 44, 11, r"\overline{v}", VELOCITY)
def p_laki2(f):                      # a pulled crate speeds up: force and acceleration
    floor(f, 46); crate(f, 20, 46, 30, 19); force(f, 50, 36, 78, 36); t(f, 68, 26, r"\overline{F}", FORCE)
    acc(f, 24, 18, 46, 18); t(f, 35, 8, r"\overline{a}", ACCEL)
def p_laki3(f):                      # two bodies push each other: equal opposite forces, each on its own body
    floor(f, 48); crate(f, 8, 48, 36, 19, COLD_LIGHT); crate(f, 48, 48, 36, 19)
    force(f, 44, 38, 24, 38); t(f, 24, 15, r"\overline{F}_{BA}", FORCE)
    force(f, 48, 38, 68, 38); t(f, 68, 15, r"\overline{F}_{AB}", FORCE)
def p_paino(f):                      # a falling ball: weight from its centre
    ball(f, 46, 12, 6); force(f, 46, 12, 46, 46); t(f, 58, 40, r"\overline{G}", FORCE)
    floor(f, 54)
def p_tuki(f):                       # a crate at rest on the floor: the support force upwards from the surface
    floor(f, 50); crate(f, 30, 50, 32, 20); force(f, 46, 50, 46, 12); t(f, 58, 16, r"\overline{N}", FORCE)
def p_liukukitka(f):                 # a crate slides right on a rough floor: friction on the surface, to the left
    floor(f, 46, rough=True); crate(f, 32, 46, 26, 17)
    force(f, 46, 43, 18, 43); t(f, 14, 33, r"\overline{F}_{\mu}", FORCE, "middle")
    vel(f, 34, 22, 56, 22); t(f, 45, 11, r"\overline{v}", VELOCITY)
def p_lahtokitka(f):                 # a pulled crate that is just about to slide: equal pull and maximum static friction
    floor(f, 46, rough=True); crate(f, 30, 46, 26, 17)
    force(f, 56, 34, 80, 34); t(f, 72, 23, r"\overline{F}", FORCE)
    force(f, 46, 43, 22, 43); t(f, 17, 33, r"\overline{F}_{\mu_0}", FORCE)
def p_rinne(f):                      # a crate on a slope of angle alpha: the weight's component along the slope
    f.path("M8,30 L84,55 L8,55 Z", GREY, INK, 2)
    group(f, 46, 42.5, 18.2)
    crate(f, -11, -1, 22, 15)
    force(f, 0, -8.5, 22, -8.5)
    end(f)
    t(f, 76, 33, r"\overline{G}_x", FORCE)
def p_ilma(f):                       # a falling ball at terminal velocity: air resistance up, weight down, equal
    ball(f, 46, 28, 7)
    force(f, 46, 21, 46, 5); t(f, 66, 11, r"\overline{F}_\text{v}", FORCE)
    force(f, 46, 28, 46, 44); t(f, 58, 40, r"\overline{G}", FORCE)

MAINS = [
    {"title": ["NEWTONIN", "LAIT"], "branches": [
        {"label": [T("nopeus on vakio, kun"), T("voimien summa on nolla")], "boxes": [
            {"k": "law", "n": "Newtonin 1. laki", "f": r"\Sigma\overline{F} = \overline{0} \ \Leftrightarrow\ \overline{v} = \text{vakio}", "pic": p_laki1}]},
        {"label": [T("kiihtyy, kun voimien"), T("summa ei ole nolla")], "boxes": [
            {"k": "law", "n": "Newtonin 2. laki", "f": r"\Sigma\overline{F} = m\overline{a}", "pic": p_laki2}]},
        {"label": [T("kappaleiden välillä"), T("voimat ovat vastakkaiset")], "boxes": [
            {"k": "law", "n": "Newtonin 3. laki", "f": r"\overline{F}_{AB} = -\overline{F}_{BA}", "pic": p_laki3}]},
    ]},
    {"title": ["VOIMAKUVIO"], "branches": [
        {"label": [T("kappaleeseen vaikuttaa")], "boxes": [
            {"k": "concept", "n": "painovoima", "f": r"\overline{G} = m\overline{g}", "pic": p_paino},
            {"k": "concept", "n": "tukivoima", "pic": p_tuki}]},
        {"label": [T("pinnan suuntainen"), T("kitka vastustaa liukumista")], "boxes": [
            {"k": "concept", "n": "liukukitka", "f": r"F_\mu = \mu N", "pic": p_liukukitka},
            {"k": "concept", "n": "lähtökitka", "f": r"F_{\mu_0} = \mu_0 N", "pic": p_lahtokitka}]},
        {"label": [T("rinteessä paino jaetaan"), T("komponentteihin")], "boxes": [
            {"k": "concept", "n": "painon komponentti", "f": r"G_x = mg\sin\alpha", "pic": p_rinne}]},
        {"label": [T("rajanopeudella voimat"), T("ovat tasapainossa")], "boxes": [
            {"k": "concept", "n": "ilmanvastus", "f": r"F_\text{v} = G", "pic": p_ilma}]},
    ]},
]
