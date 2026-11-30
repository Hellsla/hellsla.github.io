VERDICT: PASS
CONTENT-HASH: 0966d098aee02946

## Blocking

## Polish
- inquiry.json simulaatio.model, voyager-malli; sim.js — the model uses $d_0 = 119{,}0\,\text{AU}$ (Burlaga ym. 2019), but the course scope note gives 119,7 AU. The lesson's own check (142,5 AU from the Sun against JPL's 143,05 AU from the Earth, within 1 AU) is consistent, so this is no error. Tell the teacher, or update the note.
- inquiry.json simulaatio.model — $15{,}341\,\text{km/s}$ is called "ylityksen aikainen arvo", but the brief takes it from JPL's mission status. The difference is under 0,1 km/s; make the attribution match the source.
- lessons/FY1/fy1-2/ — there is no lesson-answers.py. All its numbers were correct when recomputed.

## Checked
- I recomputed every number in lesson.md and inquiry.json in one script, and all are correct:
  - 499 s = 8,32 min per AU; Neptune $4{,}50\cdot10^{9}$ km and 4,17 h.
  - $10^{9}$ km = 6,68 AU = 3340 s; 33,4/334/3340 s.
  - siirto 3,236 AU/a; Mercury 3,22 min; Saturn 79 min; 1,702 m².
  - 7,2 AU per hour, 1212 AU per week, 63 000 AU per light-year.
- Voyager model values match d = d0 + v(t − t0): 142,2 AU / 19,7 h on 1.1.2026; the table rows 119,0/131,9/144,9/157,8 AU with km and h. The solar slowing over 2018–2026 is about 0,08 km/s.
- A script comparison with the Finnish inquiry.json gives the same structure, the same correct flags, the same experiment setups (initial, locked, vary, measure), the same numeric answers and mistakes, and the same numbers in every text.
- The simplified wording keeps the physics:
  - derived quantities are "kertomalla ja jakamalla";
  - the numerical value changes "päinvastaiseen suuntaan";
  - the Kibble caption no longer names Planck's constant, but is still correct;
  - solving for t is explained correctly.
- Definitions are correct: quantity and unit, the seven SI base quantities, the prefixes, the light-year as a length, AU and ly as non-SI units defined in metres.
- Significant-figure rules agree with the guardrails; the scale table, H atom and proton sizes, and the unit-check section are right.
- Worked example: symbolic first, three figures justified, a real reasonableness check.
- Every choice item has exactly one correct option, and each distractor's feedback is correct.
- The shared sim.js implements the stated model, and its limits are stated in the model box.
- Exit ticket correct (4200 m, 500 µm).
