VERDICT: PASS
CONTENT-HASH: b1a896e1400b409c

## Blocking

## Polish
- tasks.json:284 and solutions.md:228 (fy6-k2 c) — "atomien voimakkaampi lämpöliike" and "Kuumassa metallissa atomit värähtelevät". The chapter *Resistanssi ja Ohmin laki* uses metal ions (ionit) (positive ions in a lattice, free electrons between them). Not wrong, but inconsistent with the chapter's model. C, **Minor**. — Fix: "ionien voimakkaampi lämpöliike".
- solutions.md:533 (fy6-k6 e) — "Ero on suurempi kuin etäisyyden epävarmuuden vaikutus, noin 7 % … joten se on todellinen ilmiö". The predicted value also carries the slope's own uncertainty (about 4 % from the 5–12 cm points), so 12 % against 7 % alone is borderline. The trend over 4 cm and 3 cm is the stronger argument, and the text gives it. B, **Minor**. — Fix: add "ja suoran kulmakertoimen noin 4 %:n epävarmuus"; keep the systematic-trend argument as the main reason.
- solutions.md (fy6-k7 e, *Vastaus*) — "yli 120 V:n tasajännitteen kosketus voi ajaa kehon läpi vaarallisen virran" can be read as "below 120 V it is safe", although d says the opposite. **Minor**. — Fix: "riski kasvaa entisestään yli suojajänniterajan".

## Checked
- Recomputed every number in one script: k1 (2R, R/2, 1.5R; 2U/(3R) and U/3; 0.10 kWh against 0.040 kWh = 2.5; $R_\text{s}$ 0.40 Ω and $I_\text{k}$ 4.0 A; 9.13, 7.61, 9.35 and 13.5 A). k2: fit 17.99 Ω, 8.93 and 20.0 Ω, series 0.189 A and 2.61 V by interpolation. k3: 200 Ω, 13.6 mA, ΔU 0.0349 V (1.17 %), 6.2 %, 0.84 mA, 27.3/14.7 mA, 136/73.5 mW, 40/80 %, 11.8–17.6 and 13.2–14.1 mA. k4: 1.375 MV/m, 2.20·10⁻¹³ N, 40.2 km/s, 1.099·10¹⁹ s⁻¹, 0.207 kg/d, 1936 W. k5: 2.115 C, 4.76 J, 3.82 J, 255 s, 3.3/7.5 mA, 7/16 mV/s, 411/542 s. k6: 2.24 mN, $Fr^2$, slope 5.62·10⁻⁶ N·m², 25.0 nC, 6.7/1.7 %, 0.18/2.4 %, 12 % short at 3 cm. k7: 51.2 V, 10.24 kWh, 7.58 kWh, 97.7 A, 114 W, 6.4 kA (327 kW in $R_\text{s}$), 390.6 A, 610/76 W, exact 100 A and 467 A. All agree with answers.py and the text.
- Osa 1: exactly one correct option in each item, and the solutions explain the tempting distractors correctly; the switch, battery and charging figures match the solutions (C is the falling exponential-shaped curve).
- Scope: charging is shown only qualitatively (no exponential formula), there are no capacitor connections, and the diode and LED are treated as components.
- Safety statements are exact: in k7 d the protective-voltage limit is not a licence to touch, and a short circuit before the fuse is not protected; k5's 5.5 V rating is respected.
- Energy wording follows P1 ("muuttuu sisäenergiaksi … siirtyy lämpönä").
- Points: every rubric adds up to its part's points; *Hyväksytään myös* accepts the other valid methods (extreme values, $Fr^2$, log graph, exact $P=(E-RI)I$).

## Scores
- Dimension 1 (physics correctness): 5 — no errors found; models and conditions stated.
- Dimension 6 (internal consistency, physics): 4 — small wording drifts (atoms against ions, one borderline uncertainty argument).
- Findings: 0 Critical, 0 Major, 3 Minor (1 B, 2 C).
