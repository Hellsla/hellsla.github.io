"""Numbers of the ke1-7 lesson text and inquiry (python -I lesson-answers.py). IUPAC atomic masses (MAOL comparison open), N_A = 6,022e23 1/mol."""
import json
AR = {"H": 1.008, "C": 12.01, "O": 16.00, "Na": 22.99, "Al": 26.98, "Cl": 35.45, "Ca": 40.08, "Fe": 55.85}
NA = 6.022e23
out = {}
M_w = 2 * AR["H"] + AR["O"];            out.update({"M_water": M_w})                       # 18,016 g/mol
M_su = 12 * AR["C"] + 22 * AR["H"] + 11 * AR["O"]; out.update({"M_sugar": M_su})            # 342,30 g/mol
M_salt = AR["Na"] + AR["Cl"];           out.update({"M_salt": M_salt})                     # 58,44 g/mol
M_caoh = AR["Ca"] + 2 * (AR["O"] + AR["H"]); out.update({"M_CaOH2": M_caoh})              # 74,10 g/mol
n_w = 250 / M_w;                        out.update({"example_n": n_w, "example_N": n_w * NA})     # 13,8766 mol, 8,356e24
out.update({"transfer_salt_g": 0.150 * M_salt})                                            # 8,766 g
for el in ("Al", "Fe"):
    n = 10 / AR[el]; out.update({"sim_%s_n" % el: n, "sim_%s_N" % el: n * NA})              # 10 g: Al 0,3706 mol; Fe 0,1791 mol
for name, M in (("Al", AR["Al"]), ("Fe", AR["Fe"]), ("H2O", M_w), ("NaCl", M_salt)):
    out.update({"sim_same_n_mass_" + name: 0.50 * M})                                      # 0,50 mol of each
out.update({"home_water_n": 100 / M_w, "home_water_N": 100 / M_w * NA})                     # 100 g water (example reading)
out.update({"home_sugar_n": 85 / M_su, "home_sugar_N": 85 / M_su * NA})                     # 85 g sugar (example reading)
out.update({"home_mass_ratio": 100 / 85, "home_N_ratio": (100 / M_w) / (85 / M_su)})
out.update({"check_NH3_H_atoms": 3 * 3.4 / (AR["Al"] * 0 + 14.01 + 3 * AR["H"]) * NA})       # H atoms in 3,4 g NH3 = 3,61e23
out.update({"error_AlOH3_wrong": AR["Al"] + AR["O"] + AR["H"], "error_AlOH3": AR["Al"] + 3 * (AR["O"] + AR["H"])})   # 43,99 and 78,00 g/mol
print(json.dumps(out))
