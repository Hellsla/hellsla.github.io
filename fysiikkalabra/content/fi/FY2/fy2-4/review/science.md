VERDICT: PASS
CONTENT-HASH: 79d96816f2860c14

## Blocking

## Polish
- inquiry.json check-patteri, wrong option "Noin 50 %" feedback — "johtojen lämpeneminen on hyötyä" holds only for wiring inside the room. Heating of grid wiring before the plug falls outside the heater's system boundary. — Say "patterin ja sen johdon lämpeneminen huoneessa".
- inquiry.json koe-1 intro — "lukittu …, koska todellisen moottorin hyötysuhde riippuu kuormasta": the model's η is constant, so the lock changes nothing in the model. The model box already says this correctly (C, not a finding). — Could read "koska mallin vakio hyötysuhde vastaa vain tätä kuormaa".
- assets/sims/fy2/fy2-4/sim.js:856–881 — 'Laite', 'Nopeus', the speed names, the slider labels, the readout templates and the note are literals. lang/fi.json `sims.fy2-4` already has keys for all of them (otettu_teho, hyotysuhde, tehot, energiat, nuolet …). This is not physics, but the English and S2 pages would show Finnish. — Use `__()`.
- lesson-answers.py:783 comment — says "333 %", but the error-spotting item's student writes "3,3 = 330 %". The two agree to the student's rounding, so this is cosmetic.

## Checked
- One script recomputed all 32 lesson-answers.py values with my own formulas (`/tmp/claude-0/s/633445622511/scratchpad/recompute.py`). All match. It also checked the distractor numbers: ennuste-1 60 % gives 24 kW of losses; ennuste-2 60 % gives 24/16 W; the exit ticket gives 70 %/150 J and 50/150 W; virhe's heat 5,6 W; siirto mistakes 1250 W and 15 000 W; tarkistus-2 mistakes 20 % and 125 %.
- Definitions: η = E_a/E_o = P_a/P_o with "tasaisella teholla" stated, E_o = E_a + E_h, and the limit sentence follow the guardrail wording. The heater is about 100 %. Useful output is defined by the device's purpose. "lämpöenergia" is allowed in FY2.
- The table's typical values are rounded and labelled as such, with load dependence stated (petrol engine low load, electric motor near rated power). The luminous-flux caveat for lamps is given (C).
- Figures: the lamp Sankey (100/5/95 J) and the pair (60/3/57 W, 10/3/7 W, input arrows 6:1) match their numbers. The option figure at 40 W is a qualitative split.
- Worked example: solved symbolically first, conversions right, 36 kJ with 2 s.f. justified, and the reasonableness check is a real check.
- Simulation: the code diff of 30460cd525 changes only drawing and decoration. `split()` implements P_a = ηP_o, E = Pt and arrows scaled 100·η px. Its limits (constant η, steady power, panel reflection) are stated in `model`.
- koe-1 and koe-2: the initial values lie on the slider grids. The screenshots show simState at 60 kW / 40 W giving 600/150/450 kJ and 400/20/380 J. Each setup varies only t, and the measured keys exist.
- Predictions: exactly one correct option each, at 25 % and 5 %, consistent with the sim's model values. Every distractor's feedback is right.
- Checks: virhe, tarkistus-1, check-patteri and tarkistus-2 each have exactly one correct option or answer. The explain model answers and the exit ticket agree with the theory.
- Scope: the lesson covers one device's efficiency, with no chain products, no heat-engine cycle and no Carnot limit (FY3 kept out).
