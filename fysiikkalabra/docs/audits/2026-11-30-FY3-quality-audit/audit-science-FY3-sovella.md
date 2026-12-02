VERDICT: FAIL
CONTENT-HASH: 2bcc336fe1b09523
Mode: audit (full)

## Blocking
- Major (B) — content/fi/FY3/sovella/solutions.md:209 (fy3-s3 d, model answer). The text says "*Koko aika vietetään 15,0 m:n syvyydessä.* Laskeutumisen ja nousun aikana … ilmaa kuluu vähemmän, joten tältä osin aika on pidempi". Part c asks how long the diver can stay *at 15,0 m*, and the ascent begins at 50 bar, so it uses the reserve. The air breathed during the descent comes out of the 200→50 bar supply, so the time at depth is *shorter* than 36 min. Only the total dive time is longer. The model answer, and the rubric that grades against it, gives the wrong direction for the asked quantity. — Write: "Laskeutumisen aikana kuluu jo osa ilmasta, joten 15 m:n syvyydessä vietettävä aika on hieman laskettua lyhyempi (koko sukelluksen kesto voi olla pidempi)."

## Polish
- Minor — fy3-s3 a (tasks.json:294; solutions.md, s3 a). The task does not say what temperature the 4,0 cm³ bubble has at the bottom. The rubric gives a point only for "kupla on ympäröivän veden lämpöinen", but an exhaled bubble starts near 37 °C (that start gives 9,3 cm³). — State "kupla on jo ympäröivän veden lämpöinen", or add a Hyväksytään myös line.
- Minor — solutions.md:148 (s2 c). The significant figures are justified "kuten … ajassa 20 min", but a time span the task sets is exact (house rule P7). — Name 0,80 as the limiting value.

## Checked
- One script recomputed every number. s1: model slope 0,860 K/min → 240 W (the solution's tangent 0,85 gives 237 W); η 0,59; chord 0,425 K/min → 119 W, loss 118 W; equilibrium ΔT ≈ 61 K. s2: 117,0 °C; 0,127 kg (0,130 with r at 117 °C); 3,15 %; 43 g ≈ 73 l of steam. s3: 248,15 kPa; 10,32 cm³; 14,74 l; 725 l; 36,3 min; 89 min; warming factor 1,11.
- The s2 table values are the saturation temperatures of water. 169 kPa at 115 °C agrees with the exam.
- Every rubric adds up to its part's points (s1 15, s2 15, s3 15). Each criterion asks only what its part gives and asks.
- The safety wording matches the guardrails (diving: never hold the breath, breathe normally; pressure cooker: open only after the pressure has fallen).
- s1 e and s3 d bullets 1 and 3 have the right directions, and s1 e covers falling irradiance.
- Scope: Q = cmΔT, Q = rm, η, pV = nRT, hydrostatic pressure and Boyle's law are all FY3; no FY4 physics.
- The data labelled `example` is declared as computed from a model; nothing is presented as measured.

## Scores
- 1 Physics and mathematical correctness: 3. Every number recomputes, but one model-answer direction holds only for an unstated reading of "aika".
- 6 Internal consistency (physics): 4. Solutions, rubrics and answers.py agree with each other and with the FY3 exam data.
- Findings: Critical 0, Major 1, Minor 2.
