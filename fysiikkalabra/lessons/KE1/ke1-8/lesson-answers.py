"""Numbers of the ke1-8 lesson text and inquiry (python -I lesson-answers.py)."""
import json
NaCl, GLU, SAK = 22.99 + 35.45, 6 * 12.01 + 12 * 1.008 + 6 * 16.00, 12 * 12.01 + 22 * 1.008 + 11 * 16.00
out = {}
out.update({"theory_mass_percent": 5.0 / (5.0 + 95.0) * 100})                        # 5,0 %
out.update({"M_NaCl": NaCl, "M_glucose": GLU, "M_sucrose": SAK})
out.update({"example_n": 10.0 / NaCl, "example_c": 10.0 / NaCl / 0.250})             # 0,684 mol/l
out.update({"pred1_A": 10 / 100 * 100, "pred1_B": 20 / 110 * 100})                   # 10 %, 18,2 %
for V in (0.100, 0.250, 0.500):
    out.update({"sim_c_%d" % int(V * 1000): 12 / NaCl / V})                          # 2,05; 0,821; 0,411 mol/l
out.update({"sim_n_12": 12 / NaCl})                                                  # 0,205 mol
for name, M in (("NaCl", NaCl), ("glu", GLU), ("sak", SAK)):
    out.update({"sim_c15_" + name: 15 / M / 0.250})                                  # 1,03; 0,333; 0,175 mol/l
out.update({"home_mass_percent": 25 / (25 + 475) * 100})                             # 5,0 %
n_t = 0.20 * 0.150
out.update({"transfer_n": n_t, "transfer_m": n_t * GLU})                             # 0,030 mol; 5,4 g
out.update({"check_c": 0.040 / 0.080})                                               # 0,50 mol/l
print(json.dumps(out))
