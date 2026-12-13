VERDICT: FAIL
CONTENT-HASH: 46047e6a9caf4f50

## Blocking
1. **(A, unit convention) Step 7 writes g in N/kg.** g-kg, g-g and g-kn step 7 in fi, en and fi-easy have `\approx{{g}}\,\text{N/kg}`. g-kg adds "mikä on putoamiskiihtyvyyden arvo", fi-easy says "Tämä on sama kuin $g$". The house rule is that g is always in m/s², never N/kg. Fix: compare with the given g without a unit, e.g. `\dfrac{G}{m}=\dfrac{ {{a}}\,\text{N} }{ {{m}}\,\text{kg} }\approx{{g}}\,\text{m/s}^{2}=g` (1 N/kg = 1 m/s²). Or check with $mg\approx G$ as g-massa does. The step 2 words "jokaista kilogrammaa kohti … $g$ newtonia" can stay.

## Polish
- Integer inputs with trailing zeros (`100`, `200`, `900` g; `400`, `900` N) are 3 sn under NOTES.md §2, which counts trailing zeros of a measured value as significant. Step 6 states the count, so this is consistent. Mentioned only because a student may hesitate.
- fi-easy step 7 heading `**Onko järkevä?.**` has a stray full stop after the question mark (all three templates).

## Checked
- I recomputed all 21 hand-computed tests with my own script (SI conversion g→kg and t→kg, kN = N/1000, round half up to the declared sn): all agree. Examples: 330 g → 3.24 N, 49.5 N → 5.05 kg (rounding boundary), 1.55 t → 15.2 kN.
- All 1181 packet rows: the answer and sn agree with G = mg (or m = G/g). Every error value agrees with its formula on the shown, unconverted numbers (within 0.6 %).
- Error values against their feedback: g-g-ei-muunnosta = 1000 × answer (mass left in grams), g-g-ilman-g = mass in kg, g-kn-ei-kn = N value, g-kn-t-kg = tonne taken as kg, g-massa-kerrottu = G·g. Each feedback names the right mistake, and none gives the number.
- Definition: "Painovoima eli paino G on Maan kappaleeseen kohdistama voima" agrees with the glossary *paino* (G = mg, newtons). g = 9,81 m/s² in every situation.
- Realism: book 0.3–2 kg, school bag 3–12 kg, bicycle 8–20 kg, apple 100–250 g, phone 120–250 g, car 0.8–2.5 t, bus 10–18 t, loaded lorry 15–40 t, person 400–900 N (41–92 kg), shopping bag 20–120 N. All plausible.
- Texts: seven steps in every variant and language, the same contexts and placeholders, numbers with units in LaTeX, the situation first and the question last. en and fi-easy follow fi without changing the physics. `rutiini_sivu.py check` is ok.
