"""Every numeric answer in exercises.json for ke1-8, computed from the task data (python -I answers.py).
Molar masses in table-book accuracy (NaCl 58,44; glucose 180,156; sucrose 342,296 g/mol). Prints {exercise id: number} as JSON."""
import json

NaCl, GLU, SAK = 22.99 + 35.45, 6 * 12.01 + 12 * 1.008 + 6 * 16.00, 12 * 12.01 + 22 * 1.008 + 11 * 16.00
a = {}
# Level 1
a["ke1-8-L1-01"] = 12 / (12 + 138) * 100                 # sugar 12 g, water 138 g: 8,0 %
a["ke1-8-L1-02"] = 6.0 / 100 * 350                        # 350 g of 6,0 %: 21 g
a["ke1-8-L1-03"] = 0.60 / 1.5                             # c = 0,40 mol/l
a["ke1-8-L1-04"] = 0.15 * 3.0                             # n = 0,45 mol
a["ke1-8-L1-05"] = 0.060 / 0.125                          # 125 ml = 0,125 l: c = 0,48 mol/l
a["ke1-8-L1-08"] = 0.15 / 0.500                           # flask figure: 0,15 mol glucose in 500 ml: 0,30 mol/l
# Level 2
a["ke1-8-L2-01"] = (18.0 / GLU) / 0.400                   # 18,0 g glucose in 400 ml: 0,250 mol/l
a["ke1-8-L2-02"] = 0.150 * 2.00 * NaCl                    # m(NaCl) = c V M = 17,5 g
a["ke1-8-L2-04"] = 0.50 * 0.200 * NaCl                    # NaCl in a 200 ml sample of 0,50 mol/l: 5,8 g
a["ke1-8-L2-05"] = 6.0 / 100 * 750                        # salt in the jar of the figure: 45 g
a["ke1-8-L2-06"] = 30 / 100 * 1.5                         # 30 volume-% of 1,5 l: 0,45 l
a["ke1-8-L2-07"] = 15 / (15 + 135) * 100                  # 10 %
# Level 3
a["ke1-8-L3-02"] = 0.240 / 0.40                           # slope of the graph n(V): 0,60 mol/l
a["ke1-8-L3-03"] = 50 / 1020 * 100                        # 50 g sugar in 1 l of mass 1,02 kg: 4,9 %
a["ke1-8-L3-04"] = 6.8 / 200.0 * 100                      # 6,8 g dry matter from 200,0 g: 3,4 %
a["ke1-8-L3-05"] = (9.5 * 10 / SAK) / 1.0                 # 9,5 g / 100 ml = 95 g/l: c = 0,28 mol/l
print(json.dumps(a))
