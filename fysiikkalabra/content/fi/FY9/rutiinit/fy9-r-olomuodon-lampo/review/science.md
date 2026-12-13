VERDICT: PASS
CONTENT-HASH: a1b4f32e567caebf

## Blocking
None.

## Polish
- `olomuoto-sulaminen-m` / `jaatikko`: 100–300 kJ melting 0,3–0,9 kg of glacier ice is correct physics, but a glacier is an odd setting for gram-scale amounts. A block of glacier ice ("jäätiköltä tuotu jääpala") would read more naturally.
- `pyykki`: the text rightly states the assumption that the water evaporates at the boiling point. In a real dryer the water evaporates below 100 °C, where r is slightly larger (about 2,4 MJ/kg at 40 °C). The assumption is stated, so this is level-appropriate (C).

## Checked
- Recomputed with my own formulas: all 16 tests and all 1200 packet rows (answer and every error value), 0 mismatches. Formulas: Q = sm and Q = rm with m in g → kg (÷1000), Q = rm in kJ → MJ (÷1000), m = Q/s·1000 g. My checker found no rounding ties among the shown rows, and no error value is within 5 % of its answer.
- Error models match their feedback: ei-kilo is grams left unconverted (×1000); kerroin-vaarin multiplies by 1000 instead of dividing (×10⁶); ei-mega is the kJ value; ei-grammoja is the answer in kg; kaanteinen is s/Q·1000. No feedback reveals the answer.
- Constants: s(ice) 334 kJ/kg (guardrails P9), r(water) 2260 kJ/kg. The claim "noin 6,8 kertaa" holds: 2260/334 = 6,77.
- Every situation states that the phase change happens at the melting or boiling point, and the Periaate step says the temperature does not change during it. Sensible heat is not mixed in.
- sn: the answer follows the measured quantity (m or Q, 3 significant figures). The 2260 constant does not limit the answer, which is consistent with the stated reason "Massan/Lämpömäärän luvussa on 3".
- Magnitudes: 33,4–301 kJ, 45,2–904 kJ, 2,26–45,2 MJ, 59,9–898 g. Masses suit their contexts (sauna water 20–150 g, steam boiler 5–20 kg).
- en and fi-easy keep the same variants, errors and physics claims as fi.
