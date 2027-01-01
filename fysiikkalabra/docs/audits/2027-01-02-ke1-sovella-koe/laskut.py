"""Laskee luonnosten (sovella.md, koe.md) luvut. Aja: python3 laskut.py"""
M = {"H": 1.008, "Li": 6.94, "C": 12.01, "N": 14.01, "O": 16.00, "Na": 22.99, "Mg": 24.31, "Cl": 35.45, "K": 39.10, "Ca": 40.08}
NA = 6.022e23


def slope(xs, ys):
    n = len(xs); mx, my = sum(xs) / n, sum(ys) / n
    k = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return k, my - k * mx


def out(name, value): print(f"{name:34s} {value:.6g}")


print("--- Sovella")
out("s1 NaOH massa g (4,0 % / 2,5 kg)", 0.040 * 2500)
out("s4 m(Li) g, 1,50 mol", 1.50 * M["Li"])
out("s4 m(Na) g, 1,50 mol", 1.50 * M["Na"])
out("s4 m(Na)/m(Li)", M["Na"] / M["Li"])
for name, m in (("niitit", 12.4), ("A", 231.0), ("B", 158.5), ("C", 96.1)):
    out(f"s6 massaprosentti {name}", m / 500.0 * 100)
out("s6 summa g", 12.4 + 231.0 + 158.5 + 96.1)
x = [0, 10, 20, 30, 40]; y = [1160, 1090, 1021, 949, 880]
k, b = slope(x, y)
out("s7 kulmakerroin g/pullo", k); out("s7 vakio g", b)
out("s7 päätepisteistä g/pullo", (880 - 1160) / 40)
mco2 = M["C"] + 2 * M["O"]; out("s7 M(CO2)", mco2)
m1 = 7.0
out("s7 n(CO2) mol / pullo (7,0 g)", m1 / mco2)
out("s7 N(CO2) / pullo", m1 / mco2 * NA)
out("s7 pulloja jäljellä", (880 - 735) / m1)
out("s7 pulloja, k tarkka", (880 - 735) / -k)
out("s8 suola kg", 0.180 * 40.0); out("s8 vesi kg", 40.0 - 0.180 * 40.0)
w = 4.27 / 27.9; out("s8 näytteen massaprosentti", w * 100)
mnacl = M["Na"] + M["Cl"]; out("s8 M(NaCl)", mnacl)
out("s8 c mol/l", 4.27 / mnacl / 0.0250)
out("s8 suolaa nyt kg (38,5 kg)", w * 38.5)
out("s8 lisättävä suola kg", (0.180 * 38.5 - w * 38.5) / (1 - 0.180))
out("s8 tiheys g/ml", 27.9 / 25.0)

print("--- Koe")
msoda = M["Na"] + M["H"] + M["C"] + 3 * M["O"]; out("k3 M(NaHCO3)", msoda)
n = 4.20 / msoda; out("k3 n", n); out("k3 N(Na+)", n * NA); out("k3 N(O)", 3 * n * NA)
out("k3 n(NaCl) 4,20 g", 4.20 / mnacl)
msac = 12 * M["C"] + 22 * M["H"] + 11 * M["O"]; out("k6 M(sakkaroosi)", msac)
mg = 3 * M["C"] + 8 * M["H"] + 3 * M["O"]; out("k5 M(glyseroli)", mg)
ms = 0.450 * 200.0; out("k5 glyserolia g", ms); out("k5 massaprosentti", ms / 1000.0 * 100)
V = 1000.0 / 1.02 / 1000; out("k5 V l", V); out("k5 n", ms / mg); out("k5 c", ms / mg / V)
c = [0.100, 0.200, 0.300, 0.400, 0.500]; m50 = [50.57, 51.19, 51.90, 52.53, 53.21]
k, b = slope(c, m50); cx = (52.17 - b) / k
out("k6 kulmakerroin g l/mol", k); out("k6 vakio g", b); out("k6 c", cx)
for cc in (0.33, 0.34, 0.35): out(f"k6 sokeria tölkissä g, c={cc}", cc * 0.330 * msac)
m_50 = cx * 0.0500 * msac; out("k6 sokeria 50 ml g", cx * 0.0500 * msac)
out("k6 massaprosentti", 0.34 * 0.0500 * msac / 52.17 * 100)
mcacl2 = M["Ca"] + 2 * M["Cl"]; out("k7 M(CaCl2)", mcacl2)
out("k7 n(NaCl)/kg", 1000 / mnacl); out("k7 n(CaCl2)/kg", 1000 / mcacl2); out("k7 n(Cl-) CaCl2/kg", 2000 / mcacl2)
out("k7 CaCl2 g / 1,00 l", 0.200 * 1180); out("k7 c(CaCl2) liemi", 0.200 * 1180 / mcacl2 / 1.00)
print("--- Sovella 2 b")
out("s2 muovia g, 6 toimitusta", 6 * 20)
out("s2 lasi/muovi-raja toimituksia", 150 / 20)
print("--- Koe 2")
xs = [10.0, 20.0, 30.0, 40.0]; ys = [0.35, 0.69, 1.06, 1.39]
a = sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)
out("k2 kulmakerroin g/ml (origon kautta)", a); out("k2 suolaa g/l", a * 1000); out("k2 ennuste 50 ml g", a * 50)
