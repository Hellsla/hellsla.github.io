"""Numbers of the ke1-1 lesson text and inquiry (python -I lesson-answers.py). All values are invented."""
import json
out = {}
out["example_mg"] = 4.0 * 55                           # 220 mg
out["example_g"] = 4.0 * 55 / 1000                     # 0,22 g
out["example_check_50_mg"] = 4 * 50                     # 200 mg
out["example_check_60_mg"] = 4 * 60                     # 240 mg
out["figure_annos_block_mg"] = 5 * 10                  # 50 mg per 10 kg
out["figure_annos_total_mg"] = 5 * 60                  # 300 mg
out["virhe_right_mg"] = 8.0 * 50                       # 400 mg
out["virhe_wrong_mg"] = 50 / 8.0                       # 6,25
out["siirto_limit_mg"] = 2.5 * 68                      # 170 mg
out["siirto_mg"] = 2.5 * 68 - 90                       # 80 mg left
out["siirto_wrong_added"] = 2.5 * 68 + 90              # 260
print(json.dumps(out))
