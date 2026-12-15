"""Concept map of the unit fy9-voimat, Newtonin lait ja voimakuvio (draft, work queue 95.0).
`python3 render.py fy9-voimat` draws and checks it."""
from kasitekartta import *

def p_laki1(f):                      # a puck glides on ice at constant velocity: equal steps, no net force
    f.rect(6, 46, 80, 6, ICE, None, 0); f.line(6, 46, 86, 46, ICE_EDGE, 1.6)
    for x in (12, 34): f.rect(x, 39, 16, 7, "none", MUTED, 1.2, 2, 'stroke-dasharray="3 2.5"')
    f.rect(56, 39, 16, 7, INK, INK, 1.5, 2)
    vel(f, 50, 26, 78, 26); t(f, 64, 15, r"\overline{v}", VELOCITY)


def p_laki2(f):                      # a pushed shopping cart speeds up: the force on the cart and its acceleration
    floor(f, 52); person(f, 18, 52, 32, 1, "push")
    cart(f, 30, 52, 30, 17)
    force(f, 31, 38, 66, 38); t(f, 76, 37, r"\overline{F}", FORCE)
    acc(f, 34, 22, 58, 22); t(f, 46, 12, r"\overline{a}", ACCEL)


def p_laki3(f):                      # two bodies in contact: an equal and opposite force on each, from the contact
    floor(f, 50); crate(f, 10, 50, 34, 22, COLD_LIGHT); crate(f, 46, 50, 34, 22)
    t(f, 17, 44, "A", INK, "middle", 12); t(f, 73, 44, "B", INK, "middle", 12)
    force(f, 44, 36, 22, 36); t(f, 27, 17, r"\overline{F}_{BA}", FORCE)
    force(f, 46, 36, 68, 36); t(f, 64, 17, r"\overline{F}_{AB}", FORCE)


def p_paino(f):                      # a dropped ball: the weight from its centre, towards the ground
    floor(f, 54, rough=True); ball(f, 40, 14, 7); t(f, 26, 14, "m", INK)
    force(f, 40, 14, 40, 44); t(f, 51, 36, r"\overline{G}", FORCE)


def p_tuki(f):                       # a book at rest on a table: the support force from the surface, upwards
    f.rect(10, 40, 72, 4, SAND, GRAIN, 1.5, 1)
    for x in (16, 72): f.rect(x, 44, 4, 14, SAND, GRAIN, 1.5)
    f.rect(30, 32, 30, 8, COLD_LIGHT, COLD, 1.5, 1.5); f.line(33, 36, 57, 36, COLD, 1)
    force(f, 45, 40, 45, 10); t(f, 56, 15, r"\overline{N}", FORCE)


def p_liukukitka(f):                 # a crate slides right on a rough floor: friction on the surface, against the motion
    floor(f, 46, rough=True); crate(f, 34, 46, 28, 18)
    force(f, 48, 43, 18, 43); t(f, 15, 31, r"\overline{F}_{\mu}", FORCE)
    vel(f, 36, 20, 60, 20); t(f, 48, 10, r"\overline{v}", VELOCITY)


def p_lahtokitka(f):                 # a pulled crate that does not move yet: the pull and the static friction on the surface
    floor(f, 46, rough=True); crate(f, 30, 46, 28, 18)
    force(f, 58, 35, 82, 35); t(f, 72, 24, r"\overline{F}", FORCE)
    force(f, 44, 43, 20, 43); t(f, 15, 31, r"\overline{F}_{\mu_0}", FORCE)


def p_rinne(f):                      # a crate on a slope: the weight and its component along the slope
    slope(f, 8, 86, 56, 45)
    group(f, 41.5, 22.7, 30); crate(f, -10, 7, 20, 14); end(f)
    f.line(41.5, 52.7, 54.5, 30.2, FORCE, 1, "2.5 2")
    force(f, 41.5, 22.7, 41.5, 52.7); t(f, 33, 46, r"\overline{G}", FORCE)
    force(f, 41.5, 22.7, 54.5, 30.2); t(f, 67, 26, r"\overline{G}_x", FORCE)
    t(f, 72, 51, r"\alpha", INK, "middle", 12)


def p_ilma(f):                       # a parachutist falling at constant speed: air resistance up, weight down
    group(f, 46, 16, 0, .85); parachute(f, 0, 0); end(f)
    force(f, 46, 16, 46, 2); t(f, 61, 9, r"\overline{F}_\text{v}", FORCE)             # equally long: at the terminal speed the forces balance
    force(f, 46, 42, 46, 56); t(f, 57, 50, r"\overline{G}", FORCE)
    vel(f, 16, 20, 16, 40); t(f, 16, 49, r"\overline{v}", VELOCITY)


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
