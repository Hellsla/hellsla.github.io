"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy6-10` writes them into lesson.md.
Colours, one meaning each: a positive charge is a light red disc with an ink plus, a negative charge (an electron) a
blue disc with a white minus as in the other FY6 chapters (#1971c2), forces red filled arrows (#c92a2a, as in FY4),
electric field lines green (#2b8a3e) with filled heads. The force graphs are to scale and their numbers are those of
lesson-answers.py; the other figures are schematic. Every label is LaTeX."""
import math
from figlib import Fig, Axes, fi, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, \
    GLASS, ALUMINIUM, METAL_EDGE, IRON, SAND, SAND_LIGHT, SAND_DARK, GRAIN, GOOD, PAPER, n
import herolib as H

FORCE = HOT          # forces red (FY4 convention)
K, nC, cm = 8.988e9, 1e-9, 1e-2


def F_mN(q1, q2, r):
    """Coulomb force in mN; q1, q2 in nC, r in cm (lesson-answers.py)."""
    return K * abs(q1 * q2) * nC ** 2 / (r * cm) ** 2 * 1000


# --- pieces ---------------------------------------------------------------------------------------------------
def plus(f, x, y, r=9):
    f.circle(x, y, r, HOT_LIGHT, INK, 1.5)
    f.line(x - r * 0.55, y, x + r * 0.55, y, INK, 2); f.line(x, y - r * 0.55, x, y + r * 0.55, INK, 2)


def minus(f, x, y, r=9):
    f.circle(x, y, r, COLD, WHITE, 1.5)
    f.line(x - r * 0.55, y, x + r * 0.55, y, WHITE, 2)


def sphere(f, gid, cx, cy, R, tint=ALUMINIUM):
    """A small metal sphere: a radial gradient from a white highlight to its tint, an ink outline."""
    f.defs_add(f'<radialGradient id="{gid}" cx="0.36" cy="0.32" r="0.75"><stop offset="0" stop-color="{WHITE}"/>'
               f'<stop offset="1" stop-color="{tint}"/></radialGradient>')
    f.circle(cx, cy, R, f"url(#{gid})", INK, 2.5)


def new(fid, h, label, width=600):
    f = Fig(fid, h, label, width=width)
    f.wcover = 10
    return f


# --- Ydinajatus: rubbing moves electrons, the total charge stays zero ------------------------------------------
def balloon(f, gid, cx, cy, rx=56, ry=70):
    f.defs_add(f'<radialGradient id="{gid}" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="{WHITE}"/>'
               f'<stop offset="1" stop-color="{RULE_LIGHT}"/></radialGradient>')
    f.path(f"M{n(cx - 7)},{n(cy + ry + 10)} L{n(cx)},{n(cy + ry - 2)} L{n(cx + 7)},{n(cy + ry + 10)} Z", RULE, INK, 2)
    f.add(f'<ellipse cx="{n(cx)}" cy="{n(cy)}" rx="{rx}" ry="{ry}" fill="url(#{gid})" stroke="{INK}" stroke-width="2.5"/>')


def wool(f, gid, x, y, w, h):
    f.rect(x, y, w, h, H.grad(f, gid, SAND_LIGHT, SAND_DARK), INK, 2.5, rx=14)
    for k in range(5):                                    # the knit: rows of small arcs
        yy = y + 18 + k * (h - 30) / 4
        d = " ".join(f"M{n(x + 10 + 18 * j)},{n(yy)} q9,8 18,0" for j in range(int((w - 20) // 18)))
        f.path(d, stroke=GRAIN, w=1.5, extra='stroke-linecap="round"')


def charges(f, pts, kinds):
    for (x, y), k in zip(pts, kinds):
        (plus if k == "+" else minus)(f, x, y)


def hankaus():
    f = new("fy610-hankaus", 360, "Kaavakuva, ei mittakaavassa, kaksi paneelia. Vasemmalla ennen hankausta: ilmapallossa "
            "ja villakankaassa on kummassakin neljä positiivista ja neljä negatiivista varausta, joten kumpikin on "
            "neutraali, Q = 0. Oikealla hankauksen jälkeen: kolme elektronia on siirtynyt villasta ilmapalloon, mitä "
            "näyttää sininen nuoli villasta palloon. Ilmapallossa on neljä positiivista ja seitsemän negatiivista "
            "varausta, Q = −3e, ja villassa neljä positiivista ja yksi negatiivinen, Q = +3e. Varausten summa on "
            "edelleen nolla.")
    f.line(300, 14, 300, 346, RULE, 1.5, "6 6")
    for side, x0 in (("ennen", 0), ("jalkeen", 300)):
        after = side == "jalkeen"
        f.tex(x0 + 150, 26, r"\text{hankauksen jälkeen}" if after else r"\text{ennen hankausta}", "middle")
        bx, by = x0 + 84, 150
        balloon(f, f"fy610-ilma-{side}", bx, by)
        wool(f, f"fy610-villa-{side}", x0 + 168, 92, 116, 120)
        bpts = [(bx - 22, by - 42), (bx + 20, by - 42), (bx - 34, by - 12), (bx, by - 14), (bx + 32, by - 12),
                (bx - 30, by + 18), (bx + 2, by + 16), (bx + 30, by + 18), (bx - 16, by + 46), (bx + 16, by + 46),
                (bx, by - 60)]
        wpts = [(x0 + 190, 116), (x0 + 226, 116), (x0 + 262, 116), (x0 + 190, 152), (x0 + 226, 152), (x0 + 262, 152),
                (x0 + 208, 188), (x0 + 244, 188)]
        if after:
            charges(f, bpts[:11], "+-+-+-+----")
            charges(f, [wpts[i] for i in (0, 1, 2, 4, 6)], "+-+++")          # the plus charges stay where they were
            f.arrow(x0 + 240, 300, x0 + 96, 300, COLD, 3.5, 16)
            f.tex(x0 + 150, 330, r"\text{elektroneja}", "middle", COLD)
            f.tex(bx, 258, r"Q = -3e", "middle")
            f.tex(x0 + 226, 258, r"Q = +3e", "middle")
        else:
            charges(f, bpts[:8], "+-+-+-+-")
            charges(f, wpts, "+-+-+-+-")
            f.tex(bx, 258, r"Q = 0", "middle")
            f.tex(x0 + 226, 258, r"Q = 0", "middle")
        if not after:
            f.tex(bx, 296, r"\text{ilmapallo}", "middle", MUTED)
            f.tex(x0 + 226, 296, r"\text{villa}", "middle", MUTED)
    return f.svg()


# --- Ydinajatus: influence in a conductor and polarisation in an insulator --------------------------------------
def influenssi():
    f = new("fy610-influenssi", 360, "Kaavakuva, ei mittakaavassa, kaksi paneelia. Vasemmalla johde: negatiivisesti "
            "varattu muovisauva on eristetangon päässä olevan metallipallon vasemmalla puolella. Pallon vapaat elektronit "
            "ovat siirtyneet kauemmas sauvasta, joten pallon sauvan puoleisella pinnalla on kolme positiivista ja "
            "vastakkaisella pinnalla kolme negatiivista varausta; pallo on kokonaisuutena neutraali. Punainen voimanuoli "
            "osoittaa pallosta sauvaa kohti. Oikealla eriste: negatiivisesti varattu ilmapallo seinän vieressä. Seinän "
            "molekyylien varaukset ovat siirtyneet hieman niin, että jokaisen molekyylin positiivinen pää on palloa "
            "kohti. Punainen voimanuoli osoittaa ilmapallosta seinää kohti.")
    f.line(300, 14, 300, 346, RULE, 1.5, "6 6")
    f.tex(150, 26, r"\text{johde}", "middle")
    f.tex(450, 26, r"\text{eriste}", "middle")
    # the conductor: a charged plastic rod and a metal sphere on an insulating stand
    f.rect(14, 138, 96, 26, H.grad(f, "fy610-sauva", RULE_LIGHT, RULE), INK, 2.5, rx=13)
    for x in (36, 62, 88): minus(f, x, 151, 8)
    f.tex(12, 194, r"\text{muovisauva}", "start", MUTED)
    sx = 214
    f.rect(sx - 7, 204, 14, 82, GLASS, INK, 2)
    f.rect(sx - 40, 284, 80, 14, IRON, INK, 2, rx=3)
    sphere(f, "fy610-metalli", sx, 151, 54)
    for (x, y) in ((sx - 42, 122), (sx - 48, 151), (sx - 42, 180)): plus(f, x, y, 8)
    for (x, y) in ((sx + 42, 122), (sx + 48, 151), (sx + 42, 180)): minus(f, x, y, 8)
    f.arrow(sx, 136, sx - 90, 136, FORCE, 3.5, 16)      # from the sphere, between its charges (teacher B 815)
    f.tex(sx - 68, 112, r"\overline{F}", "end", FORCE)
    f.tex(sx, 326, r"\text{metallipallo}", "middle", MUTED)
    # the insulator: a charged balloon beside a wall whose molecules are polarised
    f.rect(470, 56, 116, 248, H.grad(f, "fy610-seina", SAND_LIGHT, PAPER, horizontal=True), RULE, 2)
    f.line(470, 56, 470, 304, INK, 2.5)
    for i in range(3):
        for j in range(6):
            mx, my = 502 + i * 34, 82 + j * 40
            f.add(f'<ellipse cx="{mx}" cy="{my}" rx="15" ry="10" fill="{WHITE}" stroke="{MUTED}" stroke-width="1.5"/>')
            f.line(mx - 12, my, mx - 4, my, HOT, 2.5); f.line(mx - 8, my - 4, mx - 8, my + 4, HOT, 2.5)
            f.line(mx + 4, my, mx + 12, my, COLD, 2.5)
    balloon(f, "fy610-ilma-inf", 394, 176, 50, 62)
    for (x, y) in ((378, 150), (410, 150), (372, 180), (404, 182), (390, 210)): minus(f, x, y, 8)
    f.arrow(394, 165, 464, 165, FORCE, 3.5, 16)        # from the balloon, between its charges
    f.tex(462, 138, r"\overline{F}", "end", FORCE)
    f.tex(394, 290, r"\text{ilmapallo}", "middle", MUTED)
    f.tex(528, 326, r"\text{seinä}", "middle", MUTED)
    return f.svg()


# --- Ydinajatus: the field around a point charge, qualitatively --------------------------------------------------
def head_on(f, x, y, ang, s=11, col=INK):
    ux, uy = math.cos(ang), math.sin(ang)
    px, py = -uy, ux
    pts = [(x + ux * s, y + uy * s), (x - ux * s + px * s * 0.7, y - uy * s + py * s * 0.7), (x - ux * s - px * s * 0.7, y - uy * s - py * s * 0.7)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts) + " Z", col)


def kentta():
    f = new("fy610-kentta", 340, "Kaavakuva, ei mittakaavassa, kaksi paneelia. Vasemmalla positiivinen pistevaraus, "
            "jonka ympärillä on kahdeksan säteittäistä kenttäviivaa, nuolet varauksesta poispäin. Oikealla negatiivinen "
            "pistevaraus, jonka kenttäviivojen nuolet osoittavat varausta kohti. Kummankin oikealla puolella on pieni "
            "positiivinen testivaraus, ja punainen voimanuoli osoittaa kenttäviivan suuntaan: positiivisesta varauksesta "
            "poispäin ja negatiivista varausta kohti. Kenttäviivat ovat vihreitä, voimanuoli punainen. Viivat ovat lähellä varausta tiheässä ja harvenevat kauempana.")
    f.line(300, 14, 300, 326, RULE, 1.5, "6 6")
    for x0, sign in ((0, 1), (300, -1)):
        cx, cy = x0 + 120, 150
        for k in range(8):
            a = k * math.pi / 4
            r0, r1 = 30, 112
            f.line(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a), GOOD, 2)
            rm = 42 if sign < 0 and k == 0 else 66      # the head by the test charge stays clear of the force arrow
            head_on(f, cx + rm * math.cos(a), cy + rm * math.sin(a), a if sign > 0 else a + math.pi, col=GOOD)
        sphere(f, f"fy610-q-{'p' if sign > 0 else 'n'}", cx, cy, 22, HOT_LIGHT if sign > 0 else COLD)
        f.line(cx - 10, cy, cx + 10, cy, INK if sign > 0 else WHITE, 3)
        if sign > 0: f.line(cx, cy - 10, cx, cy + 10, INK, 3)
        # a small positive test charge on the horizontal line, the force on it along the line
        tx = cx + 104
        plus(f, tx, cy, 8)
        if sign > 0:
            f.arrow(tx + 7, cy, tx + 49, cy, FORCE, 3.5, 14)        # from the test charge
        else:
            f.arrow(tx - 7, cy, tx - 49, cy, FORCE, 3.5, 14)
        f.tex(tx + 32 if sign > 0 else tx - 32, cy - 22, r"\overline{F}", "middle", FORCE)
        f.tex(cx, 296, r"+Q" if sign > 0 else r"-Q", "middle")
    f.tex(12, 26, r"\text{kenttäviiva}", "start", MUTED)
    f.line(84, 40, 120, 62, MUTED, 1.5); f.circle(120, 62, 3.5, MUTED)
    return f.svg()


# --- Kaava: the forces of Coulomb's law -------------------------------------------------------------------------
def coulomb():
    f = new("fy610-coulomb", 364, "Kaavakuva, ei mittakaavassa. Ylhäällä samanmerkkiset varaukset q1 ja q2, molemmat "
            "positiivisia: varaukseen q1 vaikuttava voima F21 osoittaa vasemmalle poispäin q2:sta ja varaukseen q2 "
            "vaikuttava voima F12 oikealle poispäin q1:stä, joten varaukset hylkivät toisiaan. Alhaalla erimerkkiset "
            "varaukset, q1 positiivinen ja q2 negatiivinen: voimat osoittavat toisiaan kohti, joten varaukset vetävät "
            "toisiaan puoleensa. Kaikki neljä voimanuolta ovat yhtä pitkiä. Alimpana varausten keskipisteiden välinen "
            "etäisyys r.")
    f.tex(300, 22, r"\text{samanmerkkiset varaukset hylkivät}", "middle")
    f.tex(300, 192, r"\text{erimerkkiset varaukset vetävät}", "middle")
    f.line(12, 168, 588, 168, RULE, 1.5, "6 6")
    x1, x2, L = 200, 400, 72
    for y, unlike in ((96, False), (266, True)):
        sphere(f, f"fy610-c1-{int(unlike)}", x1, y, 24, HOT_LIGHT)
        sphere(f, f"fy610-c2-{int(unlike)}", x2, y, 24, COLD if unlike else HOT_LIGHT)
        f.line(x1 - 10, y, x1 + 10, y, INK, 3); f.line(x1, y - 10, x1, y + 10, INK, 3)
        f.line(x2 - 10, y, x2 + 10, y, WHITE if unlike else INK, 3)
        if not unlike: f.line(x2, y - 10, x2, y + 10, INK, 3)
        if unlike:
            f.arrow(x1 + 24, y, x1 + 26 + L, y, FORCE, 4, 18); f.arrow(x2 - 24, y, x2 - 26 - L, y, FORCE, 4, 18)
            f.tex(x1 + 54, y - 38, r"\overline{F}_{21}", "middle", FORCE); f.tex(x2 - 54, y - 38, r"\overline{F}_{12}", "middle", FORCE)
        else:
            f.arrow(x1 - 24, y, x1 - 26 - L, y, FORCE, 4, 18); f.arrow(x2 + 24, y, x2 + 26 + L, y, FORCE, 4, 18)
            f.tex(x1 - 62, y - 38, r"\overline{F}_{21}", "middle", FORCE); f.tex(x2 + 62, y - 38, r"\overline{F}_{12}", "middle", FORCE)
        f.tex(x1, y + 44, r"q_1", "middle"); f.tex(x2, y + 44, r"q_2", "middle")
    # the distance between the centres
    y = 342
    f.line(x1, y - 9, x1, y + 9, INK, 2); f.line(x2, y - 9, x2, y + 9, INK, 2)
    f.line(x1, y, 284, y, INK, 2); f.line(316, y, x2, y, INK, 2)
    f.tex(300, y, r"r", "middle", w=26)
    return f.svg()


# --- Kaava: F against r, the inverse square ------------------------------------------------------------------
def kuvaaja():
    f = new("fy610-kuvaaja", 360, "Kuvaaja mittakaavassa: kahden pistevarauksen, q1 = q2 = 20 nC, välinen voima F "
            "millinewtoneina etäisyyden r funktiona senttimetreinä. Käyrä laskee jyrkästi. Etäisyydellä 3 cm voima on "
            "4,0 mN, kaksinkertaisella etäisyydellä 6 cm neljäsosa eli 1,0 mN, kolminkertaisella 9 cm yhdeksäsosa eli "
            "0,44 mN ja nelinkertaisella 12 cm kuudestoistaosa eli 0,25 mN. Pisteiden viereen on merkitty F, F/4, F/9 "
            "ja F/16.")
    ax = Axes(f, (84, 310), (470, 72), x=(0, 14), y=(0, 4.5), xticks=[3, 6, 9, 12], yticks=[1, 2, 3, 4],
              xlabel=r"r\ (\text{cm})", ylabel=r"F\ (\text{mN})")
    ax.curve(lambda r: F_mN(20, 20, r), 2.9, 13.6, COLD, 3)
    for r, lab in ((3, r"F"), (6, r"\tfrac{F}{4}"), (9, r"\tfrac{F}{9}"), (12, r"\tfrac{F}{16}")):
        v = F_mN(20, 20, r)
        ax.point(r, v, INK)
        f.tex(ax.X(r) + 14, ax.Y(v) - 30, lab, "start", w=44)
    f.tex(ax.X(3) + 14, ax.Y(4.0) + 4, r"4{,}0\,\text{mN}", "start", MUTED, w=110)
    ax.guide(3, F_mN(20, 20, 3))
    return f.svg()


# --- Tarkista osaamisesi: a force graph without the charges ---------------------------------------------------
def check_graph():
    f = new("fy610-check", 390, "Kuvaaja mittakaavassa: kahden samanlaisen, yhtä suuresti varatun pienen pallon välinen "
            "voima F millinewtoneina pallojen keskipisteiden etäisyyden r funktiona senttimetreinä, ruudukon välit 1 cm ja "
            "1 mN. Mallin laskemat pisteet ovat (3,0 cm; 8,99 mN), (4,0 cm; 5,06 mN), (5,0 cm; 3,24 mN), (6,0 cm; "
            "2,25 mN) ja (9,0 cm; 1,00 mN), ja niiden kautta kulkee laskeva käyrä.")
    ax = Axes(f, (84, 330), (480, 72), x=(0, 10), y=(0, 10), xticks=list(range(1, 11)), yticks=list(range(1, 11)),
              xlabel=r"r\ (\text{cm})", ylabel=r"F\ (\text{mN})",
              xfmt=lambda v: fi(v) if v % 2 == 0 else "", yfmt=lambda v: fi(v) if v % 2 == 0 else "")
    ax.curve(lambda r: F_mN(30, 30, r), 2.85, 9.8, COLD, 3)
    for r in (3, 4, 5, 6, 9):
        ax.point(r, F_mN(30, 30, r), INK)
    return f.svg()


# --- Exercise fy6-10-L2-10: two charge pairs on one grid, the charges not written ---------------------------------
def ex_pari():
    f = new("fy610-ex-pari", 390, "Kuvaaja mittakaavassa: kahden varausparin A ja B välinen voima F millinewtoneina "
            "pallojen keskipisteiden etäisyyden r funktiona senttimetreinä, ruudukon välit 1 cm ja 1 mN. Sininen käyrä A "
            "alkaa etäisyydeltä 3 cm ja punainen käyrä B etäisyydeltä 4,4 cm; kumpikin laskee etäisyyden kasvaessa, ja "
            "käyrä B on koko matkan käyrän A yläpuolella.")
    ax = Axes(f, (84, 330), (480, 72), x=(0, 12), y=(0, 8), xticks=list(range(1, 13)), yticks=list(range(1, 9)),
              xlabel=r"r\ (\text{cm})", ylabel=r"F\ (\text{mN})",
              xfmt=lambda v: fi(v) if v % 2 == 0 else "", yfmt=lambda v: fi(v) if v % 2 == 0 else "")
    ax.curve(lambda r: F_mN(20, 20, r), 2.9, 11.8, COLD, 3)
    ax.curve(lambda r: F_mN(20, 80, r), 4.4, 11.8, HOT, 3)
    f.tex(ax.X(3.0) + 22, ax.Y(F_mN(20, 20, 3.0)) - 16, r"\text{A}", "start", COLD, w=30)
    f.tex(ax.X(4.4) + 22, ax.Y(F_mN(20, 80, 4.4)) - 4, r"\text{B}", "start", HOT, w=30)
    return f.svg()


# --- the opening illustration -------------------------------------------------------------------------------------
def hero():
    """The comb lifting paper bits and the balloon on the wall: the chair and the sweater were dropped (teacher 2026-11-11,
    illustration audit), and the two remaining scenes moved together into the middle."""
    f = H.hero("fy610-hero", "Kuvitus: huoneen vaalea seinä, jossa sininen ilmapallo pysyy kiinni seinässä ilman "
               "teippiä, ja sen naru roikkuu alas. Vasemmalla pöydällä on "
               "muovikampa, jota kohti pienet paperisilpun palat nousevat pöydältä.")
    f.rect(0, 0, 1200, 600, PAPER)
    f.rect(0, 0, 1200, 430, H.grad(f, "fy610h-wall", GLASS, PAPER))
    f.rect(0, 420, 1200, 14, RULE)                                       # skirting board
    f.rect(0, 434, 1200, 166, H.grad(f, "fy610h-floor", SAND_LIGHT, SAND))
    for k in range(5):
        f.line(0, 470 + 30 * k, 1200, 470 + 30 * k, SAND_DARK, 2)
    # the balloon on the wall, with a faint shadow and its string
    bx = 830
    f.add(f'<ellipse cx="{bx + 12}" cy="226" rx="98" ry="118" fill="{RULE}" fill-opacity="0.35"/>')
    f.defs_add(f'<radialGradient id="fy610h-balloon" cx="0.35" cy="0.3" r="0.85"><stop offset="0" stop-color="{COLD_LIGHT}"/>'
               f'<stop offset="1" stop-color="{COLD}"/></radialGradient>')
    f.path(f"M{bx},346 C{bx - 10},380 {bx + 16},410 {bx},446 C{bx - 14},480 {bx + 12},510 {bx - 2},540", stroke=INK, w=2.5, extra='stroke-linecap="round"')
    f.path(f"M{bx - 10},344 L{bx},328 L{bx + 10},344 Z", COLD, INK, 2.5)
    f.add(f'<ellipse cx="{bx}" cy="210" rx="98" ry="120" fill="url(#fy610h-balloon)" stroke="#1f2933" stroke-width="3"/>')
    f.path(f"M{bx - 52},140 Q{bx - 40},112 {bx - 10},104", stroke=WHITE, w=8, extra='stroke-linecap="round" stroke-opacity="0.7"')
    # the table with a comb lifting paper bits
    tx = 200
    f.rect(70 + tx, 330, 330, 22, H.grad(f, "fy610h-top", SAND, GRAIN), INK, 3, rx=6)
    f.rect(96 + tx, 352, 18, 190, GRAIN, INK, 3, rx=5); f.rect(356 + tx, 352, 18, 190, GRAIN, INK, 3, rx=5)
    f.rect(190 + tx, 220, 150, 22, IRON, INK, 3, rx=6)                   # the comb, held above the table
    for k in range(12):
        f.rect(196 + tx + 12 * k, 242, 6, 22, IRON, INK, 1.5, rx=2)
    bits = [(206, 300, 10), (236, 286, -18), (262, 306, 24), (292, 290, 8), (318, 312, -30), (180, 318, 14),
            (246, 318, -6), (300, 320, 40), (330, 324, -12)]
    for x, y, rot in bits:
        x += tx
        f.add(f'<rect x="{x - 9}" y="{y - 5}" width="18" height="10" rx="2" fill="{WHITE}" stroke="{INK}" stroke-width="2" '
              f'transform="rotate({rot} {x} {y})"/>')
    return f.svg()


# --- Task figures: option pictures (chapter task ennuste-1 and bank task fy6-10-L1-06) -------------------------------
# ennuste-1: two +20 nC balls 3,0 cm apart (faint dashed reference row, force arrows of length L), then 6,0 cm apart
# with the force arrows of length 0,50 L / 0,25 L / 1,0 L / 0,90 L. Names say the drawn arrow length, not the answer.
ARROW_L = 60


def _ball(f, x, y, dashed=False, r=17):
    if dashed:
        f.add(f'<circle cx="{n(x)}" cy="{n(y)}" r="{r}" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="5 4"/>')
    else:
        plus(f, x, y, r)


def _opt_dist(fid, factor, text):
    f = new(fid, 275, "Kaavakuva, mittakaavassa. Ylhäällä katkoviivalla haalea vertailukuva: kaksi palloa, joiden "
            "varaus on 20 nC, etäisyydellä 3,0 cm toisistaan, ja kummassakin harmaa voimanuoli, jonka pituus on L ja joka "
            "osoittaa poispäin toisesta pallosta. Alhaalla samat pallot 6,0 cm:n etäisyydellä toisistaan, kummassakin "
            "punainen voimanuoli poispäin toisesta pallosta, pituus " + text + ".", width=460)
    c, ref, new_d, ra = 230, 38, 76, 17
    y0, y1 = 62, 184
    for sgn in (-1, 1):                          # the reference row: ghost balls 3,0 cm apart, arrows of length L
        x = c + sgn * ref
        _ball(f, x, y0, True)
        f.arrow(x + sgn * ra, y0, x + sgn * (ra + ARROW_L), y0, MUTED, 3, 12)
    f.line(c - ref, y0 + 30, c + ref, y0 + 30, MUTED, 1.5, "5 4")
    f.tex(c, y0 + 52, r"3{,}0\,\text{cm}", "middle", MUTED)
    f.tex(c - ref - ra - ARROW_L - 24, y0, r"\overline{F}_0", "end", MUTED)
    for sgn in (-1, 1):                          # the new row: balls 6,0 cm apart, arrows pointing apart
        x = c + sgn * new_d
        _ball(f, x, y1)
        f.arrow(x + sgn * ra, y1, x + sgn * (ra + ARROW_L * factor), y1, FORCE, 3.5, 12)
    f.line(c - new_d, y1 + 34, c + new_d, y1 + 34, INK, 2)
    f.line(c - new_d, y1 + 26, c - new_d, y1 + 42, INK, 2); f.line(c + new_d, y1 + 26, c + new_d, y1 + 42, INK, 2)
    f.tex(c, y1 + 62, r"6{,}0\,\text{cm}", "middle")
    f.tex(c - new_d - ra - ARROW_L * factor - 8, y1, r"\overline{F}", "end", FORCE)
    return f.svg()


def opt_half(): return _opt_dist("fy610-opt-half", 0.5, "0,50 L")
def opt_quarter(): return _opt_dist("fy610-opt-quarter", 0.25, "0,25 L")
def opt_same(): return _opt_dist("fy610-opt-same", 1.0, "1,0 L")
def opt_slight(): return _opt_dist("fy610-opt-slight", 0.9, "0,90 L")


# fy6-10-L1-06: the rod (six minus signs in every option) and the wool cloth with the drawn charge marks
def _pick_wool(name, sign, count):
    desc = {0: "jossa ei ole yhtään varausmerkkiä.", 3: "jossa on kolme plusmerkkiä.",
            6: "jossa on kuusi " + ("miinus" if sign == "-" else "plus") + "merkkiä."}[count]
    f = new("fy610-" + name, 220, "Kaavakuva. Vasemmalla muovisauva, jossa on kuusi miinusmerkkiä. Oikealla villakangas, " + desc)
    f.rect(30, 70, 250, 40, H.grad(f, "fy610-sauva-" + name, RULE_LIGHT, RULE), INK, 2.5, rx=20)
    for k in range(6):
        minus(f, 62 + k * 38, 90, 9)
    f.tex(155, 148, r"\text{muovisauva}", "middle", MUTED)
    wx, wy = 370, 40
    wool(f, "fy610-villa-" + name, wx, wy, 190, 120)
    pts = [(wx + 45 + 50 * (k % 3), wy + 38 + 44 * (k // 3)) for k in range(6)] if count == 6 else \
          [(wx + 45 + 50 * k, wy + 60) for k in range(3)]
    if count:
        charges(f, pts[:count], sign * count)
    f.tex(wx + 95, 198, r"\text{villa}", "middle", MUTED)
    return f.svg()


def pick_wool_neutral(): return _pick_wool("pick-wool-neutral", "+", 0)
def pick_wool_negative(): return _pick_wool("pick-wool-negative", "-", 6)
def pick_wool_equal_positive(): return _pick_wool("pick-wool-equal-positive", "+", 6)
def pick_wool_less_positive(): return _pick_wool("pick-wool-less-positive", "+", 3)


# --- theory: forces of two charges on a third one on the same line ---------------------------------------------
def big_charge(f, x, y, sign, r=24):
    f.circle(x, y, r, "#f2a69c" if sign == "+" else "#d0e6fb", HOT if sign == "+" else COLD, 3)
    f.line(x - 10, y, x + 10, y, INK, 4)
    if sign == "+": f.line(x, y - 10, x, y + 10, INK, 4)


def kolme_varausta():
    """Varaukset +2q, +q ja ±q, välit yhtä suuret: F1 : F2 = 2 : 1 (Coulombin laki). Voimanuolet alkavat varauksen reunasta."""
    F1, F2, r = 110.0, 55.0, 24.0
    f = Fig("fy610-kolme-varausta", 470, "Kaksi tilannetta, voimanuolet mittakaavassa. Kummassakin kolme varausta on suoralla yhtä "
            "etäällä toisistaan: vasemmalla +2q, keskellä tarkasteltava varaus +q ja oikealla kolmas varaus. Voimanuolet "
            "alkavat keskimmäisestä varauksesta. Ylemmässä kolmas varaus on +q: vasemman varauksen voima F1 osoittaa "
            "oikealle ja oikean voima F2 vasemmalle. F1 on kaksi kertaa niin pitkä kuin F2. Alemmassa kolmas varaus on −q: "
            "molemmat voimat osoittavat oikealle. Kummankin tilanteen alla sama varaus on piirretty uudelleen ja siihen "
            "summavoima F, joka osoittaa oikealle: ylemmässä se on yhtä pitkä kuin F2, alemmassa voimien pituuksien summa.")
    xl, xm, xr = 70, 250, 430

    def panel(y, sign, title):
        f.tex(12, y + 14, title, "start")
        cy = y + 94
        f.line(30, cy, 570, cy, RULE, 2)
        big_charge(f, xl, cy, "+"); big_charge(f, xm, cy, "+"); big_charge(f, xr, cy, sign)
        f.tex(xl, cy - 44, r"+2q", "middle"); f.tex(xm, cy - 44, r"+q", "middle")
        f.tex(xr, cy - 44, r"+q" if sign == "+" else r"-q", "middle")
        if sign == "+":
            f.arrow(xm + r, cy, xm + r + F1, cy, INK, 5, 18)
            f.arrow(xm - r, cy, xm - r - F2, cy, IRON, 5, 18)
            f.tex(xm + r + F1 - 12, cy + 30, r"\overline{F}_1", "middle")
            f.tex(xm - r - F2 + 12, cy + 30, r"\overline{F}_2", "middle", IRON)
            total = F1 - F2
        else:
            dy = 9.0
            x0 = xm + math.sqrt(r * r - dy * dy)
            f.arrow(x0, cy - dy, x0 + F1, cy - dy, INK, 5, 16)
            f.arrow(x0, cy + dy, x0 + F2, cy + dy, IRON, 5, 16)
            f.tex(x0 + F1 - 8, cy - 36, r"\overline{F}_1", "middle")
            f.tex(x0 + F2 - 8, cy + 38, r"\overline{F}_2", "middle", IRON)
            total = F1 + F2
        sy = cy + 86
        big_charge(f, xm, sy, "+")
        f.arrow(xm + r, sy, xm + r + total, sy, GOOD, 7, 22)
        f.tex(xm + r + total + 14, sy, r"\overline{F}", "start", GOOD)

    panel(0, "+", r"\text{Vastakkaiset voimat}")
    f.line(12, 228, 588, 228, RULE, 1.5, "6 6")
    panel(244, "-", r"\text{Samansuuntaiset voimat}")
    return f.svg()


# --- task figures (work queue 115.B, B 1267) -----------------------------------------------------------
def radial(f, cx, cy, count, r0, r1, rm, inward):
    for k in range(count):
        a = 2 * math.pi * k / count
        f.line(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a), GOOD, 2)
        head_on(f, cx + rm * math.cos(a), cy + rm * math.sin(a), a + math.pi if inward else a, col=GOOD)


def task_field_unsigned():
    f = Fig("fy610-task-unsigned", 300, "Pistevaraus, jonka merkkiä ei ole piirretty, ja kahdeksan säteittäistä kenttäviivaa. "
            "Viivojen nuolet osoittavat varausta kohti.", width=360)
    radial(f, 180, 150, 8, 22, 135, 78, True)
    sphere(f, "fy610-tu-q", 180, 150, 22, ALUMINIUM)     # grey: the chapter's red and blue would give the sign away
    return f.svg()


def task_field_p():
    f = Fig("fy610-task-p", 300, "Positiivinen pistevaraus ja kuusi säteittäistä kenttäviivaa, nuolet varauksesta poispäin. "
            "Piste P on kahden vierekkäisen viivan välissä, lähempänä toista viivaa.", width=360)
    cx, cy = 165, 150
    radial(f, cx, cy, 6, 22, 135, 68, False)
    sphere(f, "fy610-tp-q", cx, cy, 22, HOT_LIGHT)
    f.line(cx - 10, cy, cx + 10, cy, INK, 3); f.line(cx, cy - 10, cx, cy + 10, INK, 3)
    a, r = math.radians(-20), 108
    px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    f.circle(px, py, 5, INK)
    f.tex(px + 11, py - 5, r"P", "start")
    return f.svg()


W2, H2, A, Bx, Y = 420, 320, 140, 280, 160


def trace(deg, q0=20):
    """The field line that leaves +Q at (A, Y) in the direction deg (0 = towards −Q), until −Q or the frame."""
    x, y = A + q0 * math.cos(math.radians(deg)), Y - q0 * math.sin(math.radians(deg))
    pts = [(x, y)]
    for _ in range(4000):
        ex = ey = 0.0
        for cx, q in ((A, 1), (Bx, -1)):
            dx, dy = x - cx, y - Y; r3 = math.hypot(dx, dy) ** 3
            ex += q * dx / r3; ey += q * dy / r3
        m = math.hypot(ex, ey)
        x += 2 * ex / m; y += 2 * ey / m
        if math.hypot(x - Bx, y - Y) <= q0 or not (8 <= x <= W2 - 8 and 8 <= y <= H2 - 8): break
        pts.append((x, y))
    return pts


def line_with_head(f, pts, at):
    f.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), stroke=GOOD, w=2)
    i = max(1, min(len(pts) - 2, int(len(pts) * at)))
    (x0, y0), (x1, y1) = pts[i - 1], pts[i + 1]
    head_on(f, pts[i][0], pts[i][1], math.atan2(y1 - y0, x1 - x0), s=9, col=GOOD)


def task_dipole():
    f = Fig("fy610-task-dipole", H2, "Kaksi yhtä suurta pistevarausta, +Q vasemmalla ja −Q oikealla, ja niiden kenttäviivat "
            "positiivisesta varauksesta negatiiviseen. Varausten puolivälissä suoralla viivalla on merkitty piste.", width=W2)
    mirror = lambda pts: [(W2 - x, y) for x, y in reversed(pts)]
    line_with_head(f, [(A + 20 + k, Y) for k in range(0, 101, 2)], 0.24)
    for d in (45, 85):
        for s in (1, -1): line_with_head(f, trace(s * d), 0.5)
    for d in (135, 180):                                   # the outer lines leave the picture; −Q's are their mirror
        for s in ((1, -1) if d != 180 else (1,)):
            pts = trace(s * d)
            line_with_head(f, pts, 0.55)
            line_with_head(f, mirror(pts), 0.45)
    for x, sign, fill in ((A, 1, HOT_LIGHT), (Bx, -1, COLD)):
        sphere(f, f"fy610-td-q{sign + 1}", x, Y, 20, fill)
        f.line(x - 9, Y, x + 9, Y, INK if sign > 0 else WHITE, 3)
        if sign > 0: f.line(x, Y - 9, x, Y + 9, INK, 3)
    f.circle((A + Bx) / 2, Y, 5.5, INK)
    f.tex(A, 300, r"+Q", "middle"); f.tex(Bx, 300, r"-Q", "middle")
    return f.svg()


FIGURES = {"hero": hero, "hankaus": hankaus, "influenssi": influenssi, "kentta": kentta, "coulomb": coulomb,
           "kuvaaja": kuvaaja, "check-graph": check_graph, "ex-pari": ex_pari,
           "opt-half": opt_half, "opt-quarter": opt_quarter, "opt-same": opt_same, "opt-slight": opt_slight,
           "pick-wool-neutral": pick_wool_neutral, "pick-wool-negative": pick_wool_negative,
           "pick-wool-equal-positive": pick_wool_equal_positive, "pick-wool-less-positive": pick_wool_less_positive, "kolme-varausta": kolme_varausta, "task-field-unsigned": task_field_unsigned, "task-field-p": task_field_p, "task-dipole": task_dipole}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "task-field-unsigned": "safe",
    "task-field-p": "safe",
    "task-dipole": "safe",
    "hero": "decorative",
    "hankaus": "reveals: rubbing moves electrons from the wool to the balloon, Q = -3e and +3e, the total stays zero",
    "influenssi": "reveals: induced charges in a metal sphere and polarised wall molecules make a neutral body attracted",
    "kentta": "reveals: the field lines of a positive and a negative point charge and the force on a positive test charge",
    "coulomb": "reveals: equal and opposite forces F12 and F21, repulsion for like and attraction for unlike charges",
    "kuvaaja": "reveals: F(r) for 20 nC and 20 nC, 4,0 mN at 3 cm, a quarter at twice the distance",
    "check-graph": "safe: F(r) points of two equal charges (30 nC each, not written): 8,99 mN at 3,0 cm ... 1,00 mN at 9,0 cm",
    "ex-pari": "safe: F(r) curves of two charge pairs A and B on a 1 cm and 1 mN grid, charges not written (made for task fy6-10-L2-10)",
    "opt-half": "safe: one option of task ennuste-1 (6,0 cm apart, force arrows 0,50 L), no verdict",
    "opt-quarter": "reveals: the right option of task ennuste-1 (6,0 cm apart, force arrows 0,25 L)",
    "opt-same": "safe: one option of task ennuste-1 (6,0 cm apart, force arrows 1,0 L), no verdict",
    "opt-slight": "safe: one option of task ennuste-1 (6,0 cm apart, force arrows 0,90 L), no verdict",
    "pick-wool-neutral": "safe: one option of task fy6-10-L1-06 (rod with six minus signs, wool without charge marks), no verdict",
    "pick-wool-negative": "safe: one option of task fy6-10-L1-06 (rod and wool both with six minus signs), no verdict",
    "pick-wool-equal-positive": "reveals: the right option of task fy6-10-L1-06 (rod six minus signs, wool six plus signs)",
    "pick-wool-less-positive": "safe: one option of task fy6-10-L1-06 (rod six minus signs, wool three plus signs), no verdict",
    "kolme-varausta": "reveals: opposite forces on the middle charge subtract (F1 : F2 = 2 : 1) and forces of the same direction add",
}
