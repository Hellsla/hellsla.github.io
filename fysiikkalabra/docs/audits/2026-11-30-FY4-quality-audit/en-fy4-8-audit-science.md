VERDICT: PASS
CONTENT-HASH: 83b67c0194da597e

## Blocking

## Polish
- inquiry.json exp-2 question (correct option feedback) and johtopaatos model — "$200\,\text{N} \cdot 45.9\,\text{m} = 9.19\,\text{kJ}$" and "exactly $200\,\text{N} \cdot 45.9\,\text{m}$": the product of the rounded values is $9.18\,\text{kJ}$ (the model's $s = 45.94\,\text{m}$ gives $9.19\,\text{kJ}$); a student who multiplies the readout values sees a 0.01 kJ mismatch next to "exactly" — Minor (A, rounding) — write "$200\,\text{N} \cdot 45.94\,\text{m} \approx 9.19\,\text{kJ}$" or "about"; the same text is in fi and fi-easy.
- inquiry.json pred-1 correct feedback — "it needs twice the kinetic energy to get it moving" leaves out "to the same speed", which is the point of the argument — Minor — "twice the kinetic energy at the same speed".

## Checked
- Recomputed in one script with my own formulas and lesson-answers.py side by side: worked example (924.16 J, 1569.6 J, −645.44 J → −6.5·10² J, 9.90 m/s, 41 %, 27 N vs 314 N), cart 36 J / 6.0 m/s, swing 4.852 m/s and all three mistakes, error task (73.6 J, 43.6 J, 4.2/6.4/5.4 m/s), check-2 14.69 m/s and mistakes 18.79/11.72/215.82, hook 28.0 m/s.
- Sim model rerun: v_bottom 14.007 m/s for 400/600/800 kg and 14.01 m/s on the 45° track; h2 = 10.0 m at F = 0; F = 100 N: s 47.37 m, ΔE −4.74 kJ; F = 200 N: s 45.94 m, h2 7.66 m, ΔE −9.19 kJ, E_mech 39.2 → 30.1 kJ; W = −Fs equals ΔE_mech on every row.
- sim.js: Newton's second law along the track (RK4), energies from state, W from its definition, so ΔE_mech = W is a result; simState gives vpohja, h2, s, dEm at the experiments' values; each experiment locks the other three parameters; the rounded-joint assumption and first-stop rule are stated in model/howto.
- Theory: conditions stated for conservation (only weight works; normal force ⊥ motion), sign of work, W = Fs for one-direction straight motion, displacement vs distance, ΔE_mech = W with W the non-weight work, conservative/non-conservative definitions match the glossary.
- Every choice item has exactly one correct option; distractor feedback names the real reason.
- "palkit" said to scale: 160 − 64 = 96 px, consistent.
- Internal energy wording (no "into heat"), scope inside FY4 central contents.
- Numbers identical to the Finnish lesson, inquiry and exit ticket (script); physics wording matches the Finnish sentence by sentence.

## Scores
- Dimension 1 (physics accuracy): 5 — models, conditions and every number correct; the simulation implements the stated model.
- Dimension 6, physics consistency: 4 — theory, summary, sim boxes and feedback agree; one rounding "exactly" in the exp-2 feedback.
- Findings: both Minor (no Critical or Major).
