"""ESIMERKKI, ei yhdistettäväksi (selvitys docs/audits/2026-12-05-pystykaaviot-sarakkeet-selvitys.md).

Piirtää luvun fy9-lampo tunnistuskaavion (`kartta`) samoista riveistä ja tilannekuvista kahtena asetteluna:
yksi sarake (358 yksikköä leveä, puhelin) ja kaksi saraketta (716 yksikköä, leveä näyttö). Runkoviiva on poissa:
ylin kysymys on koko leveydellä ja jokaisella kortilla on vihreä yläviiva. Korttien sisältö, fonttikoot ja
tilannekuvat ovat täsmälleen nykyisen kuvan (lessons/units/fy9-lampo/figures.py).

Lisäys (opettaja 2026-12-05 "näissä on ihan turhaan monia kehyksiä"):  vähentää kehykset. Kortti on valkoinen
ja sillä on sivun ohut reunaviiva (--line), tilannekuvalla ei ole omaa laatikkoa eikä taustaa, otsikon alta on erotinviiva
pois, yläviiva pois, ja kysymys on "Lisää ennusteita" -laatikon täytteellä ja ohuella reunalla (details.fold). Kuvan
ulkokehys lähtee PR:ssä #1119 (site.css), ei tässä. Värit ovat tässä site.css:n arvoja kirjaimellisina; toteutuksessa
ne ovat style="fill:var(--surface)" jne., jotta teemoitettu kurssi pitää sävynsä.

    python3 esimerkki.py <ulos-kansio>      # kartta-{1,2,3}.svg (vain sarakkeet) ja kartta-{1,2,3}-kevyt.svg
"""
import importlib.util, pathlib, sys

ROOT = pathlib.Path(__file__).resolve()
while not (ROOT / "scripts" / "figlib.py").is_file(): ROOT = ROOT.parent
sys.path.insert(0, str(ROOT / "scripts"))
spec = importlib.util.spec_from_file_location("lampo", ROOT / "lessons/units/fy9-lampo/figures.py")
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
from figlib import Fig, INK, MUTED, WHITE, RULE_LIGHT, SAND_LIGHT, SAND

LINE, SURFACE, FOLD = "#e3dccb", "#fff", "#f1f4ed"      # site.css --line, --surface, color-mix(--accent-soft 55 %, --bg)
M, CW, GAP, HUB = 8, 342, 16, 72            # margin, card width (as today), gap between cards, the question box

ROWS = [
    (r"\text{lämpötila muuttuu, olomuoto ei}", [r"\to\ \text{lämpeneminen}"], r"Q = cm\Delta T", 130, L._la_lampeneminen, False),
    (r"\text{jää sulaa tai vesi jäätyy}", [r"\to\ \text{sulamislämpö}"], r"Q = sm", 100, L._la_sulaminen, False),
    (r"\text{vesi kiehuu tai höyry tiivistyy}", [r"\to\ \text{höyrystymislämpö}"], r"Q = rm", 100, L._la_kiehuminen, False),
    (r"\text{eristetty astia, sekoitus}", [r"\to\ \text{lämpötasapaino}"], r"Q_\text{luovutettu} = Q_\text{vastaanotettu}", 250, L._la_tasapaino, True),
    (r"\text{kappaleen pituus muuttuu}", [r"\to\ \text{lämpölaajeneminen}"], r"l = l_0(1 + \alpha\Delta T)", 190, L._la_pituus, True),
    (r"\text{nesteen tilavuus muuttuu}", [r"\to\ \text{lämpölaajeneminen}"], r"V = V_0(1 + \gamma\Delta T)", 190, L._la_tilavuus, True),
    (r"\text{lämpö johtuu seinän läpi}", [r"\to\ \text{U-arvo}"], r"P = UA\Delta T", 140, L._la_johtuminen, False),
]


def card_h(r, kevyt=False): return 46 + max(1, len(r[1])) * 22 + (30 if r[5] else 0) + 6 + L.PHF + (0 if kevyt else 8)


def card(f, r, x0, y, h, kevyt=False):
    sign, choice, law, pw, pic, wide = r
    x1 = x0 + CW
    if kevyt:
        f.rect(x0, y, CW, h, SURFACE, LINE, 1, 10)                               # one thin frame: the card
        f.tex(x0 + 14, y + 24, sign, "start", INK, size=19, w=CW - 28)
    else:
        f.rect(x0, y, CW, h, WHITE, MUTED, 2, 10)
        f.line(x0 + 12, y + 1, x1 - 12, y + 1, L.ACCENT, 4, cap="round")        # the top line replaces the spine
        f.tex(x0 + 14, y + 23, sign, "start", INK, size=19, w=CW - 28)
        f.line(x0 + 10, y + 40, x1 - 10, y + 40, RULE_LIGHT, 1.5)
    for k, c in enumerate(choice): f.tex(x0 + 14, y + 56 + 22 * k, c, "start", MUTED, size=17, w=168)
    body = max(1, len(choice)) * 22 + (30 if wide else 0)
    py = y + 56 + 22 * len(choice) + 6 if wide else y + 56
    px = x0 + 14 if wide else x1 - 10 - pw
    f.rect(px, py - 12, pw, 24, L.ACCENT, L.ACCENT, 2, 8)
    f.tex(px + pw / 2, py + 1, law, "middle", WHITE, size=17, w=pw - 8)
    if kevyt:                                                                    # the picture straight on the card: no box, no ground
        f.add(f'<g transform="translate({x0 + 10 + (L.PW - 144 * L.S) / 2:g},{y + h - L.PHF:g}) scale({L.S})">'); pic(f); f.add("</g>")
    else: L._pic(f, x0 + 10, y + h - 8 - L.PHF, pic)                             # the picture at the card's foot: level across a row


def kartta(cols, kevyt=False):
    width = M * 2 + CW * cols + GAP * (cols - 1)
    groups = [ROWS[k:k + cols] for k in range(0, len(ROWS), cols)]
    hs = [max(card_h(r, kevyt) for r in g) for g in groups]                            # a row is as tall as its taller card
    ys = [8 + HUB + 14 + sum(hs[:k]) + 14 * k for k in range(len(groups))]
    f = Fig(f"fy9la-kartta{cols}{'k' if kevyt else ''}", ys[-1] + hs[-1] + 8, L.ARIA_KARTTA, width=width, size=21)
    if kevyt: f.rect(M, 8, width - 2 * M, HUB, FOLD, LINE, 1, 12)
    else: f.rect(M, 8, width - 2 * M, HUB, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(width / 2, 8 + 26, r"\textbf{mistä tunnistan lain?}", "middle", INK, w=330)
    f.tex(width / 2, 8 + 54, r"\text{mitä aineelle tapahtuu?}", "middle", INK, size=17, w=340)
    for g, y, h in zip(groups, ys, hs):
        for c, r in enumerate(g): card(f, r, M + c * (CW + GAP), y, h, kevyt)
    return f.svg(f"kartta-{cols}" + ("-kevyt" if kevyt else ""))


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for cols in (1, 2, 3):
        for kevyt in (False, True):
            s = kartta(cols, kevyt); (out / f"kartta-{cols}{'-kevyt' if kevyt else ''}.svg").write_text(s)
            print(cols, kevyt, s[:42])
