VERDICT: PASS
CONTENT-HASH: a152043ee29ee2a6

## Blocking

## Polish
- lesson.md:17, :107 — The lamp "limits its own current" only because its resistance grows when it heats up. The main reason is that the filament has a resistance at all; heating only stabilises the current. `tarkistus-3` names both. Say "langan resistanssi rajoittaa virtaa, ja se vielä kasvaa langan kuumetessa". Not an error.
- lesson.md:173 — The pysähdy answer to "Miksi?" only restates I_k ∝ G. One clause gives the cause: light frees charge carriers at a rate proportional to the irradiance.
- lessons/FY6/fy6-14/lesson-answers.py:103, :108 — The comments say "koe 3" for the component experiment and "koe 4" for the panel. inquiry.json has them the other way round. The numbers are right.

## Checked
- sim.js delta HEAD~1..HEAD: every hunk is drawing code (old line ≥105). The models, `state()`, `IMAX_LED`, the simState keys and the adapter are unchanged.
- My own solver for koe 1 (330 Ω, 2…9 V): U_D is 1,77…1,94 V and I is 0,70…21,4 mA. From 3 to 6 V, I and U_R grow 3,55×, so ennuste-1 holds.
- Koe 4 at 5,0 V: Si 0,71 V and 13,0 mA, red 1,90 V and 9,40 mA, blue 2,87 V and 6,44 mA.
- Panel maximum power point: 27 Ω (continuous 26,8), 4,98 V, 184 mA, 0,918 W. The koe 3 powers match ennuste-2. U_t is 6,00/5,72/5,36 V. η ≈ 15 %.
- Figures: the 10 mA crossings, I_k, U_t and the power rectangle sit at the model's pixel positions. The etuvastus bar gives 6,0 V = 4,0 V + 2,0 V.
- Worked example 200 Ω, 0,080 W, power balance 0,12 W, 18 mA. Etsi virhe 350 Ω and 15,6 mA. Kertaus 200 Ω, pysähdy 150 Ω. Siirto 24,76 W, and its three mistake values are right. Tarkistus-3 2,5 A.
- Each experiment varies only one parameter, and its measured keys are in simState.
- Exactly one correct option in each item, and the distractors' feedback is right. The exit ticket and summary agree with the theory.
- The model's limits are stated: no leakage, no breakdown (≈5 V named), ideal source, constant cell temperature, model values.
- Hash the same at start and end.
