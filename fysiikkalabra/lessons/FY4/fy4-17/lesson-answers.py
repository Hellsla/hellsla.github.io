"""Numbers of the lesson text and inquiry.json for fy4-17, computed from their data (python -I lesson-answers.py); the
exercises' answers are in answers.py. g = 9,81 m/s²; water 1000 kg/m³, sea water 1020 kg/m³, mercury 13530 kg/m³, ice 917 kg/m³,
aluminium 2700, steel 7800 (MAFY), air 1,29 kg/m³. Prints {id: value} as JSON."""
import json

g = 9.81
a = {}
# The simulation's model (assets/sims/fy4/fy4-17/sim.js): a cube of volume V (0,50, 1,0 or 2,0 dm³) in a wide tank, the water level
# constant, F_noste = ρ_neste · A · h_upoksissa · g (h_upoksissa = the submerged height), m a = G − F_noste − c v, c = 2 ζ √(m ρ_neste A g), ζ = 0,7.
# Settled values (a settled floating cube is put exactly at its equilibrium depth):
mat = {"mänty": 450, "koivu": 650, "jää": 917, "alumiini": 2700, "teräs": 7800}
neste = {"vesi": 1000, "merivesi": 1020, "elohopea": 13530}
V = 1.00e-3                                           # 1,0 dm³
for k, r in mat.items():
    a[f"G-{k}"] = r * V * g                           # G = ρ_k V g: 4,41 / 6,38 / 9,00 / 26,5 / 76,5 N
    a[f"frac-{k}-vesi"] = min(1.0, r / 1000) * 100    # floating share of the volume below the surface, %: 45 / 65 / 91,7 / 100 / 100
a["Fn-full-vesi"] = 1000 * V * g                      # fully submerged 1,0 dm³ in water: 9,81 N, whatever the material
a["Fn-full-merivesi"] = 1020 * V * g                  # in sea water: 10,0 N
a["Fp-teräs"] = 7800 * V * g - 1000 * V * g           # held under water: steel needs F_p = G − F_noste = 66,7 N up
a["Fp-mänty"] = 450 * V * g - 1000 * V * g            # pine: G − F_noste = −5,40 N, i.e. 5,40 N down
a["N-teräs"] = 7800 * V * g - 1000 * V * g            # steel on the bottom: N = G − F_noste = 66,7 N
a["frac-jää-merivesi"] = 917 / 1020 * 100             # ice in sea water: 89,9 %
a["frac-teräs-elohopea"] = 7800 / 13530 * 100         # steel in mercury floats: 57,6 %
a["frac-alumiini-elohopea"] = 2700 / 13530 * 100      # aluminium in mercury: 20,0 %
a["above-jää-vesi"] = (1 - 917 / 1000) * 100          # 8,3 % of an ice floe above the water
a["above-jää-merivesi"] = (1 - 917 / 1020) * 100      # 10,1 % of an iceberg above the sea
# Figure "kaava": a block of density 600 kg/m³ floats in water, 60 % submerged
a["fig-frac"] = 600 / 1000 * 100                      # 60 %
# Worked example: a cube of side 10,0 cm, mass 0,640 kg floats in water
m, L = 0.640, 0.100
a["ex-V"] = L ** 3                                    # V = 1,00·10⁻³ m³
a["ex-rho"] = m / L ** 3                              # ρ_k = 640 kg/m³ < 1000: it floats
a["ex-G"] = m * g                                     # G = mg = 6,278 N
a["ex-Fn"] = m * g                                    # F_noste = G = 6,278 N (floating, at rest)
a["ex-Vs"] = m / 1000                                 # V_syrj = F_noste/(ρ g) = m/ρ = 6,40·10⁻⁴ m³
a["ex-frac"] = m / 1000 / L ** 3                      # V_syrj/V = 0,640
a["ex-h"] = m / 1000 / L ** 2 * 100                   # submerged depth h = V_syrj/A = 0,0640 m = 6,40 cm
# check-2 (numeric): a floating cube, m = 0,320 kg, V = 0,500 dm³ in water
a["check2-Vs"] = 0.320 / 1000 * 1000                  # V_syrj = m/ρ = 3,20·10⁻⁴ m³ = 0,320 dm³
a["check2-mistake-V"] = 0.500                         # the whole volume
a["check2-mistake-above"] = 0.500 - 0.320             # the part above the surface 0,180 dm³
# check-3 (draw): an aluminium body of 100 cm³ hangs from a thread under water
m3, V3 = 2700 * 100e-6, 100e-6
a["check3-m"] = m3                                    # 0,270 kg
a["check3-G"] = m3 * g                                # 2,649 N
a["check3-Fn"] = 1000 * V3 * g                        # 0,981 N
a["check3-T"] = m3 * g - 1000 * V3 * g                # 1,668 N
# siirto: a rubber boat of 12,0 kg, 0,300 m³ can be pushed fully under water: the largest extra load
a["siirto"] = 1000 * 0.300 - 12.0                     # 288 kg
a["siirto-mistake-noboat"] = 1000 * 0.300             # 300 kg: the boat's own mass forgotten
a["siirto-mistake-boat"] = 12.0                       # the boat's mass alone
# check-3 model figure and check-1 options use arbitrary force units only
# Esimerkki Järkevyys: ice cube floating: the share below the surface is ρ_k/ρ_n for any size
a["ex-check-40"] = 0.64 * 10.0                        # 64 % of the 10,0 cm height is 6,40 cm
# a person in air: V = 0,070 m³, m = 70 kg
a["person-Fn"] = 1.29 * 0.070 * g                    # 0,886 N
a["person-G"] = 70 * g                                # 686,7 N
print(json.dumps(a))
