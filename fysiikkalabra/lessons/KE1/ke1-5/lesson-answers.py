"""Every number of ke1-5's lesson text, inquiry and simulation (python -I lesson-answers.py). Prints {id: value}."""
import json

a = {}
a["suolaliuos-3g-jaatymispiste"] = -2 * 1.86 * (3 / 58.44) / 0.1            # dilute NaCl solution, 3 g per 100 g water (ideal, two ions): about -1.9 degC
a["suolaliuos-6g-jaatymispiste"] = -2 * 1.86 * (6 / 58.44) / 0.1            # 6 g per 100 g water: about -3.8 degC
a["siirto"] = 27                                                             # flat part of the transfer task's table (33, 27, 27, 27, 22)
a["esim-vali"] = 12 - 9                                                      # worked example, sample 2: freezing range in K
print(json.dumps({k: round(v, 3) for k, v in a.items()}, ensure_ascii=False))
