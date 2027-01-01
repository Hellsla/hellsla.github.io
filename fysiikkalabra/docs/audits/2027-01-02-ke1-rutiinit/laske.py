#!/usr/bin/env python3
"""Writes ehdotukset.md: every number of the KE1 routine-template proposal is computed here (python3 -I laske.py).
Also enumerates every value combination of each template and reports the answer range and error-value collisions."""
import itertools, pathlib
from decimal import Decimal as D, ROUND_HALF_UP, getcontext
getcontext().prec = 40
HERE = pathlib.Path(__file__).resolve().parent

AR = {k: D(v) for k, v in {"H": "1.008", "C": "12.01", "N": "14.01", "O": "16.00", "Na": "22.99", "Mg": "24.31", "Al": "26.98",
                           "S": "32.06", "Cl": "35.45", "K": "39.10", "Ca": "40.08", "Fe": "55.85", "Cu": "63.55", "Ba": "137.3"}.items()}
NA = D("6.022e23")

def sn(x, n):
    """x rounded half up to n significant digits, as a Decimal that keeps its trailing zeros."""
    x = D(x); q = x.quantize(D(1).scaleb(x.adjusted() - n + 1), rounding=ROUND_HALF_UP)
    if q.adjusted() > x.adjusted(): q = x.quantize(D(1).scaleb(q.adjusted() - n + 1), rounding=ROUND_HALF_UP)
    return q

def f(x):
    """Finnish LaTeX number."""
    x = D(x) if not isinstance(x, str) else D(x)
    if x != 0 and (abs(x) >= D("1e6") or abs(x) < D("1e-3")):
        e = x.adjusted(); m = x.scaleb(-e)
        return f"{m:f}".replace(".", "{,}") + f"\\cdot 10^{{{e}}}"
    s = f"{x:f}"
    ip, _, fp = s.partition(".")
    if len(ip) >= 5: ip = f"{int(ip):,}".replace(",", "\\,")
    return ip + ("{,}" + fp if fp else "")

def q(x, u=""):
    u = {"": "", "%": "\\,\\%", "l": "\\,\\textsf{l}", "ml": "\\,\\textsf{ml}", "mol/l": "\\,\\text{mol/}\\textsf{l}"}.get(u, "\\,\\text{%s}" % u)
    return f"${f(x)}{u}$"
def n_(x): return f(x)
def rel(exact, shown): return "=" if D(exact) == D(shown) else "\\approx"

# ---- molar masses: own displayed formula with coefficients, never rounded -------------------------------------------
def mm(parts): return sum(AR[e] * c for e, c in parts)

def mm_tex(name, parts):
    """The displayed M formula: symbols with coefficients, substitution with coefficients and units, sum."""
    sym = " + ".join((f"{c} \\cdot " if c > 1 else "") + f"M(\\ce{{{e}}})" for e, c in parts)
    sub = " + ".join((f"{c} \\cdot " if c > 1 else "") + f"{f(AR[e])}\\,\\text{{g/mol}}" for e, c in parts)
    return (f"$$\\begin{{aligned}} M(\\ce{{{name}}}) &= {sym} \\\\ &= {sub} \\\\ &= {f(mm(parts))}\\,\\text{{g/mol}} \\end{{aligned}}$$")

COMP = {  # formula: [(element, count)]
    "H2O": [("H", 2), ("O", 1)], "CO2": [("C", 1), ("O", 2)], "NaCl": [("Na", 1), ("Cl", 1)], "NH3": [("N", 1), ("H", 3)],
    "CH4": [("C", 1), ("H", 4)], "C2H5OH": [("C", 2), ("H", 6), ("O", 1)], "C6H12O6": [("C", 6), ("H", 12), ("O", 6)],
    "C6H8O6": [("C", 6), ("H", 8), ("O", 6)], "NaHCO3": [("Na", 1), ("H", 1), ("C", 1), ("O", 3)],
    "KNO3": [("K", 1), ("N", 1), ("O", 3)], "MgCl2": [("Mg", 1), ("Cl", 2)], "CaCl2": [("Ca", 1), ("Cl", 2)],
    "Na2SO4": [("Na", 2), ("S", 1), ("O", 4)], "Mg(OH)2": [("Mg", 1), ("O", 2), ("H", 2)], "Ca(NO3)2": [("Ca", 1), ("N", 2), ("O", 6)], "Mg(NO3)2": [("Mg", 1), ("N", 2), ("O", 6)],
    "Al(NO3)3": [("Al", 1), ("N", 3), ("O", 9)], "Fe2(SO4)3": [("Fe", 2), ("S", 3), ("O", 12)],
    "Al(OH)3": [("Al", 1), ("O", 3), ("H", 3)], "(NH4)2SO4": [("N", 2), ("H", 8), ("S", 1), ("O", 4)],
    "Mg3(PO4)2": [], "K2CO3": [("K", 2), ("C", 1), ("O", 3)], "CaCO3": [("Ca", 1), ("C", 1), ("O", 3)],
    "C8H10N4O2": [("C", 8), ("H", 10), ("N", 4), ("O", 2)], "NaOH": [("Na", 1), ("O", 1), ("H", 1)],
    "Na2CO3": [("Na", 2), ("C", 1), ("O", 3)], "MgSO4": [("Mg", 1), ("S", 1), ("O", 4)], "BaCl2": [("Ba", 1), ("Cl", 2)],
    "CuSO4": [("Cu", 1), ("S", 1), ("O", 4)],
    "C12H22O11": [("C", 12), ("H", 22), ("O", 11)],
}
del COMP["Mg3(PO4)2"]
M = {k: mm(v) for k, v in COMP.items()}
def Mtex(k): return mm_tex(k, COMP[k])
PART = {"H2O": "vettä", "CO2": "hiilidioksidia", "NaCl": "natriumkloridia", "C6H12O6": "glukoosia", "CaCO3": "kalsiumkarbonaattia", "NaOH": "natriumhydroksidia",
        "KNO3": "kaliumnitraattia", "Fe": "rautaa", "Cu": "kuparia", "Na2CO3": "natriumkarbonaattia", "MgSO4": "magnesiumsulfaattia"}

out, report = [], []
def w(s=""): out.append(s)

def template(num, tid, title, goal, statement, ranges, answer, solution, errors, examples, note=""):
    w(f"## {num}. {title} (`{tid}`)\n")
    w(f"**Tavoite.** {goal}\n")
    w("**Tehtävä.**\n\n" + statement + "\n")
    w("**Muuttujat ja arvot.**\n\n" + ranges + "\n")
    w("**Vastaus.** " + answer + "\n")
    w("**Malliratkaisu (symbolit).**\n")
    for s in solution: w(f"- {s}")
    w("\n**Virhearvot ja palautteet.**\n\n| Virhe | Väärä arvo | Palaute |\n|---|---|---|")
    for e in errors: w("| " + " | ".join(e) + " |")
    for i, ex in enumerate(examples, 1):
        w(f"\n**Esimerkki {i}.**\n")
        for line in ex: w(line + "\n")
    if note: w(f"*Huomio:* {note}\n")

def check(label, combos, fn):
    """fn(*c) -> (answer, [error values]); reports the range and how many combinations have an error value within 5 % of the answer
    (or equal to it), which the generator drops."""
    lo = hi = None; bad = tot = 0
    for c in combos:
        a, errs = fn(*c); tot += 1
        lo = a if lo is None else min(lo, a); hi = a if hi is None else max(hi, a)
        if any(abs(e - a) <= D("0.05") * abs(a) for e in errs): bad += 1
    report.append(f"| {label} | {tot} | {float(lo):.4g} | {float(hi):.4g} | {bad} |")

def rng(lo, hi, step):
    x, hi, step = D(lo), D(hi), D(step)
    while x <= hi:
        yield x; x += step

# ====================================================================================================== 1 ytimen hiukkaset
ISO = [("\\ce{^{7}_{3}Li}", "litium", 3, 7), ("\\ce{^{19}_{9}F}", "fluori", 9, 19), ("\\ce{^{25}_{12}Mg}", "magnesium", 12, 25), ("\\ce{^{31}_{15}P}", "fosfori", 15, 31), ("\\ce{^{37}_{17}Cl}", "kloori", 17, 37),
       ("\\ce{^{40}_{18}Ar}", "argon", 18, 40), ("\\ce{^{41}_{19}K}", "kalium", 19, 41), ("\\ce{^{44}_{20}Ca}", "kalsium", 20, 44),
       ("\\ce{^{56}_{26}Fe}", "rauta", 26, 56), ("\\ce{^{63}_{29}Cu}", "kupari", 29, 63), ("\\ce{^{65}_{29}Cu}", "kupari", 29, 65),
       ("\\ce{^{79}_{35}Br}", "bromi", 35, 79), ("\\ce{^{127}_{53}I}", "jodi", 53, 127), ("\\ce{^{197}_{79}Au}", "kulta", 79, 197),
       ("\\ce{^{238}_{92}U}", "uraani", 92, 238)]
def ex_n(i):
    sym, name, Z, A = ISO[i]
    return [f"Atomin merkintä on ${sym}$ ({name}). Kuinka monta neutronia atomin ytimessä on?",
            f"Annettu: $Z = {Z}$, $A = {A}$. Kysytty: neutronien lukumäärä $N$.",
            f"$N = A - Z = {A} - {Z} = {A-Z}$. Vastaus: ytimessä on ${A-Z}$ neutronia."]
def ex_a(i):
    sym, name, Z, A = ISO[i]
    return [f"Erään {name}atomin ytimessä on ${Z}$ protonia ja ${A-Z}$ neutronia. Mikä on atomin massaluku?",
            f"$A = Z + N = {Z} + {A-Z} = {A}$. Vastaus: massaluku on ${A}$."]
template(1, "ke1-r-ydin", "Ytimen hiukkaset", "Opiskelija lukee atomin merkinnästä järjestysluvun ja massaluvun ja laskee niistä ytimen hiukkaset (luku *Atomin rakenne ja elektronikuorimalli*).",
 "- Variantti A: *Atomin merkintä on $\\ce{^{A}_{Z}X}$.* Kysymys: *Kuinka monta neutronia atomin ytimessä on?*\n- Variantti B: *Atomin ytimessä on $Z$ protonia ja $N$ neutronia.* Kysymys: *Mikä on atomin massaluku?*",
 "Todelliset isotoopit (vakiot $Z$ ja $A$ kontekstikohtaisesti): " + ", ".join(f"${s}$" for s, *_ in ISO) + ". Vastaukset ovat kokonaislukuja: A 4–146, B 7–238.",
 "Kokonaisluku, ei yksikköä, vain tarkka arvo kelpaa.",
 ["**Annettu ja kysytty.** Annettu: $Z$ ja $A$ (tai $Z$ ja $N$). Kysytty: $N$ (B: $A$).",
  "**Periaate.** Järjestysluku $Z$ on protonien lukumäärä. Massaluku $A$ on protonien ja neutronien yhteismäärä.",
  "**Kaava.** $N = A - Z$ (B: $A = Z + N$).",
  "**Muunnokset.** Ei muunnoksia.", "**Sijoitus.** Luvut kaavaan.", "**Vastaus.** Lukumäärät ovat tarkkoja.",
  "**Järkevyys.** Massaluku on vähintään yhtä suuri kuin järjestysluku."],
 [["A: massaluku vastattu", "$A$", "Vastasit massaluvun. Siinä ovat mukana myös protonit. Vähennä massaluvusta järjestysluku."],
  ["A: järjestysluku vastattu", "$Z$", "Vastasit protonien lukumäärän. Neutronit saat vähentämällä järjestysluvun massaluvusta."],
  ["B: erotus", "$|N - Z|$", "Massaluku on protonien ja neutronien summa, ei erotus."]],
 [ex_n(2), ex_n(8), ex_a(4)], "Isotooppi, jolla neutronit = protonit, on jätetty pois, jotta virhearvo erottuu vastauksesta. Nykyisissä tehtävissä käytettyjä Al-27, O-16 ja C-12/14 ei toisteta.")

# ====================================================================================================== 2 elektronikuoret
SH = {3: ("litium", "Li"), 4: ("beryllium", "Be"), 5: ("boori", "B"), 6: ("hiili", "C"), 7: ("typpi", "N"), 8: ("happi", "O"), 9: ("fluori", "F"), 10: ("neon", "Ne"),
      11: ("natrium", "Na"), 12: ("magnesium", "Mg"), 13: ("alumiini", "Al"), 14: ("pii", "Si"), 15: ("fosfori", "P"), 16: ("rikki", "S"), 17: ("kloori", "Cl"), 18: ("argon", "Ar"), 19: ("kalium", "K"), 20: ("kalsium", "Ca")}
GEN = {12: "Magnesiumin", 13: "Alumiinin", 15: "Fosforin", 17: "Kloorin", 19: "Kaliumin"}
def shells(Z):
    out, left = [], Z
    for cap in (2, 8, 8, 2):
        if left <= 0: break
        out.append(min(cap, left)); left -= out[-1]
    return out
def sh_ex(Z):
    name, s = SH[Z]; d = shells(Z); txt = ", ".join(f"{k} ${v}$" for k, v in zip("KLMN", d))
    return [f"{GEN[Z]} järjestysluku on ${Z}$. Kuinka monta ulkoelektronia neutraalilla {name}atomilla on?",
                f"Neutraalissa atomissa on ${Z}$ elektronia. Kuoret täyttyvät: {txt}. Ulkoelektroneja on uloimmalla kuorella: ${d[-1]}$."]
def sh_ex2(Z):
    name, s = SH[Z]; d = shells(Z); txt = ", ".join(f"{k} ${v}$" for k, v in zip("KLMN", d))
    return [f"{GEN[Z]} järjestysluku on ${Z}$. Kuinka monella elektronikuorella neutraalilla {name}atomilla on elektroneja?",
            f"Elektronit jakautuvat kuorille: {txt}. Kuoria, joilla on elektroneja, on ${len(d)}$, joten alkuaine on jaksossa ${len(d)}$."]
template(2, "ke1-r-elektronit", "Elektronien jakautuminen kuorille", "Opiskelija jakaa neutraalin atomin elektronit kuorille (Z = 3–20) ja lukee siitä ulkoelektronit ja jakson.",
 "*Alkuaineen järjestysluku on $Z$.* (Nimi annetaan.)\n- Variantti A: *Kuinka monta ulkoelektronia neutraalilla atomilla on?*\n- Variantti B: *Kuinka monella elektronikuorella neutraalilla atomilla on elektroneja?*",
 "$Z$ = 3–20 (vakiot $Z$, nimi ja kuorijako kontekstikohtaisesti). Pois vety, helium, beryllium ja alumiini (beryllium ja alumiini: ulkoelektroneja on yhtä monta kuin kuoria, joten virhearvo olisi sama kuin vastaus). Vastaus A 1–8, B 2–4.",
 "Kokonaisluku, ei yksikköä, vain tarkka arvo kelpaa.",
 ["**Annettu ja kysytty.** Annettu: $Z$. Kysytty: ulkoelektronit (kuorien lukumäärä).",
  "**Periaate.** Neutraalissa atomissa on $Z$ elektronia. Ne asettuvat kuorille, joilla niiden energia on pienin.",
  "**Kaava.** Ensin täyttyy K-kuori (enintään 2 elektronia), sitten L-kuori (enintään 8). M-kuorelle tulee enintään 8, ja kun $Z$ on 19 tai 20, loput menevät N-kuorelle.",
  "**Muunnokset.** Ei muunnoksia.", "**Sijoitus.** Kuorijako kirjoitetaan näkyviin, esimerkiksi $2, 8, 7$.",
  "**Vastaus.** Uloimman kuoren elektronit (tai kuorien lukumäärä).", "**Järkevyys.** Kuorien elektronien summa on $Z$."],
 [["A: koko elektronimäärä", "$Z$", "Vastasit kaikkien elektronien lukumäärän. Ulkoelektroneja ovat vain uloimman kuoren elektronit."],
  ["A: kuorien lukumäärä", "kuorien määrä", "Tämä on kuorien lukumäärä. Laske, montako elektronia uloimmalla kuorella on."],
  ["B: ulkoelektronit", "uloimman kuoren elektronit", "Tämä on uloimman kuoren elektronien lukumäärä. Nyt kysyttiin kuorien lukumäärää."]],
 [sh_ex(15), sh_ex(19), sh_ex2(12)], "")

# ====================================================================================================== 3-4 ionit
def ion_ex(gen, name, s, Z, ch):
    ne = Z - ch
    lab = (str(abs(ch)) if abs(ch) > 1 else "") + ("+" if ch > 0 else "-")
    return [f"{gen} järjestysluku on ${Z}$. {name.capitalize()}atomi muodostaa ionin $\\ce{{{s}^{{{lab}}}}}$. Kuinka monta elektronia ionissa on?",
            f"Ionin varausluku on $q = {('+' if ch>0 else '-')}{abs(ch)}$, joten atomi on {'luovuttanut' if ch>0 else 'vastaanottanut'} ${abs(ch)}$ {'elektronin' if abs(ch)==1 else 'elektronia'}. $N_\\text{{e}} = Z - q = {Z} - ({('+' if ch>0 else '-')}{abs(ch)}) = {ne}$."]
template(3, "ke1-r-ionin-elektronit", "Ionin elektronien lukumäärä", "Opiskelija laskee ionin elektronien lukumäärän järjestysluvusta ja varauksesta.",
 "*Alkuaineen järjestysluku on $Z$. Atomi muodostaa ionin X.* Kysymys: *Kuinka monta elektronia ionissa on?*",
 "Li, O, F, Na, Mg, Al, S, Cl, K, Fe, Cu, Zn (ionit $\\ce{Li+}$, $\\ce{O^2-}$, $\\ce{F-}$, $\\ce{Na+}$, $\\ce{Mg^2+}$, $\\ce{Al^3+}$, $\\ce{S^2-}$, $\\ce{Cl-}$, $\\ce{K+}$, $\\ce{Fe^2+}$, $\\ce{Fe^3+}$, $\\ce{Cu^2+}$, $\\ce{Zn^2+}$); vastaukset 2–28. $\\ce{Br-}$ ja $\\ce{Ba^2+}$ eivät ole mukana, koska järjestysluku on niissä 5 %:n sisällä vastauksesta.",
 "Kokonaisluku, ei yksikköä, vain tarkka arvo kelpaa.",
 ["**Annettu ja kysytty.** Annettu: $Z$ ja ionin varausluku $q$. Kysytty: elektronien lukumäärä $N_\\text{e}$.",
  "**Periaate.** Ioni syntyy, kun atomi luovuttaa tai vastaanottaa elektroneja. Neutraalissa atomissa on $Z$ elektronia.",
  "**Kaava.** $N_\\text{e} = Z - q$, missä $q$ on varausluku merkkeineen.",
  "**Muunnokset.** Ei muunnoksia.", "**Sijoitus.** Luvut kaavaan.", "**Vastaus.** Lukumäärä on tarkka.",
  "**Järkevyys.** Positiivisessa ionissa on vähemmän elektroneja kuin protoneja, negatiivisessa enemmän."],
 [["Varaus väärään suuntaan", "$Z + q$", "Muutit elektronien määrää väärään suuntaan. Positiivinen ioni on luovuttanut elektroneja, negatiivinen on vastaanottanut niitä."],
  ["Atomin elektronit", "$Z$", "Tämä on neutraalin atomin elektronien määrä. Ionissa niitä on varauksen verran vähemmän tai enemmän."]],
 [ion_ex("Magnesiumin", "magnesium", "Mg", 12, 2), ion_ex("Kloorin", "kloori", "Cl", 17, -1)])

template(4, "ke1-r-ionin-varaus", "Tyypillisen ionin varaus", "Opiskelija päättelee pääryhmän alkuaineen tyypillisen ionin ryhmän numerosta.",
 "*X kuuluu ryhmään $r$.* Kysymys: *Minkä ionin X-atomi tyypillisesti muodostaa?* Monivalinta: $\\ce{X+}$, $\\ce{X^2+}$, $\\ce{X^3+}$, $\\ce{X^-}$, $\\ce{X^2-}$.",
 "Ryhmät 1, 2, 13, 16 ja 17: Li, Na, K, Mg, Al, O, F, Cl (ei rikkiä eikä kalsiumia, koska ne ovat luvun tehtävässä tai esimerkissä).",
 "Monivalinta, yksi oikea.",
 ["**Annettu ja kysytty.** Annettu: alkuaineen ryhmä. Kysytty: ioni.",
  "**Periaate.** Pääryhmän atomi luovuttaa tai vastaanottaa usein elektroneja niin, että se saa lähimmän jalokaasun elektronirakenteen.",
  "**Kaava.** Ryhmän numerosta saadaan ulkoelektronit: ryhmissä 1 ja 2 sama luku, ryhmissä 13–17 luku miinus 10.",
  "**Muunnokset.** Ei muunnoksia.", "**Sijoitus.** Ulkoelektronit ja lähin jalokaasu.", "**Vastaus.** Ioni.",
  "**Järkevyys.** Metalli muodostaa positiivisen ionin, epämetalli negatiivisen."],
 [["Väärä merkki", "vastamerkkinen vaihtoehto", "Tarkista, luovuttaako vai vastaanottaako atomi elektroneja, kun se saa lähimmän jalokaasun rakenteen."],
  ["Väärä suuruus", "muu vaihtoehto", "Laske, montako elektronia atomin pitää luovuttaa tai vastaanottaa, jotta se saa lähimmän jalokaasun rakenteen."]],
 [["Fluori kuuluu ryhmään $17$. Minkä ionin fluoriatomi tyypillisesti muodostaa?",
   "Fluoriatomilla on $7$ ulkoelektronia. Kun se vastaanottaa yhden elektronin, se saa neonin elektronirakenteen. Vastaus: $\\ce{F^-}$."],
  ["Litium kuuluu ryhmään $1$. Minkä ionin litiumatomi tyypillisesti muodostaa?",
   "Litiumatomilla on $1$ ulkoelektroni. Kun se luovuttaa sen, se saa heliumin elektronirakenteen. Vastaus: $\\ce{Li+}$."]],
 "Negatiivista vastausta generaattori ei hyväksy, siksi varaus kysytään monivalintana.")

check("1A neutronit", [(Z, A) for _, _, Z, A in ISO], lambda Z, A: (D(A - Z), [D(A), D(Z)]))
check("1B massaluku", [(Z, A) for _, _, Z, A in ISO], lambda Z, A: (D(A), [D(abs(A - 2 * Z))]))
EL = [(Z,) for Z in SH if Z not in (4, 13)]
check("2A ulkoelektronit", EL, lambda Z: (D(shells(Z)[-1]), [D(Z), D(len(shells(Z)))]))
check("2B kuoret", EL, lambda Z: (D(len(shells(Z))), [D(shells(Z)[-1])]))
IONS = [(3, 1), (8, -2), (9, -1), (11, 1), (12, 2), (13, 3), (16, -2), (17, -1), (19, 1), (26, 2), (26, 3), (29, 2), (30, 2)]
check("3 ionin elektronit", IONS, lambda Z, c: (D(Z - c), [D(Z + c), D(Z)]))

# ====================================================================================================== 4 moolimassa
MOL = [("H2O", "vesi"), ("NH3", "ammoniakki"), ("CH4", "metaani"), ("C2H5OH", "etanoli"), ("C6H8O6", "askorbiinihappo"),
       ("NaHCO3", "natriumvetykarbonaatti"), ("KNO3", "kaliumnitraatti"), ("MgCl2", "magnesiumkloridi"), ("Na2SO4", "natriumsulfaatti"),
       ("C8H10N4O2", "kofeiini")]
MOLB = [("Ca(NO3)2", "kalsiumnitraatti"), ("Mg(NO3)2", "magnesiumnitraatti"), ("Al(NO3)3", "alumiininitraatti"), ("Fe2(SO4)3", "rauta(III)sulfaatti")]
template(5, "ke1-r-moolimassa", "Yhdisteen moolimassa", "Opiskelija laskee yhdisteen moolimassan kaavasta, myös sulkujen ja alaindeksien kanssa.",
 "*Laske yhdisteen X (nimi) moolimassa. Ilmoita vastaus yksikössä $\\text{g/mol}$.* (Aine nimetään, esimerkiksi ”Laske etanolin moolimassa”.)\n- Variantti A: kaavassa ei ole sulkuja. Variantti B: kaavassa on sulut.",
 "A: " + ", ".join(f"$\\ce{{{k}}}$" for k, _ in MOL) + ". B: " + ", ".join(f"$\\ce{{{k}}}$" for k, _ in MOLB) + ".\n\nAtomimassat (g/mol): " + ", ".join(f"{e} {f(v)}".replace("{,}", ",") for e, v in AR.items() if e != "Ba") + ". N, Mg ja K verrataan taulukkokirjaan (MAOL), ks. README.",
 "Moolimassa g/mol, pyöristämätön summa. Sama tarkistussääntö kuin luvun ke1-7 tehtävässä: $\\pm 2\\,\\%$ (ks. README, kohta 4).",
 ["**Annettu ja kysytty.** Annettu: aineen kaava. Kysytty: $M$.", "**Periaate.** Moolimassa on kaavan atomien moolimassojen summa.",
  "**Kaava.** $M = \\sum (\\text{atomien lukumäärä}) \\cdot M(\\text{alkuaine})$ (näytetään aineen omana kaavana).", "**Muunnokset.** Ei muunnoksia.",
  "**Sijoitus.** Aineen moolimassan kaava kertoimineen, sijoitus yksiköineen ja tulos omana kaavanaan (ks. esimerkit).",
  "**Vastaus.** Moolimassaa ei pyöristetä.", "**Järkevyys.** Moolimassa on suurempi kuin yhdenkään yksittäisen alkuaineen moolimassa kaavassa."],
 [["Alaindeksit unohtuivat", "jokainen alkuaine kerran", "Laskit jokaisen alkuaineen vain kerran. Alaindeksi kertoo, montako kyseistä atomia kaavassa on."],
  ["B: sulkujen kerroin vain ensimmäiseen", "kerroin vain sulkujen ensimmäiseen atomiin", "Sulkujen jälkeinen alaindeksi koskee kaikkia sulkujen sisällä olevia atomeja."]],
 [["Laske etanolin $\\ce{C2H5OH}$ moolimassa. Ilmoita vastaus yksikössä $\\text{g/mol}$.", mm_tex("C2H5OH", [("C", 2), ("H", 6), ("O", 1)]), "Vetyatomeja on $5 + 1 = 6$."],
  ["Laske kalsiumnitraatin $\\ce{Ca(NO3)2}$ moolimassa. Ilmoita vastaus yksikössä $\\text{g/mol}$.", Mtex("Ca(NO3)2"), "Sulkujen sisällä on yksi $\\ce{N}$ ja kolme $\\ce{O}$, ja niitä on kahdesti."]])

check("5A M", [(k,) for k, _ in MOL], lambda k: (M[k], [mm([(e, 1) for e, _ in COMP[k]])]))
FIRST = {"Ca(NO3)2": [("Ca", 1), ("N", 2), ("O", 3)], "Mg(NO3)2": [("Mg", 1), ("N", 2), ("O", 3)], "Al(NO3)3": [("Al", 1), ("N", 3), ("O", 3)], "Fe2(SO4)3": [("Fe", 2), ("S", 3), ("O", 4)]}
check("5B M (sulut)", [(k,) for k, _ in MOLB], lambda k: (M[k], [mm(FIRST[k]), mm([(e, 1) for e, _ in COMP[k]])]))

# ====================================================================================================== 5 ainemäärä massasta
NM = ["H2O", "CO2", "NaCl", "C6H12O6", "CaCO3", "NaOH"]
def nm_ex(k, m):
    m = D(m); n = m / M[k]; a = sn(n, 3)
    return [f"Näytteessä on {q(m,'g')} {PART[k]} $\\ce{{{k}}}$. Kuinka suuri on sen ainemäärä? Ilmoita vastaus mooleina.", f"Annettu: $m(\\ce{{{k}}}) = {f(m)}\\,\\text{{g}}$. Kysytty: $n(\\ce{{{k}}})$.", Mtex(k),
            f"$n(\\ce{{{k}}}) = \\dfrac{{m(\\ce{{{k}}})}}{{M(\\ce{{{k}}})}} = \\dfrac{{{f(m)}\\,\\text{{g}}}}{{{f(M[k])}\\,\\text{{g/mol}}}} \\approx {f(a)}\\,\\text{{mol}}$"]
def mn_ex(k, n):
    n = D(n); a = sn(n * M[k], 3)
    return [f"Tarvitset {q(n,'mol')} {PART[k]} $\\ce{{{k}}}$. Mikä on tarvittavan aineen massa? Ilmoita vastaus grammoina.", Mtex(k),
            f"$m(\\ce{{{k}}}) = n(\\ce{{{k}}}) \\cdot M(\\ce{{{k}}}) = {f(n)}\\,\\text{{mol}} \\cdot {f(M[k])}\\,\\text{{g/mol}} \\approx {f(a)}\\,\\text{{g}}$"]
check("6A n = m/M", [(k, m) for k, m in itertools.product(NM, rng("2.00", "99.0", "0.70")) if not D("0.95") * M[k] <= m <= D("1.05") * M[k]], lambda k, m: (m / M[k], [m * M[k], M[k] / m]))
check("6B m = nM", [(k, n) for k, n in itertools.product(NM, rng("0.100", "2.50", "0.017")) if not D("0.95") <= n <= D("1.05")], lambda k, n: (n * M[k], [n / M[k], M[k] / n]))
template(6, "ke1-r-ainemaara", "Massa ja ainemäärä", "Opiskelija muuntaa massan ainemääräksi ja ainemäärän massaksi (luku *Ainemäärä ja moolimassa*).",
 "- Variantti A: *Näytteessä on $m$ g ainetta X.* Kysymys: *Kuinka suuri on X:n ainemäärä? Ilmoita vastaus mooleina.* (X nimetään.)\n- Variantti B: *Tarvitset $n$ mol ainetta X.* Kysymys: *Mikä on tarvittavan aineen massa? Ilmoita vastaus grammoina.*",
 "X: " + ", ".join(f"$\\ce{{{k}}}$" for k in NM) + ". A: $m$ = 2,00–99,0 g (3 mn), pois massat, jotka ovat 5 %:n sisällä aineen moolimassan lukuarvosta $M$ ($0{,}95M \\le m \\le 1{,}05M$). B: $n$ = 0,100–2,50 mol (3 mn), pois $0{,}95 \\le n \\le 1{,}05$.",
 "Yksikkö mol (A) tai g (B), 3 merkitsevää numeroa, toleranssi $\\pm 2\\,\\%$.",
 ["**Annettu ja kysytty.** Annettu: $m$ (B: $n$). Kysytty: $n$ (B: $m$).", "**Periaate.** Moolimassa kertoo yhden moolin massan.", "**Kaava.** $n = \\dfrac{m}{M}$, josta $m = nM$.",
  "**Moolimassa.** Aineen moolimassan kaava omana kaavanaan.", "**Sijoitus.** Suureyhtälö, sitten luvut yksiköineen.", "**Vastaus.** 3 mn lähtöarvon mukaan.",
  "**Järkevyys.** A: kun massa grammoina on pienempi kuin moolimassan lukuarvo, ainemäärä on alle $1\\,\\text{mol}$. B: kun ainemäärä on alle $1\\,\\text{mol}$, massan lukuarvo on pienempi kuin moolimassan."],
 [["A: kertolasku", "$m \\cdot M$", "Kerroit massan moolimassalla. Ainemäärä saadaan jakamalla massa moolimassalla."],
  ["A: käännetty jako", "$M / m$", "Jaoit moolimassan massalla. Jaa massa moolimassalla."],
  ["B: jakolasku", "$n / M$", "Jaoit ainemäärän moolimassalla. Massa saadaan kertomalla ainemäärä moolimassalla."]],
 [nm_ex("CO2", "11.5"), nm_ex("C6H12O6", "45.0"), mn_ex("CaCO3", "0.350"), mn_ex("NaOH", "0.125")])

# ====================================================================================================== 6 hiukkasmäärä
PS = [("H2O", "molekyyliä", "vesi"), ("CO2", "molekyyliä", "hiilidioksidi"), ("NH3", "molekyyliä", "ammoniakki"), ("Fe", "atomia", "rauta"), ("Cu", "atomia", "kupari")]
def np_ex(k, unit, n):
    n = D(n); a = sn(n * NA, 3)
    return [f"Näytteessä on {q(n,'mol')} {PART[k]} $\\ce{{{k}}}$. Kuinka monta {unit} siinä on? Kirjoita kymmenpotenssi e-kirjaimella: esimerkiksi $4{{,}}50\\cdot 10^{{20}}$ kirjoitetaan 4,50e20.",
            f"$N(\\ce{{{k}}}) = n(\\ce{{{k}}}) \\cdot N_\\text{{A}} = {f(n)}\\,\\text{{mol}} \\cdot 6{{,}}022\\cdot 10^{{23}}\\,\\text{{1/mol}} \\approx {f(a)}$"]
PART_N = {"CO2": "hiilidioksidimolekyyliä", "Cu": "kupariatomia"}
PART_Q = {"CO2": "hiilidioksidia", "Cu": "kuparia"}
def pn_ex(k, unit, mant, e):
    N = D(mant).scaleb(e); a = sn(N / NA, 3)
    return [f"Näytteessä on ${f(N)}$ {PART_N[k]}. Kuinka monta moolia {PART_Q[k]} näytteessä on?",
            f"$n(\\ce{{{k}}}) = \\dfrac{{N(\\ce{{{k}}})}}{{N_\\text{{A}}}} = \\dfrac{{{f(N)}}}{{6{{,}}022\\cdot 10^{{23}}\\,\\text{{1/mol}}}} \\approx {f(a)}\\,\\text{{mol}}$"]
check("7A N = n·N_A", [(n,) for n in rng("0.100", "9.50", "0.037") if not D("0.95") <= n <= D("1.05")], lambda n: (n * NA, [n / NA, NA / n]))
check("7B n = N/N_A", [(m,) for m in rng("1.00", "60.0", "0.41") if not D("5.72") <= m <= D("6.33")], lambda m: (m.scaleb(23) / NA, [m.scaleb(23) * NA, NA / m.scaleb(23)]))
template(7, "ke1-r-hiukkaset", "Ainemäärä ja hiukkasten lukumäärä", "Opiskelija muuntaa ainemäärän hiukkasten lukumääräksi ja hiukkasten lukumäärän ainemääräksi Avogadron vakiolla.",
 "- Variantti A: *Näytteessä on $n$ mol ainetta X.* Kysymys: *Kuinka monta molekyyliä (atomia) siinä on?*\n- Variantti B: *Näytteessä on $N$ molekyyliä (atomia) ainetta X.* Kysymys: *Kuinka monta moolia ainetta X näytteessä on?*",
 "X: " + ", ".join(f"$\\ce{{{k}}}$" for k, *_ in PS) + ". A: $n$ = 0,100–9,50 mol. B: $N$ = $1{,}00\\cdot10^{23}$ – $6{,}00\\cdot10^{24}$. Pois $0{,}95 \\le n \\le 1{,}05$ (A) ja $5{,}72\\cdot10^{23} \\le N \\le 6{,}33\\cdot10^{23}$ (B).",
 "A: lukumäärä, 3 mn, $\\pm 2\\,\\%$ (kymmenpotenssimuoto). Variantin A tehtävän loppuun tulee aina: ”Kirjoita kymmenpotenssi e-kirjaimella: esimerkiksi $4{,}50\\cdot 10^{20}$ kirjoitetaan 4,50e20.” Puhelimen numeronäppäimistöllä e-kirjainta ei saa, joten yhteiseen muutokseen kuuluu tavallinen näppäimistö tälle kentälle (README, kohta 2). B: mol, 3 mn, $\\pm 2\\,\\%$.",
 ["**Annettu ja kysytty.** Annettu: $n$ (B: $N$). Kysytty: $N$ (B: $n$).", "**Periaate.** Ainemäärä kertoo, montako kertaa Avogadron vakion verran hiukkasia on.", "**Kaava.** $n = \\dfrac{N}{N_\\text{A}}$, josta $N = n N_\\text{A}$.",
  "**Muunnokset.** Ei muunnoksia.", "**Sijoitus.** $N_\\text{A} = 6{,}022\\cdot10^{23}\\,\\text{1/mol}$.", "**Vastaus.** 3 mn.", "**Järkevyys.** Alle yhden moolin näytteessä on alle $6{,}022\\cdot10^{23}$ hiukkasta."],
 [["A: jako", "$n / N_\\text{A}$", "Jaoit ainemäärän Avogadron vakiolla. Hiukkasten lukumäärä saadaan kertomalla."],
  ["B: kertolasku", "$N \\cdot N_\\text{A}$", "Kerroit lukumäärän Avogadron vakiolla. Ainemäärä saadaan jakamalla lukumäärä Avogadron vakiolla."]],
 [np_ex("H2O", "molekyyliä", "0.450"), np_ex("Fe", "atomia", "2.50"), pn_ex("CO2", "molekyyliä", "3.50", 23), pn_ex("Cu", "atomia", "1.80", 23)])

# ====================================================================================================== 7 kidevesi
HY = [("Na2CO3", 10), ("MgSO4", 7), ("CaCl2", 2), ("BaCl2", 2)]
def hy(k, n): return f"{k}.{n}H2O"
def Mh(k, n): return M[k] + n * M["H2O"]
def hy_tex(k, n):
    name = hy(k, n)
    return (Mtex(k) + "\n\n" + Mtex("H2O") + "\n\n" +
            f"$$\\begin{{aligned}} M(\\ce{{{name}}}) &= M(\\ce{{{k}}}) + {n} \\cdot M(\\ce{{H2O}}) \\\\ &= {f(M[k])}\\,\\text{{g/mol}} + {n} \\cdot {f(M['H2O'])}\\,\\text{{g/mol}} \\\\ &= {f(Mh(k, n))}\\,\\text{{g/mol}} \\end{{aligned}}$$")
def kw_ex(k, n, m):
    m = D(m); nh = m / Mh(k, n); nw = n * nh; a = sn(nw, 3); name = hy(k, n)
    return [f"Näytteessä on {q(m,'g')} kidevettä sisältävää {PART[k]} $\\ce{{{name}}}$. Kuinka suuri on kideveden ainemäärä? Ilmoita vastaus mooleina.", hy_tex(k, n),
            f"$n(\\ce{{{name}}}) = \\dfrac{{m(\\ce{{{name}}})}}{{M(\\ce{{{name}}})}} = \\dfrac{{{f(m)}\\,\\text{{g}}}}{{{f(Mh(k,n))}\\,\\text{{g/mol}}}} \\approx {f(sn(nh,4))}\\,\\text{{mol}}$",
            f"$n(\\ce{{H2O}}) = x \\cdot n(\\ce{{{name}}}) = {n} \\cdot {f(sn(nh,4))}\\,\\text{{mol}} \\approx {f(a)}\\,\\text{{mol}}$"]
def kw_ex2(k, n, m):
    m = D(m); nw = n * m / Mh(k, n); mw = nw * M["H2O"]; a = sn(mw, 3); name = hy(k, n)
    return [f"Näytteessä on {q(m,'g')} kidevettä sisältävää {PART[k]} $\\ce{{{name}}}$. Kuinka suuri on kideveden massa? Ilmoita vastaus grammoina.", hy_tex(k, n),
            f"$n(\\ce{{{name}}}) = \\dfrac{{m(\\ce{{{name}}})}}{{M(\\ce{{{name}}})}} = \\dfrac{{{f(m)}\\,\\text{{g}}}}{{{f(Mh(k,n))}\\,\\text{{g/mol}}}} \\approx {f(sn(m / Mh(k,n), 4))}\\,\\text{{mol}}$",
            f"$m(\\ce{{H2O}}) = x \\cdot n(\\ce{{{name}}}) \\cdot M(\\ce{{H2O}}) = {n} \\cdot {f(sn(m / Mh(k,n), 4))}\\,\\text{{mol}} \\cdot {f(M['H2O'])}\\,\\text{{g/mol}} \\approx {f(a)}\\,\\text{{g}}$"]
check("8A n(H2O)", itertools.product(HY, rng("2.00", "40.0", "0.35")), lambda h, m: (h[1] * m / Mh(*h), [m / Mh(*h), m / M["H2O"]]))
check("8B m(H2O)", itertools.product(HY, rng("2.00", "40.0", "0.35")), lambda h, m: (h[1] * m / Mh(*h) * M["H2O"], [m / Mh(*h) * M["H2O"], h[1] * m / M[h[0]] * M["H2O"]]))
template(8, "ke1-r-kidevesi", "Kidevesi", "Opiskelija lukee kaavasta kidevesimolekyylien määrän, ottaa kideveden mukaan moolimassaan ja laskee näytteen kideveden ainemäärän tai massan.",
 "*Näytteessä on $m$ g kidevettä sisältävää ainetta $\\ce{X.xH2O}$.*\n- Variantti A: *Kuinka suuri on kideveden ainemäärä? Ilmoita vastaus mooleina.*\n- Variantti B: *Kuinka suuri on kideveden massa? Ilmoita vastaus grammoina.*",
 "Aine: " + ", ".join(f"$\\ce{{{hy(k,n)}}}$" for k, n in HY) + ". $m$ = 2,00–40,0 g (3 mn). Ba:n ja Mg:n atomimassat (137,3 ja 24,31) verrataan taulukkokirjaan (MAOL).",
 "A: mol, B: g; 3 mn, $\\pm 2\\,\\%$.",
 ["**Annettu ja kysytty.** Annettu: $m$ ja kaava. Kysytty: $n(\\ce{H2O})$ (B: $m(\\ce{H2O})$).", "**Periaate.** Yhdessä moolissa ainetta $\\ce{X.xH2O}$ on $x$ moolia vettä.",
  "**Kaava.** A: $n(\\ce{H2O}) = x \\cdot \\dfrac{m}{M}$. B: $m(\\ce{H2O}) = x \\cdot \\dfrac{m}{M} \\cdot M(\\ce{H2O})$, missä $M$ on kidevettä sisältävän aineen moolimassa.", "**Moolimassat.** Suolan, veden ja kidevettä sisältävän aineen moolimassat omina kaavoinaan.",
  "**Sijoitus.** Suureyhtälö, sitten luvut yksiköineen.", "**Vastaus.** 3 mn.", "**Järkevyys.** Kideveden massa on pienempi kuin näytteen massa."],
 [["A: veden määrä unohtui", "$m / M(\\text{hydraatti})$", "Tämä on kidevettä sisältävän aineen ainemäärä. Yhtä moolia kohti kidevettä sisältävää ainetta on useampi mooli vettä."],
  ["A: koko massa vetenä", "$m / M(\\ce{H2O})$", "Laskit niin kuin koko näyte olisi vettä. Laske ensin aineen ainemäärä kidevettä sisältävän aineen moolimassalla."],
  ["B: veden määrä unohtui", "$m / M(\\text{hydraatti}) \\cdot M(\\ce{H2O})$", "Yhtä kaavayksikköä kohti vesimolekyylejä on useampi. Kerro ainemäärä niiden lukumäärällä."],
  ["B: kidevesi pois moolimassasta", "$x \\cdot m / M(\\text{suola}) \\cdot M(\\ce{H2O})$", "Kidevesi kuuluu aineen moolimassaan."]],
 [kw_ex("Na2CO3", 10, "7.50"), kw_ex2("MgSO4", 7, "18.5")])

# ====================================================================================================== 8 massaprosentti
def mp_ex(ms, mw, subst, name):
    ms, mw = D(ms), D(mw); w_ = ms / (ms + mw) * 100; a = sn(w_, 2)
    return [f"Liuos valmistetaan liuottamalla {q(ms,'g')} {name} veteen. Vettä on {q(mw,'g')}. Mikä on liuoksen massaprosentti? Ilmoita vastaus prosentteina.",
            f"$\\text{{massaprosentti}}(\\ce{{{subst}}}) = \\dfrac{{m(\\ce{{{subst}}})}}{{m(\\text{{liuos}})}} \\cdot 100\\,\\% = \\dfrac{{{f(ms)}\\,\\text{{g}}}}{{{f(ms)}\\,\\text{{g}} + {f(mw)}\\,\\text{{g}}}} \\cdot 100\\,\\% {rel(w_, a)} {f(a)}\\,\\%$"]
def mm_p_ex(ml, p, subst, name, part):
    ml, p = D(ml), D(p); a = sn(ml * p / 100, 2)
    return [f"Liuosta on {q(ml,'g')}, ja {name} massaprosentti on {q(p,'%')}. Kuinka monta grammaa {part} liuoksessa on?",
            f"$m(\\ce{{{subst}}}) = \\dfrac{{\\text{{massaprosentti}}(\\ce{{{subst}}}) \\cdot m(\\text{{liuos}})}}{{100\\,\\%}} = \\dfrac{{{f(p)}\\,\\% \\cdot {f(ml)}\\,\\text{{g}}}}{{100\\,\\%}} {rel(ml * p / 100, a)} {f(a)}\\,\\text{{g}}$"]
check("9A w", [(a, b) for a, b in itertools.product(rng("7.0", "60", "1.3"), rng("105", "450", "13")) if D("0.06") * b <= a <= D("0.25") * b], lambda s, w_: (s / (s + w_) * 100, [s / w_ * 100, s / (w_ - s) * 100 if w_ > s else D(0)]))
check("9B m", itertools.product(rng("120", "880", "17"), [p for p in rng("1.5", "20", "0.1") if p <= D("9.4") or p >= 11]), lambda l, p: (l * p / 100, [l * p, l / p]))
template(9, "ke1-r-massaprosentti", "Massaprosentti", "Opiskelija laskee liuoksen massaprosentin ja liuenneen aineen massan (luku *Pitoisuus*).",
 "- Variantti A: *Liuos valmistetaan liuottamalla $m_\\text{a}$ g ainetta (ruokasuola / sokeri / glukoosi) veteen. Vettä on $m_\\text{v}$ g.* Kysymys: *Mikä on liuoksen massaprosentti? Ilmoita vastaus prosentteina.*\n- Variantti B: *Liuosta on $m$ g, ja aineen X massaprosentti on $p$ %.* Kysymys: *Kuinka monta grammaa ainetta liuoksessa on?*",
 "A: $m_\\text{a}$ = 7,0–60 g (2 mn), $m_\\text{v}$ = 105–450 g (3 mn), rajoite $0{,}06\\,m_\\text{v} \\le m_\\text{a} \\le 0{,}25\\,m_\\text{v}$ (massaprosentti enintään 20, joten myös ruokasuola liukenee, ja virhearvo erottuu). B: $m$ = 120–880 g (3 mn), massaprosentti 1,5–9,4 % tai 11–20 % (2 mn).",
 "A: %, B: g; 2 mn, $\\pm 2\\,\\%$.",
 ["**Annettu ja kysytty.** Annettu: A: $m(\\text{aine})$ ja $m(\\text{vesi})$; B: $m(\\text{liuos})$ ja massaprosentti. Kysytty: A: massaprosentti; B: $m(\\text{aine})$.", "**Periaate.** Massaprosentti kertoo, kuinka suuri osa liuoksen massasta on liuennutta ainetta.",
  "**Kaava.** massaprosentti = $\\dfrac{m(\\text{aine})}{m(\\text{liuos})}\\cdot100\\,\\%$.", "**Muunnokset.** $m(\\text{liuos}) = m(\\text{aine}) + m(\\text{vesi})$.",
  "**Sijoitus.** Suureyhtälö, sitten luvut.", "**Vastaus.** 2 mn.", "**Järkevyys.** Massaprosentti on alle $100\\,\\%$."],
 [["A: jakaja väärä", "$m_\\text{a}/m_\\text{v}\\cdot100\\,\\%$", "Jaoit veden massalla. Nimittäjässä on koko liuoksen massa, johon kuuluu myös liuennut aine."],
  ["B: prosentti ilman jakoa 100:lla", "$p \\cdot m$", "Prosenttiluku on jaettava sadalla."],
  ["B: käännetty jako", "$m/p$", "Aineen massa on prosenttiosuus liuoksen massasta. Kerro, älä jaa."]],
 [mp_ex("14", "186", "NaCl", "ruokasuolaa"), mp_ex("34", "166", "C12H22O11", "sokeria"), mm_p_ex("450", "3.5", "NaCl", "ruokasuolan", "ruokasuolaa"), mm_p_ex("250", "12", "C6H12O6", "glukoosin", "glukoosia")], "Tehtävien ke1-8-L1-01/02 luvut eivät esiinny esimerkeissä. Generaattorin arvot arvotaan; yksittäinen rivi voi osua luvun tehtävän lukuihin, mikä on hyväksyttävää.")

# ====================================================================================================== 10 konsentraatio
PART_G = {"NaCl": "natriumkloridin", "C6H12O6": "glukoosin", "NaOH": "natriumhydroksidin", "KNO3": "kaliumnitraatin"}
def c_ex(k, n, Vml):
    n, V = D(n), D(Vml).scaleb(-3); c = n / V; a = sn(c, 3)
    return [f"Liuoksessa on {q(n,'mol')} {PART[k]} $\\ce{{{k}}}$, ja liuosta on {q(D(Vml),'ml')}. Mikä on {PART_G[k]} konsentraatio? Ilmoita vastaus yksikössä mol/l.",
            f"$V = {f(D(Vml))}\\,\\textsf{{ml}} = {f(V)}\\,\\textsf{{l}}$",
            f"$c(\\ce{{{k}}}) = \\dfrac{{n(\\ce{{{k}}})}}{{V}} = \\dfrac{{{f(n)}\\,\\text{{mol}}}}{{{f(V)}\\,\\textsf{{l}}}} {rel(c, a)} {f(a)}\\,\\text{{mol/}}\\textsf{{l}}$"]
def cm_ex(k, m, Vl):
    m, V = D(m), D(Vl); n = m / M[k]; c = n / V; a = sn(c, 3)
    return [f"Veteen on liuotettu {q(m,'g')} {PART[k]} $\\ce{{{k}}}$, ja liuosta on {q(V,'l')}. Mikä on {PART_G[k]} konsentraatio? Ilmoita vastaus yksikössä mol/l.", Mtex(k),
            f"$c(\\ce{{{k}}}) = \\dfrac{{n(\\ce{{{k}}})}}{{V}} = \\dfrac{{m(\\ce{{{k}}})}}{{M(\\ce{{{k}}}) \\cdot V}} = \\dfrac{{{f(m)}\\,\\text{{g}}}}{{{f(M[k])}\\,\\text{{g/mol}} \\cdot {f(V)}\\,\\textsf{{l}}}} \\approx {f(a)}\\,\\text{{mol/}}\\textsf{{l}}$"]
check("10A c (ml)", itertools.product(rng("0.0100", "0.200", "0.0023"), rng("105", "895", "10")), lambda n, V: (n / (V / 1000), [n / V, n * V / 1000]))
check("10B c (g)", itertools.product(["NaCl", "C6H12O6", "NaOH", "KNO3"], rng("2.00", "45.0", "0.40"), rng("0.250", "2.00", "0.05")), lambda k, m, V: (m / M[k] / V, [m / V, m * M[k] / V]))
template(10, "ke1-r-konsentraatio", "Konsentraatio", "Opiskelija laskee konsentraation ainemäärästä tai massasta ja muuntaa millilitrat litroiksi.",
 "- Variantti A: *Liuosta on $V$ ml, ja siinä on $n$ mol ainetta X.* Kysymys: *Mikä on X:n konsentraatio? Ilmoita vastaus yksikössä mol/l.* (X nimetään.)\n- Variantti B: *Veteen on liuotettu $m$ g ainetta X, ja liuosta on $V$ l.* Sama kysymys.",
 "A: X = NaCl, glukoosi, NaOH, KNO$_3$; $n$ = 0,0100–0,200 mol (enintään noin 1,9 mol/l, joten kaikki aineet liukenevat), $V$ = 105–895 ml (3 mn). B: $m$ = 2,00–45,0 g, $V$ = 0,250–2,00 l (3 mn).",
 "mol/l, 3 mn, $\\pm 2\\,\\%$.",
 ["**Annettu ja kysytty.** Annettu: $n$ (B: $m$) ja $V$. Kysytty: $c$.", "**Periaate.** Konsentraatio kertoo, montako moolia liuennutta ainetta on litrassa liuosta.",
  "**Kaava.** $c = \\dfrac{n}{V}$, ja B:ssä $n = \\dfrac{m}{M}$.", "**Muunnokset.** $1\\,\\textsf{l} = 1000\\,\\textsf{ml}$. B:ssä moolimassa omana kaavanaan.",
  "**Sijoitus.** Suureyhtälö, sitten luvut.", "**Vastaus.** Lähtöarvojen tarkkuus.", "**Järkevyys.** Jos liuosta on alle litra, konsentraation lukuarvo on suurempi kuin ainemäärän."],
 [["A: millilitrat muuntamatta", "$n/V_\\text{ml}$", "Muunna millilitrat litroiksi ennen jakamista."],
  ["A: kertolasku", "$n V$", "Kerroit ainemäärän tilavuudella. Konsentraatio saadaan jakamalla ainemäärä tilavuudella."],
  ["B: moolimassa unohtui", "$m/V$", "Tämä on massa litraa kohti. Muunna massa ensin ainemääräksi."]],
 [c_ex("NaCl", "0.120", "300"), c_ex("C6H12O6", "0.0450", "150"), cm_ex("NaOH", "8.00", "0.500"), cm_ex("KNO3", "12.5", "0.750")],
 "Tilavuudet valitaan niin, ettei tuloksesta tule harhauttavaa monitulkintaista lukua.")

# ====================================================================================================== 11 liuoksen valmistus: punnittava massa

def pm_ex(k, c, V_ml):
    c, V = D(c), D(V_ml).scaleb(-3); n = c * V; m = n * M[k]; a = sn(m, 3)
    return [f"Liuosta valmistetaan {q(D(V_ml),'ml')}, ja {PART_G[k]} $\\ce{{{k}}}$ konsentraation pitää olla {q(c,'mol/l')}. Laske, kuinka monta grammaa {PART[k]} tarvitaan.", Mtex(k),
            f"$V = {f(V)}\\,\\textsf{{l}}$",
            f"$m(\\ce{{{k}}}) = n(\\ce{{{k}}}) \\cdot M(\\ce{{{k}}}) = c(\\ce{{{k}}}) \\cdot V \\cdot M(\\ce{{{k}}}) = {f(c)}\\,\\text{{mol/}}\\textsf{{l}} \\cdot {f(V)}\\,\\textsf{{l}} \\cdot {f(M[k])}\\,\\text{{g/mol}} \\approx {f(a)}\\,\\text{{g}}$"]
check("11 m = cVM", itertools.product(["NaCl", "C6H12O6", "NaOH", "KNO3"], rng("0.100", "1.50", "0.035"), rng("105", "895", "10")), lambda k, c, V: (c * V / 1000 * M[k], [c * V * M[k], c * V / 1000]))
template(11, "ke1-r-punnitus", "Liuokseen tarvittava massa", "Opiskelija laskee, paljonko ainetta tarvitaan, kun tiedetään konsentraatio ja tilavuus.",
 "*Liuosta valmistetaan $V$ ml, ja aineen X konsentraation pitää olla $c$ mol/l.* Kysymys: *Laske, kuinka monta grammaa ainetta X tarvitaan.* (X nimetään.)",
 "X = NaCl, glukoosi, NaOH, KNO$_3$; $c$ = 0,100–1,50 mol/l, $V$ = 105–895 ml (3 mn).",
 "g, 3 mn, $\\pm 2\\,\\%$.",
 ["**Annettu ja kysytty.** Annettu: $V$ ja $c$. Kysytty: $m$.", "**Periaate.** Konsentraatiosta ja tilavuudesta saadaan ainemäärä, ainemäärästä massa.", "**Kaava.** $m = cVM$.",
  "**Muunnokset.** Millilitrat litroiksi, moolimassa omana kaavanaan.", "**Sijoitus.** Suureyhtälö, sitten luvut.", "**Vastaus.** 3 mn.", "**Järkevyys.** Litraan liuosta tarvittaisiin $cM$ grammaa. Liuosta on alle litra, joten massan pitää olla tätä pienempi."],
 [["Millilitrat muuntamatta", "$c V_\\text{ml} M$", "Muunna millilitrat litroiksi."], ["Moolimassa unohtui", "$cV$", "Tämä on ainemäärä. Kerro se moolimassalla, niin saat massan."]],
 [pm_ex("NaCl", "0.150", "250"), pm_ex("C6H12O6", "0.200", "500")])

# ====================================================================================================== 12 Rf
def rf_ex(s, l):
    s, l = D(s), D(l); a = sn(s / l, 2)
    return [f"Täplän keskikohta on kulkenut lähtöviivalta {q(s,'cm')} ja liuotinrintama {q(l,'cm')}. Mikä on täplän $R_\\text{{f}}$-arvo? Ilmoita vastaus lukuna ilman yksikköä.",
            f"$R_\\text{{f}} = \\dfrac{{s_\\text{{aine}}}}{{s_\\text{{liuotin}}}} = \\dfrac{{{f(s)}\\,\\text{{cm}}}}{{{f(l)}\\,\\text{{cm}}}} \\approx {f(a)}$"]
def rf_ex2(r, l):
    r, l = D(r), D(l); a = sn(r * l, 2)
    return [f"Aineen $R_\\text{{f}}$-arvo on ${f(r)}$, ja liuotinrintama on kulkenut lähtöviivalta {q(l,'cm')}. Kuinka kauas lähtöviivalta aine on kulkenut? Ilmoita vastaus senttimetreinä.",
            f"$s_\\text{{aine}} = R_\\text{{f}} \\cdot s_\\text{{liuotin}} = {f(r)} \\cdot {f(l)}\\,\\text{{cm}} \\approx {f(a)}\\,\\text{{cm}}$"]
check("12A Rf", [(s, l) for s, l in itertools.product(rng("1.0", "9.0", "0.2"), rng("5.5", "12", "0.5")) if s <= D("0.75") * l and s >= D("0.1") * l], lambda s, l: (s / l, [l / s, l - s]))
check("12B s", itertools.product(rng("0.15", "0.75", "0.03"), rng("5.5", "12", "0.5")), lambda r, l: (r * l, [l / r, l - r]))
template(12, "ke1-r-rf", "Rf-arvo", "Opiskelija laskee paperikromatografian Rf-arvon ja aineen kulkeman matkan (luku *Erotusmenetelmät*, soveltava).",
 "- Variantti A: *Paperikromatografiassa täplän keskikohta on kulkenut lähtöviivalta $s_\\text{a}$ cm ja liuotinrintama $s_\\text{l}$ cm.* Kysymys: *Mikä on täplän $R_\\text{f}$-arvo? Ilmoita vastaus lukuna ilman yksikköä.*\n- Variantti B: *Aineen $R_\\text{f}$-arvo on $R$, ja liuotinrintama on kulkenut lähtöviivalta $s_\\text{l}$ cm.* Kysymys: *Kuinka kauas lähtöviivalta aine on kulkenut? Ilmoita vastaus senttimetreinä.*",
 "A: $s_\\text{a}$ = 1,0–9,0 cm, $s_\\text{l}$ = 5,5–12 cm (2 mn), rajoite $0{,}1\\,s_\\text{l} \\le s_\\text{a} \\le 0{,}75\\,s_\\text{l}$. B: $R$ = 0,15–0,75, $s_\\text{l}$ = 5,5–12 cm.",
 "A: ei yksikköä, 2 mn; B: cm, 2 mn; $\\pm 2\\,\\%$. $R_\\text{f}$ on aina välillä 0–1.",
 ["**Annettu ja kysytty.** Annettu: $s_\\text{aine}$ (B: $R_\\text{f}$) ja $s_\\text{liuotin}$. Kysytty: $R_\\text{f}$ (B: $s_\\text{aine}$).", "**Periaate.** $R_\\text{f}$ kertoo, kuinka suuren osan liuottimen matkasta aine on kulkenut.",
  "**Kaava.** $R_\\text{f} = \\dfrac{s_\\text{aine}}{s_\\text{liuotin}}$.", "**Muunnokset.** Ei muunnoksia, kun molemmat matkat ovat senttimetreinä.",
  "**Sijoitus.** Suureyhtälö, sitten luvut.", "**Vastaus.** 2 mn.", "**Järkevyys.** $R_\\text{f}$ on enintään 1."],
 [["A: käännetty jako", "$s_\\text{l}/s_\\text{a}$", "Jaoit liuottimen matkan aineen matkalla. $R_\\text{f}$ on aineen matka jaettuna liuottimen matkalla, ja se on enintään 1."],
  ["A: erotus", "$s_\\text{l}-s_\\text{a}$", "$R_\\text{f}$ on matkojen suhde, ei erotus."],
  ["B: jako", "$s_\\text{l}/R$", "Aineen matka on osa liuottimen matkaa. Kerro $R_\\text{f}$-arvolla."]],
 [rf_ex("3.5", "8.0"), rf_ex("6.2", "9.5"), rf_ex2("0.65", "7.2")], "Nykyisen tehtävän ke1-6-L2-01 vastaus on 0,375; se ei toistu esimerkeissä.")

# ====================================================================================================== ideas
kept, kept_report = out, report
out, report = [], []
# ====================================================================================================== laimennus massaprosenttina
def lm_ex(m1, p, add):
    m1, p, add = D(m1), D(p), D(add); ms = m1 * p / 100; p2 = ms / (m1 + add) * 100; a = sn(p2, 2)
    return [f"Ruokasuolaliuosta on {q(m1,'g')}, ja sen massaprosentti on {q(p,'%')}. Liuokseen lisätään {q(add,'g')} vettä. Mikä on liuoksen massaprosentti nyt? Ilmoita vastaus prosentteina.",
            f"Liuenneen suolan massa ei muutu: $m(\\ce{{NaCl}}) = \\dfrac{{\\text{{massaprosentti}}_1 \\cdot m_1}}{{100\\,\\%}} = \\dfrac{{{f(p)}\\,\\% \\cdot {f(m1)}\\,\\text{{g}}}}{{100\\,\\%}} = {f(ms)}\\,\\text{{g}}$",
            f"Uuden liuoksen massa: $m_2 = m_1 + m(\\text{{vesi}}) = {f(m1)}\\,\\text{{g}} + {f(add)}\\,\\text{{g}} = {f(m1+add)}\\,\\text{{g}}$",
            f"$\\text{{massaprosentti}}_2 = \\dfrac{{m(\\ce{{NaCl}})}}{{m_2}}\\cdot100\\,\\% = \\dfrac{{{f(ms)}\\,\\text{{g}}}}{{{f(m1+add)}\\,\\text{{g}}}}\\cdot100\\,\\% {rel(p2, a)} {f(a)}\\,\\%$"]
def lv_ex(m1, p1, p2):
    m1, p1, p2 = D(m1), D(p1), D(p2); ms = m1 * p1 / 100; m2 = m1 * p1 / p2; add = m2 - m1; a = sn(add, 3)
    return [f"Glukoosiliuosta on {q(m1,'g')}, ja sen massaprosentti on {q(p1,'%')}. Liuos laimennetaan vedellä niin, että massaprosentiksi tulee {q(p2,'%')}. Kuinka monta grammaa vettä lisätään?",
            f"Liuenneen glukoosin massa ei muutu: $m(\\ce{{C6H12O6}}) = \\dfrac{{\\text{{massaprosentti}}_1 \\cdot m_1}}{{100\\,\\%}} = \\dfrac{{{f(p1)}\\,\\% \\cdot {f(m1)}\\,\\text{{g}}}}{{100\\,\\%}} = {f(ms)}\\,\\text{{g}}$",
            f"$m_2 = \\dfrac{{m(\\ce{{C6H12O6}}) \\cdot 100\\,\\%}}{{\\text{{massaprosentti}}_2}} = \\dfrac{{{f(ms)}\\,\\text{{g}} \\cdot 100\\,\\%}}{{{f(p2)}\\,\\%}} = {f(m2)}\\,\\text{{g}}$",
            f"$m(\\text{{vesi}}) = m_2 - m_1 = {f(m2)}\\,\\text{{g}} - {f(m1)}\\,\\text{{g}} {rel(add, a)} {f(a)}\\,\\text{{g}}$"]
check("I1 uusi massaprosentti", itertools.product(rng("105", "450", "13"), rng("6.0", "25", "1.3"), rng("105", "400", "17")), lambda m, p, a: (m * p / (m + a), [m * p / a, p * m / (a - m) if a > m else D(0), p]))
check("I2 lisätty vesi", itertools.product(rng("105", "300", "7"), [D(12), D(15), D(18), D(24)], [D("5.00"), D("6.00"), D("8.00")]), lambda m, p1, p2: (m * p1 / p2 - m, [m * p1 / p2, m * p2 / p1]))
template("Idea 1", "ke1-r-laimennus", "Massaprosentti veden lisäämisen jälkeen", "Opiskelija huomaa, että laimennettaessa liuenneen aineen massa pysyy samana, ja laskee uuden massaprosentin.",
 "*Liuosta on $m_1$ g, ja aineen X massaprosentti on $p_1$ %. Liuokseen lisätään $m_\\text{v}$ g vettä.* Kysymys: *Mikä on X:n massaprosentti lisäyksen jälkeen? Ilmoita vastaus prosentteina.*",
 "$m_1$ = 105–450 g (3 mn), massaprosentti 6,0–25 % (2 mn), $m_\\text{v}$ = 105–400 g (3 mn).",
 "%, 2 mn, $\\pm 2\\,\\%$.",
 ["**Annettu ja kysytty.** Annettu: $m_1$, massaprosentti$_1$ ja $m(\\text{vesi})$. Kysytty: massaprosentti$_2$.", "**Periaate.** Laimennettaessa liuenneen aineen massa säilyy.",
  "**Kaava.** $m(\\text{aine}) = \\dfrac{\\text{massaprosentti}_1 \\cdot m_1}{100\\,\\%}$ ja $\\text{massaprosentti}_2 = \\dfrac{m(\\text{aine})}{m_2}\\cdot100\\,\\%$.",
  "**Muunnokset.** $m_2 = m_1 + m(\\text{vesi})$.", "**Sijoitus.** Suureyhtälö, sitten luvut.", "**Vastaus.** 2 mn.",
  "**Järkevyys.** Laimennetun liuoksen massaprosentti on pienempi kuin alkuperäisen."],
 [["Jaettu veden massalla", "$p_1 m_1 / m_\\text{v}$", "Nimittäjässä on uuden liuoksen massa, ei pelkän lisätyn veden massa."],
  ["Prosentti ennallaan", "$p_1$", "Liuenneen aineen massa pysyy, mutta liuoksen massa kasvaa, joten massaprosentti pienenee."]],
 [lm_ex("180", "15", "120"), lm_ex("300", "8.0", "200")], "Luvussa ke1-8 laimennuslaskua ei opeteta siksi tämä ei ole mukana ehdotuksessa.")
template("Idea 2", "ke1-r-laimennus-vesi", "Lisättävän veden massa", "Soveltava: opiskelija laskee, paljonko vettä lisätään, jotta liuos laimenee haluttuun massaprosenttiin.",
 "*Liuosta on $m_1$ g, ja aineen X massaprosentti on $p_1$ %. Liuos laimennetaan vedellä niin, että massaprosentiksi tulee $p_2$ %.* Kysymys: *Kuinka monta grammaa vettä lisätään?*",
 "$m_1$ = 105–300 g (3 mn), $p_1 \\in \\{12{,}0; 15{,}0; 18{,}0; 24{,}0\\}$ %, $p_2 \\in \\{5{,}00; 6{,}00; 8{,}00\\}$ %, siis aina $p_2 < p_1$.",
 "g, 3 mn, $\\pm 2\\,\\%$.",
 ["**Annettu ja kysytty.** Annettu: $m_1$, massaprosentti$_1$ ja massaprosentti$_2$. Kysytty: $m(\\text{vesi})$.", "**Periaate.** Laimennettaessa liuenneen aineen massa säilyy.",
  "**Kaava.** $m_2 = \\dfrac{m(\\text{aine}) \\cdot 100\\,\\%}{\\text{massaprosentti}_2}$ ja $m(\\text{vesi}) = m_2 - m_1$.",
  "**Muunnokset.** Ei muunnoksia.", "**Sijoitus.** Suureyhtälö, sitten luvut.", "**Vastaus.** 3 mn.",
  "**Järkevyys.** Mitä suurempi laimennus, sitä enemmän vettä lisätään."],
 [["Koko uuden liuoksen massa", "$m_2$", "Tämä on laimennetun liuoksen massa. Vähennä siitä alkuperäisen liuoksen massa."],
  ["Suhde väärin päin", "$m_1 p_2 / p_1$", "Laimennetussa liuoksessa massaprosentti on pienempi, joten liuosta on enemmän kuin alussa."]],
 [lv_ex("150", "12.0", "8.00"), lv_ex("200", "18.0", "6.00")])

ideat, out, report = out, kept, kept_report
(HERE / "ideat.md").write_text("# Ideat myöhempään: laimennuslaskut\n\nEivät kuulu ehdotukseen: rutiinitehtävä harjoittelee vain sitä, mitä luvut opettavat, eikä ke1-8 opeta laimennuslaskua. Tekstejä ei ole katselmoitu tämän rajauksen jälkeen.\n\n" + "\n".join(ideat), encoding="utf-8")

head = ["# KE1-rutiinitehtävät: pohjaehdotukset (työjono 125.3)", "",
        "Luvut on laskenut `laske.py` (`python3 -I laske.py`). Lyhenne mn = merkitsevää numeroa. Suomenkieliset tekstit ovat **luonnoksia**: opettaja ei ole hyväksynyt niitä.",
        "Seitsemän ratkaisuvaihetta on lyhennetty runkona; varsinainen pohja kirjoittaa ne kokonaisin lausein, kunkin kontekstin kohdalla omalla moolimassakaavalla.",
        "`$$…$$`-lohkot näytetään sivulla omina kaavoinaan. Kun sama aine on kahdessa pohjassa, sama moolimassakaava käytetään molemmissa.", ""]
(HERE / "ehdotukset.md").write_text("\n".join(head + out) + "\n\n## Arvoalueiden tarkistus\n\nYhdistelmät on käyty läpi karkealla hilalla (`laske.py`), ei generaattorin koko hilalla, joten todelliset ääriarvot voivat olla hieman väljemmät. Viimeinen sarake on niiden yhdistelmien määrä, joissa jokin virhearvo on 5 %:n sisällä oikeasta vastauksesta; se on nolla, koska yllä mainitut arvot on rajattu pois. (Generaattori pudottaisi tällaiset rivit myös itse.)\n\n| Variantti | Yhdistelmiä | Pienin vastaus | Suurin vastaus | Virhe liian lähellä |\n|---|---|---|---|---|\n" + "\n".join(report) + "\n", encoding="utf-8")
print("\n".join(report))
for k in ["H2O", "Mg(OH)2", "C12H22O11", "C2H5OH", "Ca(NO3)2"]: print(k, M[k])
