"""Numbers of the ke1-6 lesson text and inquiry (python -I lesson-answers.py)."""
import json
out = {}
out["example_sand_pct"] = 4.30 / 12.50 * 100          # 34,4 %
out["example_sum_g"] = 4.30 + 8.10                    # 12,40 g
out["example_missing_g"] = 12.50 - (4.30 + 8.10)      # 0,10 g
out["siirto_rf_blue"] = 4.5 / 7.5                     # 0,60 (figure t-esimerkki)
out["siirto_rf_red"] = 2.0 / 7.5                      # 0,27 (mistake value)
out["siirto_rf_inverted"] = 7.5 / 4.5                 # 1,67 (mistake value)
out["check2_salt_pct"] = 1.44 / 6.40 * 100            # 22,5 %
out["check2_sand_pct"] = 100 - 1.44 / 6.40 * 100      # 77,5 (mistake)
out["check2_wrong_ratio_pct"] = 1.44 / (6.40 - 1.44) * 100   # 29,0 (mistake)
out["virhe_pct"] = 2.0 / 10.0 * 100                   # 20 %
out["l3_03_sum_g"] = 7.10 + 12.60                     # 19,70 g
print(json.dumps(out))
