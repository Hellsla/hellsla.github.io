# Ehdotusten lukuarvot

Skripti, jolla README.md:n luvut on laskettu (Python 3).

```python
"""Ehdotusten (README.md) lukuarvot. Aja: python3 laskut.py"""
from math import sin, cos, asin, pi, sqrt, degrees as deg, radians as rad

g = 9.81
mu0 = 4e-7 * pi
h, c, e = 6.626e-34, 2.998e8, 1.602e-19


def p(nimi, arvo):
    print(f"{nimi}: {arvo:.4g}")


print("1 FY4 noste")
V, rho_al, rho_v = 2.0e-3, 2700, 1000
p("paino N", rho_al * V * g)
p("noste N", rho_v * V * g)
p("langan voima N", rho_al * V * g - rho_v * V * g)
p("väärä: paino + noste N", rho_al * V * g + rho_v * V * g)

print("2 FY7 Snell")
p("alfa2 aste", deg(asin(sin(rad(45.0)) / 1.333)))
p("väärä: n väärin päin", deg(asin(sin(rad(45.0)) * 1.333)))
p("väärä: kulma/n", 45.0 / 1.333)

print("3 FY7 käämi")
N, l, I = 500, 0.250, 1.20
p("B mT", mu0 * N * I / l * 1e3)
p("väärä: pituus puuttuu mT", mu0 * N * I * 1e3)
p("väärä: l senttimetreinä uT", mu0 * N * I / 25.0 * 1e6)
p("väärä: N puuttuu uT", mu0 * I / l * 1e6)

print("5 FY5 kosinimalli")
A, T, t = 4.0, 1.2, 0.50
p("x cm", A * cos(2 * pi * t / T))
p("väärä: sini cm", A * sin(2 * pi * t / T))
p("väärä: asteet cm", A * cos(rad(2 * pi * t / T)))
p("tasapainoasema ensi kerran s", T / 4)

print("6 FY6 pisara")
U, d, q, m = 60e3, 0.20, 6.0e-13, 4.0e-10
p("F_E N", q * U / d)
p("G N", m * g)

print("7 FY4 energia")
Ep, Ek = 40 * g * 5.0, 0.5 * 40 * 8.0**2
p("Ep J", Ep)
p("Ek J", Ek)
p("W J", Ek - Ep)

print("8 FY6 sekakytkentä")
Rp = 1 / (1 / 90 + 1 / 45)
R = 60 + Rp
I = 9.0 / R
p("R_rinn", Rp)
p("R", R)
p("I A", I)
p("U_rinn V", I * Rp)
p("I45 mA", I * Rp / 45 * 1e3)

print("9 FY7 generaattori")
p("e0 V", 100 * 0.25 * 0.020 * 2 * pi * 12)
p("T ms", 1e3 / 12)

print("10 FY8 valosähkö")
E = h * c / 350e-9 / e
p("E eV", E)
p("Ek eV", E - 2.87)
p("lambda0 nm", h * c / (2.87 * e) * 1e9)

print("11 FY5 hyppääjä")
ma, M = 70, 5.97e24
p("F N", ma * g)
p("a_Maa", ma * g / M)

print("12 FY3 vakiopaine")
p("V2 l", 2.00 * (35 + 273.15) / (7 + 273.15))
p("väärä: celsiukset l", 2.00 * 35 / 7)

print("14 FY2 hinta")
p("€", 44 * 0.20)
p("vertailu: 5,0 W vuodessa kWh", 5.0e-3 * 8760)

print("15 FY1 mittasuhde")
p("suhde", 4.0e16 / 1.50e11)
```
