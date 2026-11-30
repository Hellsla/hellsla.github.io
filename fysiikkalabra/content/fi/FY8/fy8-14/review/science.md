VERDICT: PASS
CONTENT-HASH: 1fdca8606a23b1d8

## Blocking
(none)

## Polish
- lesson.md:335 — "noin 150 000-kertainen" assumes a 3,3 eV photon, but tarkistus-2 uses 2 eV, which gives 2,6·10^5 — name the reference photon ("violetin valon").
- inquiry.json siirto "Vastaus" — the reason for the figures ("kahden tai kolmen") is vague; by the house rule 300 MBq and 110 min give 772 MBq — choose one and say why (the tolerance accepts both).
- inquiry.json johtopaatos model — "riittävän aktiivisuuden" leaves out the imaging time (decays = activity × time) — add "tai kuvausajan".
- inquiry.json simulaatio `model` — the lines follow the true photon direction and ignore the detector width (about 4,5 cm with 48 detectors) — state it in one clause.
- lesson.md:124 — the tungsten K lines are about 59 keV (Kα) and 67 keV (Kβ) — optional.

## Checked
- Sim diff since b3ee786: only the legend paragraph was removed. The physics, the RNG, the simState keys and the stated limits are unchanged.
- Sim matches lesson-answers.py: seed 73 gives 18,4 / 4,0 / 1,4 / 0 cm and 10 / 5 / 26 / 25,5 %, as the feedback says.
- My back-projection over seeds 1–99: median 4,1 / 1,4 / 1,0 cm at N = 10 / 20 / 50, and 85 % within 1,5 cm at N = 50. This supports "kymmeniä" and the stated variation.
- koe-1 isolates N (kohde and ilmaisu locked); the virhe and osuus keys are in simState.
- Recomputed: TT 80×; Tc 6,3 %; TOF 4,5 cm; pysähdy 6,0 cm; 1/8; 511 keV; example 3,59; virhe 0,054; siirto 772 and its mistakes; f = 1,235·10²⁰ Hz and its mistakes; lead ratio 15; ΔT 6,0 K; Am 1,6 %.
- Interpret table matches XCOM (HVL ratios 6,8 / 2,9 / 2,1; through 20 cm 0,055 / 1,6 / 3,3 %). Exactly one correct option.
- Kontrasti figure is to scale (half and quarter points, curve ends).
- The sädehoito figure, ennuste-3 and the text agree, and the simplification is stated.
- Säteilylaki principles and the 20 mSv/a worker limit are correct.
- All distractors and their feedback, the exit ticket and the tarkistus-3 model are right.
