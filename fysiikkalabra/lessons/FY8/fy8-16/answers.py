"""Every answer in exercises.json for fy8-16, computed from the task data (python -I answers.py).
Redshift z = (λ - λ0) / λ0, recession speed v = c z for small z with c = 2,998e5 km/s, the Hubble–Lemaître law
v = H0 d, the age estimate t = 1 / H0 with 1 Mpc = 3,086e19 km and 1 a = 3,156e7 s, photon energy E = hc / λ with
h = 6,626e-34 J s, c = 2,998e8 m/s and 1 eV = 1,602e-19 J, reaction energy Q = (m_before - m_after) c² with
1 u = 931,5 MeV/c² (as in the chapter Massavaje ja ytimen sidosenergia).
Prints {exercise id: number} as JSON on the last line; the lint and the gate compare it with exercises.json."""
import json

C_KMS, MPC_KM, YEAR_S = 2.998e5, 3.086e19, 3.156e7
H, C, EV = 6.626e-34, 2.998e8, 1.602e-19
a = {}
# Level 1: one formula, values given
a["fy8-16-L1-01"] = (511.0 - 486.1) / 486.1            # Hβ 486,1 -> 511,0 nm: Δλ = 24,9 nm, z = 0,05122 -> 0,0512
a["fy8-16-L1-02"] = C_KMS * 0.0250                     # z = 0,0250: v = 7495 km/s -> 7,50 · 10³ km/s
a["fy8-16-L1-03"] = 70 * 120                           # d = 120 Mpc: v = 8400 km/s -> 8,4 · 10³ km/s
a["fy8-16-L1-04"] = 5250 / 70                          # v = 5250 km/s: d = 75 Mpc
a["fy8-16-L1-05"] = H * C / 1.06e-3 / EV * 1e3         # CMB photon at 1,06 mm: 1,870e-22 J = 1,167e-3 eV -> 1,17 · 10⁻³ eV
# Level 2: two steps, a conversion or a rearrangement
z = (671.0 - 656.3) / 656.3                            # Hα at 671,0 nm: Δλ = 14,7 nm, z = 0,022398
a["fy8-16-L2-01"] = C_KMS * z / 70                     # v = 6715 km/s, d = 95,9 Mpc -> 96 Mpc
a["fy8-16-L2-02"] = MPC_KM / 67.4 / YEAR_S / 1e9       # H0 = 67,4 km/s/Mpc: 1/H0 = 4,579e17 s = 14,51 · 10⁹ a -> 14,5
lam_then = 1.06e-3 / 1100                              # CMB wavelength when it was set free: 9,636e-7 m
a["fy8-16-L2-03"] = H * C / lam_then / EV              # 1,287 eV -> 1,3 eV (1100 has two figures)
a["fy8-16-L2-04"] = 42.0 * 11300 / 2950                # v ∝ d: d_B = 42,0 Mpc · 11 300 / 2950 = 160,9 Mpc -> 161 Mpc
# Level 3: reasoning or an unfamiliar context
n_, p_ = 1, 7                                          # neutrons : protons = 1 : 7, every neutron ends in He-4 (2 n + 2 p)
a["fy8-16-L3-01"] = 100 * (2 * n_) / (n_ + p_)         # helium mass fraction 2/8 = 25 % (n and p masses taken equal)
a["fy8-16-L3-02"] = (3 * 4.002603 - 12.000000) * 931.5   # 3 He-4 -> C-12: 0,007809 u, Q = 7,274 MeV
z3 = (676.2 - 656.3) / 656.3                           # the longest line is Hα: Δλ = 19,9 nm, z = 0,030322 (Hβ 500,9 and Hγ 447,2 agree)
a["fy8-16-L3-03"] = C_KMS * z3 / 70.0                    # v = 9091 km/s, d = 129,9 Mpc -> 1,30 · 10² Mpc
# Exercise-bank additions (L1-06, L1-08, L2-07 and L2-08 are multiple choice without a number; the others below)
# L2-08: z_A = 6,6 / 656,3 = 0,010056, z_B = 14,6 / 486,1 = 0,030035; d_B / d_A = z_B / z_A = 2,99 -> about 3,0
a["fy8-16-L1-07"] = 12800 / 185                         # d = 185 Mpc, v = 12 800 km/s: H0 = 69,19 -> 69,2 km/s/Mpc
d5 = [28, 45, 63, 88, 112, 135, 166, 194, 238]          # example data: nine galaxies, distance in Mpc
v5 = [2260, 2990, 4260, 6140, 7460, 9380, 11190, 13310, 16350]   # speed in km/s
a["fy8-16-L2-05"] = sum(x * y for x, y in zip(d5, v5)) / sum(x * x for x in d5)   # least squares through origin: 11 439 330 / 167 127 = 68,45
z6 = (505.5 - 486.1) / 486.1                            # Hβ 505,5 nm: z = 0,03991 (the student multiplied v by H0 instead of dividing)
a["fy8-16-L2-06"] = C_KMS * z6 / 70                     # v = 11 965 km/s, d = 170,9 Mpc -> 171 Mpc
# L3-04: example data, rotation curve; at r = 30 kpc observed 213 km/s, visible-matter model 113 km/s
a["fy8-16-L3-04"] = 213 / 113                           # ratio 1,885 (observed +2,9 % and model -38,9 % between 10 and 30 kpc)
a["fy8-16-L3-05"] = 2.725 * (486.4 / 121.6)             # Lyman-alpha 121,6 -> 486,4 nm: stretch 4,000 (z = 3,000), T = 4 * 2,725 K = 10,9 K
# L2-09: figure fy8-16/hubble-t, line through the grid point (250 Mpc, 18 000 km/s) -> H0 = 72 km/s/Mpc; Hγ 434,0 -> 449,3 nm
H_FIG = 18000 / 250                                     # H0 read from the figure's line: 72,0 km/s/Mpc
z9 = (449.3 - 434.0) / 434.0                            # Δλ = 15,3 nm, z = 0,03525
a["fy8-16-L2-09"] = C_KMS * z9 / H_FIG                  # v = 10 569 km/s, d = 146,8 Mpc -> 147 Mpc
# L3-06: same figure; where the line reaches v = 0,10 c (the limit of v = c z)
a["fy8-16-L3-06"] = 0.10 * C_KMS / H_FIG                # v = 29 980 km/s, d = 416,4 Mpc (the figure's axis ends at 300 Mpc)
print(json.dumps({k: round(v, 6) for k, v in a.items()}))
