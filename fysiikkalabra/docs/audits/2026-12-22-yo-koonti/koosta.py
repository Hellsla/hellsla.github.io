#!/usr/bin/env python3
"""Tuotti OPETTAJALLE.md:n yo/tehtavat.json:sta ennen B 541:n viemistä riveihin (älä aja uudelleen: tiedosto on opettajan hyväksymä näkymä). Ajo fysiikkalabra/-kansiosta: python docs/audits/2026-12-22-yo-koonti/koosta.py"""
import collections, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from yo_index import lesson_order, rows_for_lesson, row_ref  # noqa: E402

rows = json.loads((ROOT / "yo/tehtavat.json").read_text(encoding="utf-8"))
kerrat = json.loads((ROOT / "yo/kerrat.json").read_text(encoding="utf-8"))
cur = json.loads((ROOT / "curriculum.json").read_text(encoding="utf-8"))
titles = {l["id"]: l["title"] for v in cur.values() if isinstance(v, dict) for l in v.get("lessons", [])}
byid = {r["id"]: r for r in rows}
kausi = {k["id"]: k["kausi"] for k in kerrat}
here = pathlib.Path(__file__).resolve().parent
S = lambda i: f"{i[:7]} t{i.split('-t')[1].replace('-', ' ')}" if "-t" in i else i
short = lambda ls: ", ".join(l[2:] for l in ls) if ls else "–"
shown = lambda ls: max(ls, key=lesson_order)[2:] if ls else "–"
course = lambda l: lesson_order(l)[0]


def L(s): return ["fy" + x for x in s.split()] if s else []


def apply(rid, courses, new):
    old = byid[rid]["luvut"] if rid in byid else []
    return sorted(set([l for l in old if course(l) not in courses] + new), key=lesson_order)


# ---- A: ehdotukset, jotka muuttaisivat tiedostoa (rivi, kurssit, kyseisten kurssien luvut suosituksen jälkeen, peruste) ----
MUUTOS = [
    ("A", "2022-03-30-t9-9.2", {1, 2}, "2-5 2-4", "nettotuotto lasketaan lämpöarvosta"),
    ("A", "2024-09-24-t11-11.1", {1, 2}, "1-3", "lukematarkkuus on fy1-3:n asia"),
    ("A", "2024-09-24-t11-11.3", {1, 2}, "1-4", "kuvaajan sääntö on fy1-4:n asia"),
    ("A", "2024-09-24-t11-11.4", {1, 2}, "1-4 1-3", "sovite on fy1-4:n asia"),
    ("A", "2026-03-25-t2-2.1", {1, 2}, "1-4", "pelkkä kuvaajan lukeminen"),
    ("A", "2026-03-25-t2-2.2", {1, 2}, "1-4", "pelkkä kuvaajan lukeminen"),
    ("A", "2026-03-25-t11-11.3", {1, 2}, "1-2", "yksikkötarkastelu"),
    ("A", "2018-09-28-t11-11.5", {3}, "3-7", "tiivistyminen riittää"),
    ("A", "2019-03-15-t2-2.2", {3}, "3-12 3-8", "tiheysero selittyy lämpölaajenemisella"),
    ("A", "2020-09-29-t2-2.2", {3}, "3-6", "fy3-5 vain sivuaa"),
    ("A", "2022-03-30-t11-11.2", {3}, "3-12", "lämpösäteily; kaava annetaan"),
    ("A", "2022-09-22-t11-11.3", {3}, "3-14 3-12", "lämpötasapaino olomuodon muuttuessa"),
    ("A", "2023-03-24-t3-3.2", {3}, "3-7", "olomuodon muutos riittää"),
    ("A", "2024-09-24-t10-10.1", {3}, "3-6", "lämmönsiirtymistapoja ei tarvita"),
    ("A", "2026-09-22-t3-3.2", {3}, "3-11 3-10 3-5", "etumerkit nojaavat I pääsääntöön"),
    ("A", "2019-03-15-t5-5.4", {5}, "5-8", "voima ja jousimainen köysi"),
    ("A", "2022-03-30-t6-6.7", {5}, "5-10", "taittuminen ei ole fy5-11:n sisältöä (koonnin otanta vahvisti)"),
    ("A", "2023-03-24-t11-11.3", {5}, "5-5", "pelkät gravitaatiovoimat"),
    ("A", "2025-09-17-t9-9.3", {5}, "5-10 5-13", "seisova aalto"),
    ("A", "2023-03-24-t9-9.2", {8}, "8-4", "ratkeaa annetulla sirontakaavalla ja energian säilymisellä; fy8-12:ta ei tarvita (FY8:n kokonaisluenta)"),
    ("A", "2018-09-28-t10-10.1", {5}, "5-6 5-3", "sivuluku lisää"),
    ("A", "2018-09-28-t10-10.2", {5}, "5-6 5-3", "sivuluku lisää"),
    ("A", "2020-09-29-t10-10.5", {7}, "7-1 7-6", "selitys nojaa renkaan induktioon"),
    ("A", "2022-09-22-t6-6.2", {7}, "7-5 7-7", "sama asetelma kuin kohdassa 6.1"),
    ("A", "2024-03-27-t7-7.1", {7}, "7-6 7-5", "pyörrevirrat syntyvät vuon muutoksesta"),
]
# Rivit, jotka vain toinen lukija otti ja joita suositellaan lisättäviksi: (rivi, luvut, aihe, peruste)
LISAYS = [
    ("2018-09-28-t2-2.1", "1-4", None, "pelkkä kuvaajan piirtäminen"),
    ("2019-09-26-t2-2.2", "1-4", None, "sovitesuoran käyttö, kuten kohta 2.1"),
    ("2021-03-26-t10-10.2", "1-7", None, "massa ja tiheys"),
    ("2022-03-30-t11-11.1", "2-8", None, "kasvihuonekaasujen absorptio (rajatapaus)"),
]
# Pelkkä pääluku eroaa (ei vaikuta näkyvyyteen)
PAALUKU = [("2019-09-26-t2-2.2", "3-10", "järjestyksessä myöhempi"), ("2021-09-15-t9-9.1", "3-6", "")]
# Suositus = nykyinen tiedosto (lukijat eri mieltä, mitään ei muuteta)
PIDA = [
    ("FY1–FY2: lukujen joukko eroaa, pidetään ensimmäisen", "2021-03 t2 2.2; 2021-09 t2 2.1, 2.2; 2021-09 t9 9.2; 2022-03 t9 9.1, 9.3, 9.4; 2023-03 t2 2.1; 2024-03 t5 5.1; 2024-03 t8 8.3; 2024-03 t9 9.3; 2024-09 t11 11.5; 2025-03 t3 3.4; 2025-09 t2 2.1, 2.2; 2025-09 t3 3.1, 3.3; 2026-09 t2 2.1, 2.3"),
    ("FY1–FY2: vain ensimmäisellä, pidetään", "2020-03 t6 6.2; 2020-09 t4 4.1; 2020-09 t9 9.2; 2024-03 t9 9.4"),
    ("FY1: nopeuskuvaajan kulmakerroin (kiihtyvyys) pysyy FY1:ssä", "2023-03 t2 2.3; 2024-09 t2 2.1"),
    ("FY1–FY2: vain toisen lukijan 34 muuta riviä, ei lisätä", "perusteet: docs/audits/2026-12-22-yo-fy1-fy2/README.md, kohta C"),
    ("FY3: lukijat eri mieltä, pidetään ensimmäisen", "2018-09 t11 11.1; 2019-09 t2 2.1, 2.3; 2019-09 t9 9.2; 2020-03 t11 11.1; 2020-09 t2 2.1, 2.3; 2022-09 t10 10.3; 2022-09 t11 11.1, 11.2; 2023-03 t3 3.1, 3.7; 2024-03 t3 3.2; 2024-03 t8 8.4; 2025-03 t3 3.4; 2025-03 t9 9.2; 2025-09 t3 3.3; 2025-09 t9 9.1; 2026-03 t3 3.4"),
    ("FY3: vain toisen lukijan mekaniikkatehtävät, ei FY3-lukua", "2020-09 t4; 2023-09 t5"),
    ("FY3, periaate: vesi-, tuuli- ja bioenergia pysyy fy3-15:ssä", "2018-09 t9; 2019-09 t9; 2022-03 t9; 2023-09 t2 2.3"),
    ("FY3, periaate: ydinvoimala jää FY8:aan, ei FY3-lukua", "2019-03 t7; 2024-03 t8"),
    ("FY4: 12 näkyvään lukuun vaikuttavaa eroa, suositus on jo riveissä", "docs/audits/2026-12-22-yo-fy4/README.md (myös 2022-03 t5 5.1 ja 2026-03 t4 4.1: ensimmäisen mukaan)"),
    ("FY4: vain toisen lukijan rivit jätetty pois (sähkö, magnetismi, momentti, ympyräliike, värähtely)", "sama README"),
    ("FY4: vain ensimmäisellä, pidetään", "2023-03 t5 5.2; 2019-03 t5 5.6 (epävarma)"),
    ("FY5: eri pääluku, pidetään ensimmäisen", "2019-09 t11 11.2; 2020-09 t9 9.2; 2021-03 t6 6.1; 2022-03 t6 6.1, 6.2; 2023-09 t9 9.3; 2025-09 t5 5.1"),
    ("FY5: sama pääluku, eri sivuluvut (muut kuin yllä), pidetään ensimmäisen", "docs/audits/2026-12-22-yo-fy5/README.md, kohta B"),
    ("FY5: vain toisen lukijan 16 riviä, ei lisätä (FY7-rivit voivat saada fy5-4:n vain sivulukuna)", "sama README, kohta C"),
    ("FY7: FY6:lla jo tarkistetut rivit, FY7-lukua ei lisätä (tehty koonnissa)", "2022-09 t4 4.2; 2023-09 t11 11.2; 2024-03 t6 6.3; 2026-09 t6 6.1"),
    ("FY1–FY3: 2025-03 t3 3.3 on FY6:lla tarkistettu, FY2- ja FY3-lukuja ei lisätä (näkyisi silti fy6-6:ssa)", "2025-03 t3 3.3"),
    ("FY7: eri lukujoukko, pidetään ensimmäisen", "2019-09 t6 6.3; 2020-03 t7 7.1; 2020-09 t10 10.1; 2024-03 t11 11.1; 2025-09 t11 11.1, 11.2; 2026-09 t7 7.1"),
    ("FY7: vain toisen lukijan 18 riviä, ei lisätä", "docs/audits/2026-12-22-yo-fy7/README.md, kohta C"),
    ("FY8: kymmenen erimielisyyttä, suositus on jo riveissä (2021-03 t11: ei FY8-lukua, 2022-03 t7 7.2 ja 2024-03 t9 9.4: ei riviä)", "docs/audits/2026-12-22-yo-fy8/README.md"),
]
# Koonnin omat huomiot: (aihe, rivit, suositus)
KOONTI = [
    ("Väitetehtävä, jonka väitteitä YTL:n sivulla ei näy; aiheet ovat sisällöttömiä", "2025-03 t7 7.1, 7.2", "älä merkitse tarkistetuksi (jää luonnos)"),
    ("Pisteytysohjeesta ei näe koejärjestelyn muutoksia; aiheet ovat lähes toistensa kopioita", "2020-03 t4 4.2–4.6", "tarkista vain 4.1; 4.2–4.6 jäävät luonnos"),
]


def luku_rivit():
    """Mitä luku näyttäisi, jos kaikki rivit olisivat tarkistettuja."""
    fake = [dict(r, tarkistus={"tila": "tarkistettu"}) for r in rows if r["tarkistus"]["tila"] != "hylatty" and r["luvut"]]
    total = collections.Counter(max(r["luvut"], key=lesson_order) for r in fake)
    top = {l: rows_for_lesson(l, fake, kerrat) for l in titles}
    return total, top


def main():
    total, top = luku_rivit()
    out = ["# YO-hakemisto 47.5: koonti opettajalle", "",
           "Kuuden kurssipaketin ja FY6:n rivit ovat nyt tiedostossa `yo/tehtavat.json`. FY6:n 67 tarkistettua riviä (B 394) ovat ennallaan; kaikki muut rivit ovat `luonnos`, eikä niitä näytetä sivulla. Tämä tiedosto on tuotettu skriptillä `koosta.py`.", "",
           "**Vastaamisen tapa:** \"suositusten mukaan\" hyväksyy taulukoiden A–D suositukset. Poikkeukset voi antaa numerolla (esim. \"suositusten mukaan, paitsi A7\"). Kohdan (b) aihetekstit hyväksytään erikseen.", "",
           "## (a) Avoimet erimielisyydet", "",
           "### A. Suositus muuttaa lukuja", "",
           "Luvut ilman `fy`-etuliitettä. \"Näkyy\" = luku, jonka lopussa rivi olisi (luvuista viimeinen).", "",
           "| Nro | Rivi | Nyt | Suositus | Näkyy nyt → jälkeen | Peruste |", "|---|---|---|---|---|---|"]
    n = 0
    for _, rid, courses, new, why in MUUTOS:
        n += 1
        after = apply(rid, courses, L(new))
        now = byid[rid]["luvut"]
        a, b = shown(now), shown(after)
        out.append(f"| A{n} | {S(rid)} | {short(now)} | {short(after)} | {a if a == b else f'**{a} → {b}**'} | {why} |")
    out += ["", "### B. Suositus lisää rivin (vain toinen lukija otti)", "", "| Nro | Rivi | Lisättävä luku | Näkyy nyt → jälkeen | Aihe | Peruste |", "|---|---|---|---|---|---|"]
    for i, (rid, new, aihe, why) in enumerate(LISAYS, 1):
        now = byid[rid]["luvut"]
        after = sorted(set(now + L(new)), key=lesson_order)
        a, b = shown(now), shown(after)
        out.append(f"| B{i} | {S(rid)} | {new} | {a if a == b else f'**{a} → {b}**'} | {byid[rid]['aihe'] or '(uusi aihe kirjoitetaan)'} | {why} |")
    out += ["", "### C. Pidetään tiedosto ennallaan", "", "| Nro | Asia | Rivit |", "|---|---|---|"]
    out += [f"| C{i} | {a} | {b} |" for i, (a, b) in enumerate(PIDA, 1)]
    out += ["", "Pelkkä pääluku eroaa (ei näy sivulla): " + "; ".join(f"{S(r)} → {p}" for r, p, _ in PAALUKU) + ".",
            "", "### D. Koonnissa havaitut", "", "| Nro | Havainto | Rivit | Suositus |", "|---|---|---|---|"]
    out += [f"| D{i} | {a} | {b} | {c} |" for i, (a, b, c) in enumerate(KOONTI, 1)]
    extra = here / "fy8-luenta.md"
    if extra.exists(): out += ["", extra.read_text(encoding="utf-8").rstrip()]

    # (b)
    out += ["", "## (b) Uudet aihetekstit luvuittain", "",
            "Vain ne, jotka olisivat luvun lopun lohkossa heti, jos kaikki rivit merkittäisiin tarkistetuiksi (enintään kuusi uusinta). FY6:n jo hyväksyttyjä tekstejä ei toisteta. Muut luonnosrivit (vanhemmat) eivät näkyisi.", ""]
    for l in sorted(titles, key=lesson_order):
        new = [r for r in top[l] if byid[r["id"]]["tarkistus"]["tila"] != "tarkistettu"]
        if not new: continue
        out += [f"### {l} {titles[l]}", "", "| Koe | Tehtävä | Aihe |", "|---|---|---|"]
        out += [f"| {kausi[r['kerta']]} | {row_ref(r)} | {r['aihe']} |" for r in new] + [""]
    pushed = []
    now_shown = {r["id"] for l in titles for r in rows_for_lesson(l, rows, kerrat)}
    later = {r["id"] for l in titles for r in top[l]}
    pushed = sorted(now_shown - later)
    out += ["**Huom. FY6:** jos kaikki luonnokset hyväksytään, näistä tarkistetuista riveistä tulee lukunsa seitsemänneksi tai vanhemmaksi eivätkä ne enää näy (luku ei muutu): " + (", ".join(S(i) for i in pushed) or "ei yhtään") + ".", ""]

    # (c)
    out += ["## (c) Rivimäärät luvuittain", "", "\"Rivejä\" = rivit, joiden näkymispaikka luku on (kaikki, myös luonnos); sivu näyttää niistä enintään kuusi.", "", "| Kurssi | Luku: rivejä |", "|---|---|"]
    for c in range(1, 9):
        ls = sorted((l for l in titles if course(l) == c), key=lesson_order)
        if ls: out.append(f"| FY{c} | " + ", ".join(f"{l[2:]}: {total.get(l, 0)}" for l in ls) + " |")
    empty = [l for l in sorted(titles, key=lesson_order) if course(l) <= 8 and not total.get(l)]
    few = [l for l in sorted(titles, key=lesson_order) if course(l) <= 8 and 0 < total.get(l, 0) < 3]
    out += ["", "**Ei yhtään riviä:** " + ", ".join(f"{l} {titles[l]}" for l in empty) + ".", "", "**Alle kolme riviä:** " + ", ".join(few) + ".", ""]
    (here / "OPETTAJALLE.md").write_text("\n".join(out), encoding="utf-8")

    # näkymispaikat ja usean kurssin tehtävät
    tasks = collections.defaultdict(list)
    for r in rows:
        if r["luvut"]: tasks[(r["kerta"], r["tehtava"])].append(r)
    m = ["# Näkymispaikat: usean kurssin tehtävät", "",
         "Sääntö (`yo_index.rows_for_lesson`): rivi näkyy luvuistaan viimeisessä, ja luku näyttää enintään kuusi uusinta. Kukin osatehtävä on oma rivinsä, joten sama tehtävä voi näkyä usean luvun lopussa. Ehdotus on säännön mukainen paikka, ellei huomiossa sanota muuta.", "",
         "| Tehtävä | Kurssit | Osat → näkymispaikka |", "|---|---|---|"]
    count = 0
    for (kid, n_), rs in sorted(tasks.items()):
        cs = sorted({course(l) for r in rs for l in r["luvut"]})
        if len(cs) < 2: continue
        count += 1
        parts = collections.defaultdict(list)
        for r in rs: parts[shown(r["luvut"])].append(r["osa"])
        m.append(f"| {kid[:7]} t{n_} | {', '.join(f'FY{c}' for c in cs)} | " + "; ".join(f"{', '.join(o)} → {p}" for p, o in sorted(parts.items(), key=lambda kv: lesson_order('fy' + kv[0]))) + " |")
    multi = [r for r in rows if len({course(l) for l in r["luvut"]}) > 1]
    hidden = collections.Counter(c for r in multi for c in {course(l) for l in r["luvut"]} - {course(max(r["luvut"], key=lesson_order))})
    m += ["", f"Tehtäviä {count}. Rivejä, joilla on usean kurssin lukuja: {len(multi)}. Näistä jää näkymättä aiemman kurssin lohkossa: " + ", ".join(f"FY{c} {v}" for c, v in sorted(hidden.items())) + " riviä.", ""]
    (here / "nakymispaikat.md").write_text("\n".join(m) + (here / "arvio.md").read_text(encoding="utf-8"), encoding="utf-8")
    print("tasks", count, "multi", len(multi), dict(hidden), "empty", empty, "pushed", pushed)


main()
