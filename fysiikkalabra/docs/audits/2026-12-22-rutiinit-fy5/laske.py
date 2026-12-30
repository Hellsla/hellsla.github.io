"""AIHEET.md:n esimerkkien vastaukset. Aja: python3 laske.py (keskeytyy, jos jokin poikkeaa)."""
from math import pi, sqrt, log10

def sn(x, n):
    """x pyöristettynä n merkitsevään numeroon."""
    return float(f"{x:.{n}g}")

g = 9.81
gM = 3.986e14                      # γ · Maan massa, N·m²/kg
R = 6.371e6                        # Maan keskisäde, m
r = R + 412e3
v = sqrt(gM / r)

# (tunnus, laskettu arvo yksikössä, merkitsevät numerot, AIHEET.md:n vastaus)
esimerkit = [
    ("1 N1, N", 18.0 * g * 0.900 / (1.50 + 0.900), 3, 66.2),
    ("1 N2, N", 18.0 * g * 1.50 / (1.50 + 0.900), 3, 110),
    ("2 v, m/s", 2 * pi * 4.50 / 8.20, 3, 3.45),
    ("2 rumpu, m/s", 2 * pi * 0.240 * 23.5, 3, 35.4),
    ("3 notko, kN", 1250 * (g + 15.0**2 / 45.0) / 1e3, 3, 18.5),
    ("3 nyppylä, kN", 1250 * (g - 15.0**2 / 45.0) / 1e3, 3, 6.01),
    ("4 F, nN", 6.674e-11 * 158 * 0.730 / 0.230**2 * 1e9, 3, 146),
    ("4 g, m/s2", g * 4.20 / 1.60**2, 3, 16.1),
    ("5 v, km/s", v / 1e3, 3, 7.67),
    ("5 T, min", 2 * pi * r / v / 60, 3, 92.7),
    ("6 F, N", 25.0 * 0.040, 2, 1.0),
    ("6 m, kg", 25.0 * 0.80**2 / (4 * pi**2), 2, 0.41),
    ("7 jousi, s", 2 * pi * sqrt(0.350 / 28.0), 3, 0.702),
    ("7 heiluri, s", 2 * pi * sqrt(1.65 / g), 3, 2.58),
    ("8 vmax, m/s", 0.0650 * sqrt(45.0 / 0.280), 3, 0.824),
    ("9 v, m/s", 3.40 * 1.5, 2, 5.1),
    ("10 f3, Hz", 3 * 285 / (2 * 0.650), 3, 658),
    ("11 I, mW/m2", 0.250 / (4 * pi * 8.00**2) * 1e3, 3, 0.311),
    ("11 L, dB", 10 * log10(3.20e-4 / 1.0e-12), 3, 85.1),
    ("11 I(85 dB), mW/m2", 1.0e-12 * 10**8.50 * 1e3, 3, 0.316),
    ("12 d, cm", 1540 * 48.0e-6 / 2 * 100, 3, 3.70),
]
for nimi, x, n, odotettu in esimerkit:
    assert sn(x, n) == odotettu, f"{nimi}: {x} -> {sn(x, n)}, odotettiin {odotettu}"
    print(f"{nimi:22s}{x:.6g} -> {sn(x, n)}")
