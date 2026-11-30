VERDICT: PASS
CONTENT-HASH: 8816662a5c358691

## Blocking
(none)

## Polish
- inquiry.json `koe-5` (breakdown in air) — has no prediction and its question ("at what voltage does the breakdown happen?") can be computed from the 3 MV/m given in the readout and the theory; a one-line prediction ("will it break down at 2 kV over 1 mm?") would let it refute something. Also not in the conclusion's `after`, so dielectric strength is never written up by the student.
- inquiry.json `hook` — "The batteries could not deliver that much power directly" half-answers the opening question before the student commits. Move it into the worked example's reasonableness step, which already uses it.
- inquiry.json `siirto` — the half-of-energy-becomes-internal-energy result is stated in the theory, so the task is recall plus substitution rather than transfer; hint 2 then gives the formula. Consider a new context (a flash capacitor charged through a resistor, with the battery's energy asked for).
- Charging and discharging (a slot goal) are practised only by `tarkistus-2`; the simulation shows only final states and no activity asks the student to sketch or read the lataus figure. A short graph-reading choice in Esimerkit would reinforce it (qualitative only, per scope).
- inquiry.json `ennuste-1` — option 2 contains the whole argument ("both charge and voltage double"), so the student picks a ready explanation instead of producing one; justify=true partly repairs this.

## Checked
- Path from fy6-12 (uniform field E = U/d, QU as energy) is sufficient; only slot goals covered; connections of capacitors absent.
- Opening question answered in the worked example's reasonableness step, after the student has acted.
- Predictions 1 and 2 are refutable by experiments 1 and 3; model numbers (44 nC/11 µJ to 89 nC/44 µJ; glass 0.18 kV, 7.9 µJ) agree with the formulas; each option's feedback repairs its misconception.
- Experiments lock the right parameters and vary one; the disconnected/connected contrast (koe-3 vs koe-4) is a good control pair.
- Simulation at 390 and 1280 px: the (Q, U) graph with the orange energy triangle and the capacitor picture make the readout legible; text sits behind the three boxes.
- Worked example has seven stages with one step each; the factor 1/2 is explained by the figure and the model caveat is stated.
- Find-the-error distractors are real misconceptions; check 1 and 2 have misconception-based distractors; explain criteria are observable.
- Exit ticket tests Q = CU and the origin of 1/2; workload fits one lesson (optional items marked).
- English reads correctly; units are LaTeX; the heat/internal-energy wording follows the house rule.
- Exercises were not judged (separate packet).
