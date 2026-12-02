VERDICT: PASS
CONTENT-HASH: 23b2d28a5d34c32b

## Blocking

## Polish
- inquiry.json kertaus (all three feedbacks) — the energy is written $E = Pt$, but lesson.md:271 says energy is $W$ in this chapter because $E$ is the field strength. — Write $W = Pt$.
- inquiry.json ennuste-2, last option's feedback — "$5{,}6$-kertaisesti pienempi" is awkward. — "$5{,}6$ kertaa pienempi (lasin $\varepsilon_\text{r} = 5{,}6$)".
- sim.js: the spacing of field lines and charges scales as $1/\sqrt{E}$ and $1/\sqrt{\sigma}$, so the drawn density is only qualitative. This is a fair simplification (C), and the howto says "kuvaa", which fits. No change needed.

## Checked
- Round 1's blocking item is fixed (lesson.md:334). $W = 6{,}75\,\text{J}$ has three significant figures, because $C$ and $U$ have three. $P = 6{,}8\,\text{kW}$ has two, limited by $t = 1{,}0\,\text{ms}$. The text gives the right reason for each. Järkevyys: $3{,}375\,\text{s}$ is rounded up to "vähintään $3{,}4\,\text{s}$", which is the safe side, and the ratio is over 3000. Both are correct.
- Since round 1 only the Tulos line of the lesson changed (commit 6741b0c8d4). The sim, inquiry.json, the figures and lesson-answers.py are as they were in round 1, when they were checked in full (including Playwright on koe-3, koe-4 and koe-5).
- I recomputed every number in one script with my own formulas: C = 88,54 pF; experiments 1–5 (Q, W, C, E, U); worked example (6,75 J, 6750 W, 0,045 C); pysähdy (2,0 mJ, 160 V); virhe (33 840; 0,034 J; 67 680; 2820); siirto (190,35 µJ; mistakes 380,7, 0 and 42,3); tarkistus-3 (11,98 J); exit ticket (1,2 mC); kertaus (4,0 J). All agree with lesson-answers.py and the texts.
- Each prediction and each check has exactly one correct option. Every distractor's feedback gives the right physics and uses the model's values.
- Experiments: the locked parameters isolate the varied one, and simState has every measured key. In koe-3, `lahde` is set last, so the charge is held at the air value.
- Conditions are stated where they are used: the plate-capacitor formula (small gap, gap filled), the "half goes to internal energy" result (constant-voltage source with resistance, not a general law), and the table values (approximate).
- Mechanisms and wording: charging moves electrons, so the total charge stays zero. Polarisation weakens the field. The ½ comes from the average voltage. The heat wording follows P1.
- Scope: charging and discharging only qualitatively, no capacitor connections, breakdown strength included.
- The hash was the same at the start and the end.
