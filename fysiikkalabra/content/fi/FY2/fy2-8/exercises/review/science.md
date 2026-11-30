VERDICT: FAIL
CONTENT-HASH: 1ae08c26ebef27dc

## Blocking
- solutions.md:334 (fy2-8-L2-11 c) — A: the new model answer explains Fingrid's estimate with wind's *lifecycle* factor 11–12 g/kWh. That cannot produce the data: the estimate at 01:00 is 9,8 g/kWh, below 11–12, and every other low-carbon source in the lesson's table (nuclear 12, hydro 24) is also above it. Fingrid's estimate uses per-source factors for operation, not lifecycle values (the removed L2-10 d text said so), and wind burns no fuel, so its operating emissions are practically zero. A student who compares 9,8 with 11–12 is left with a contradiction. — Fix: "Tuulivoimala ei polta polttoainetta, joten sen tuotannon aikainen päästö on käytännössä nolla (elinkaaren päästökin vain $11\text{–}12\,\text{g/kWh}$). Mitä suurempi osa sähköstä on tuulta, sitä pienempi on keskimääräinen päästöarvio $e$; Fingridin arvio ei ole elinkaariarvio." Keep the closing sentence on correlation vs causes.

## Polish
- exercises.json fy2-8-L2-10 a) — "Mitkä kaksi tuotantomuotoa": in Poland the second place is gas 14,3 % vs wind 14,2 %. The solution handles the near-tie, so a word in the task ("tai lähes yhtä suuret") would suffice (still open from before).
- solutions.md fy2-8-L2-10 d) — "ydinvoiman päästöt ovat pienet": "kasvihuonekaasupäästöt" (as before the change) keeps it from reading as "all emissions".
- Still open from before: L3-06 d) "12 g/kWh" vs the table's 11–12; L1-09 CH₄ check; L2-09 significant-figure reason.

## Checked
- Hash 1ae08c26ebef27dc at the start and the end.
- Diff: L2-10 lost its Fingrid rows and parts d)/e) (merged into a one-sentence d); L2-11 lost its hydro, nuclear, consumption and export rows and the old c)/d). No remaining part asks for a removed datum. Task, data caption, Annettu and Kysytty agree part by part.
- Recomputed in one script with my own formulas: L2-10 Poland 588,6 · 5,0 = 2943 g → 2,9 kg (answer 2.9 kg, ±2 %), Finland 287 g, Sweden 176 g, ratio 588,6 : 35,26 = 16,7. L2-11 wind shares 59,7 / 53,4 / 50,7 %, emissions 98 / 137 / 150 g (answer 150 g), coal comparison 8200 : 150 ≈ 55. All agree with answers.py and the solutions.
- L2-10 d) model answer: the factor covers only greenhouse gases and is a yearly mean; land use, nature, waste and safety are separate.
- L2-11 b) significant figures: three from 15,0 g/kWh, with 10 kWh set by the task as exact. This is right under the house rule.
