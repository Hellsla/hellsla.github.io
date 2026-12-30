"""AIHEET.md:n esimerkkien vastaukset ja virhearvot. Aja: python3 laske.py"""
from math import pi, sqrt, sin, asin, radians, degrees

mu = 4 * pi * 1e-7                      # T·m/A
q = 1.602176634e-19                     # C
mp = 1.007276466621 * 1.66053906660e-27  # kg (protoni, MAFY)
b = 2.897771955e-3                      # m·K (MAFY)

def p(n, **v):
    print(n, ", ".join(f"{k}={x:.6g}" for k, x in v.items()))

p(1, B_uT=mu * 12.0 / (2 * pi * 0.0250) * 1e6, ilman_2pi=mu * 12.0 / 0.0250 * 1e6, r_cm=mu * 12.0 / (2 * pi * 2.50) * 1e6)
p(2, B_mT=mu * 500 * 1.20 / 0.250 * 1e3, N_puuttuu_mT=mu * 1.20 / 0.250 * 1e3, l_cm_mT=mu * 500 * 1.20 / 25.0 * 1e3)
F = mu * 15.0 * 20.0 * 2.50 / (2 * pi * 0.0400)
p(3, F_mN=F * 1e3, l_puuttuu_mN=F / 2.50 * 1e3, d_cm_mN=F / 100 * 1e3)
p(4, r_cm=mp * 2.50e6 / (q * 0.150) * 100, kaanteinen_m=q * 0.150 / (mp * 2.50e6))
p(5, v_kms=41.0e3 / 0.120 / 1e3, kertolasku_kms=41.0e3 * 0.120 / 1e3, kV_unohtuu_ms=41.0 / 0.120)
p(6, e_V=250 * 12e-3 / 0.40, N_puuttuu_V=12e-3 / 0.40, koko_aika_V=250 * 12e-3 / 0.80, lasku_V=250 * 12e-3 / 0.20)
p(7, e_V=0.450 * 0.250 * 3.20, l_cm_V=0.450 * 25.0 * 3.20)
e0 = 150 * 0.200 * 120e-4 * 2 * pi * 50.0
p(8, e0_V=e0, U_V=e0 / sqrt(2), ilman_2pi_V=e0 / (2 * pi), U_kerrottu_V=e0 * sqrt(2))
I = 12.0e6 / 115e3
p(9, I_A=I, Ph_kW=8.50 * I**2 / 1e3, U2R_MW=115e3**2 / 8.50 / 1e6)
p(10, lam_nm=b / 5770 * 1e9, celsius_nm=b / (5770 - 273.15) * 1e9)
d, s = 2.00e-6, 0.500 / sqrt(0.500**2 + 1.50**2)
p(11, lam_nm=d * s * 1e9, tan_nm=d * 0.500 / 1.50 * 1e9)
p(12, a2=degrees(asin(sin(radians(40.0)) / 1.33)), kulmasuhde=40.0 / 1.33, kerrottu=degrees(asin(sin(radians(40.0)) * 1.33)))
p("12b (vaihtoehto)", d_nm=550 / (4 * 1.38), ilman_n=550 / 4, puolikas=550 / (2 * 1.38))
