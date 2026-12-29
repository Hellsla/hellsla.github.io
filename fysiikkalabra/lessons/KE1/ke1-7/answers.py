"""Every numeric answer in exercises.json for ke1-7, computed from the task data (python -I answers.py).
Atomic masses: IUPAC standard values; MAOL comparison open. Prints {exercise id: number} as JSON on the last line."""
import json

AR = {"H": 1.008, "C": 12.01, "O": 16.00, "Na": 22.99, "Al": 26.98, "S": 32.06, "Cl": 35.45, "Ca": 40.08, "Fe": 55.85, "Cu": 63.55}  # g/mol
NA = 6.022e23                                                          # 1/mol
M = lambda **k: sum(AR[e] * c for e, c in k.items())                   # molar mass from the counts of atoms
a = {}
# Level 1
a["ke1-7-L1-01"] = M(C=1, O=2)                                         # M(CO2) = 12,01 + 2·16,00 = 44,01 g/mol
a["ke1-7-L1-03"] = 54.0 / AR["Al"]                                     # mass read from the scale in the task figure: n(Al) = 54,0 g / 26,98 g/mol = 2,001 mol -> 2,00
a["ke1-7-L1-04"] = 0.250 * M(Ca=1, C=1, O=3)                           # m(CaCO3) = 0,250 mol · 100,09 g/mol = 25,02 g -> 25,0
a["ke1-7-L1-05"] = 0.30 * NA                                           # N(H2O) = 0,30 mol · N_A = 1,807e23 -> 1,8e23
a["ke1-7-L1-06"] = 12 + 22 + 11                                        # atoms in one C12H22O11 molecule = 45
# Level 2
a["ke1-7-L2-01"] = 1.20e24 / NA * M(H=2, O=1)                          # mass of 1,20e24 water molecules = 1,993 mol · 18,016 g/mol = 35,90 g
a["ke1-7-L2-02"] = 0.250 / M(C=6, H=8, O=6) * NA                       # 250 mg = 0,250 g ascorbic acid: n = 1,420e-3 mol, N = 8,55e20
a["ke1-7-L2-03"] = (18.0 / M(H=2, O=1)) / (18.0 / M(C=1, O=2))         # 18,0 g from the two scales in the figure; equal masses: N ratio H2O/CO2 = M(CO2)/M(H2O) = 2,443
a["ke1-7-L2-04"] = 14.8 / M(Ca=1, O=2, H=2) * 2 * NA                   # formula unit (1 Ca2+, 2 OH-) from the figure: O atoms in 14,8 g Ca(OH)2 = 2·0,1997 mol·N_A = 2,406e23
a["ke1-7-L2-05"] = 5 * 12.5 / M(Cu=1, S=1, O=9, H=10)                  # n(H2O) in 12,5 g CuSO4·5H2O = 5·0,05006 mol = 0,2503 mol
a["ke1-7-L2-06"] = 1.2 * 150 / 100 / M(Na=1, Cl=1)                     # label in the figure: salt in 150 g of food with 1,2 g/100 g: 1,8 g -> 0,0308 mol
a["ke1-7-L2-07"] = M(Al=2, S=3, O=12)                                  # M(Al2(SO4)3) = 342,14 g/mol
# Level 3
a["ke1-7-L3-01"] = 8.38 / 0.150                                        # unknown element: M = 8,38 g / 0,150 mol = 55,87 g/mol (iron)
a["ke1-7-L3-02"] = NA * 25e-6                                          # 1 mol rice grains of 25 mg = 25e-6 kg each: 1,51e19 kg
a["ke1-7-L3-03"] = (4.5 / 100) / M(H=2, O=1) * NA                      # 100 drops = 4,5 g: molecules in one drop = 1,504e21
a["ke1-7-L3-04"] = 25 / 0.40                                           # slope of the graph m(n) as read from its 5 g grid: copper
a["ke1-7-L3-05"] = 100 * AR["Fe"] / M(Fe=1, S=1, O=4)                  # Fe in 100 mg FeSO4: 36,77 mg (fumarate FeC4H2O4: 32,87 mg)
a["ke1-7-L3-05b"] = 100 * AR["Fe"] / M(Fe=1, C=4, H=2, O=4)
a = {k: v for k, v in a.items() if not k.endswith("b")}
print(json.dumps(a))
