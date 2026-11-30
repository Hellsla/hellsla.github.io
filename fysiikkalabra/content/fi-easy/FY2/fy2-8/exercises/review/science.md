VERDICT: FAIL
CONTENT-HASH: 82e4b6172221db81

## Blocking
- solutions.md:334 (fy2-8-L2-11 c) — A: the new model answer explains Fingrid's estimate with wind power's *life-cycle* factor of 11–12 g/kWh. That factor cannot produce the data:
  - the estimate at 01:00 is 9,8 g/kWh, which is below 11–12;
  - every other low-carbon source in the lesson's table is higher still (nuclear 12, hydro 24).

  Fingrid's estimate uses per-source factors for operation, not life-cycle values; the removed L2-10 d text said so. Wind burns no fuel, so its operating emissions are practically zero. A student who compares 9,8 with 11–12 is left with a contradiction. — Fix: "Tuulivoimala ei polta polttoainetta. Siksi sen päästö sähköä tuotettaessa on lähes nolla (elinkaaren päästökin on vain $11\text{–}12\,\text{g/kWh}$). Mitä suurempi osa sähköstä on tuulta, sitä pienempi on keskimääräinen päästöarvio $e$. Fingridin arvio ei ole elinkaariarvio." Keep the closing sentence on connection vs causes.

## Polish
- exercises.json fy2-8-L2-10 a) asks "Mitkä kaksi tuotantomuotoa tuottavat … eniten". In Poland gas (14,3 %) and wind (14,2 %) are nearly tied for second place. The solution handles the tie. Adding "tai lähes yhtä paljon" to the task would match it.
- solutions.md fy2-8-L2-10 d) says "ydinvoiman päästöt ovat pienet". Writing "kasvihuonekaasupäästöt" keeps it from reading as "all emissions".

## Checked
- Hash: 82e4b6172221db81 at the start and at the end.
- Diff, L2-10: the Fingrid rows are removed, and parts d) and e) are merged into a one-sentence d).
- Diff, L2-11: the hydro, nuclear, consumption and export rows are removed, together with the old c) and d).
- No remaining part asks for a removed datum. The task, the caption, Annettu and Kysytty agree part by part. The data rows are identical to fi and en.
- Recomputed with my own formulas, in one script:
  - L2-10: 588,6 · 5,0 = 2943 g → 2,9 kg (answer 2.9 kg, ±2 %); Finland 0,287 kg; Sweden 0,176 kg; ratio 16,7.
  - L2-11: wind shares 59,7, 53,4 and 50,7 %; emissions 98, 137 and 150 g (answer 150 g); coal comparison ≈ 55×.

  All agree with answers.py.
- L2-10 d) model answer: the factor covers only greenhouse gases and is a yearly mean; land use, nature, waste and safety come on top. This agrees with the lesson.
- L2-11 b): three significant figures from 15,0 g/kWh, with 10 kWh exact. This is right.
