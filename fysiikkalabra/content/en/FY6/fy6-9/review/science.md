VERDICT: PASS
CONTENT-HASH: b19e65e1df4f95a9

## Blocking

## Polish
- lesson.md:200 — the `kaavat` name "work done by an electric field" is attached to the stored energy of a battery, W = UQ; the student may read it as the battery storing field work. It is MAFY's name for the formula, so it can stay, but the line under it could say that here U is the nominal voltage (the line already does) and that W is the energy delivered as Q passes through U.
- lesson.md:336 / inquiry.json koe-3 — "only the part given by the source voltage is stored" leaves out entropic and side-reaction heat. This is a fair simplification (C), and the sim's "Assumptions of the model" box already calls the model simplified.
- inquiry.json virhe, third option feedback — leaving out R_s changes the current by 14 %; "about 15 %" is fine. "About 14 %" would match lesson-answers (4.57 A against 4.0 A).

## Checked
- I recomputed every number in one script. The sim cell (E from 3.40 V to 4.20 V linear, 2.0 Ah, R_s = 0.10 Ω) was integrated numerically, independently of the closed form, and agrees: koe-1 gives 2.2 / 1.475 / 0.988 / 0.663 A and 0 / 45 / 76 / 96 %; koe-2 gives −0.88 / −0.08 / 0.32 / 1.12 A; koe-3 gives t_full 2.01 / 1.37 / 0.866 h, W_ch 8.8 / 9.2 / 10 Wh and η 86 / 83 / 76 % with 7.6 Wh stored each time.
- Energy-flow figure: 9.0 Wh in, 7.6 Wh stored, 1.12 Wh in the charger and wires and 0.28 Wh in the battery (R : R_s = 4 : 1), η ≈ 84 %. The arrow widths are roughly proportional.
- Potential graph: I = 2.2 A, drops 0.88 / 0.22 / 3.40 V, terminal voltage 3.62 V. The vertical scale is correct (41 px per V). The capacity graph is to scale: 0.50 A for 4.0 h = 2.0 Ah.
- Worked example (2.0 A, 3.90 V, check from the charger side, 16.8 A = 8.4×), virhe (4.0 A against 35 A), siirto (1.68; mistakes 2.5, 2.4 and 1.75 are distinct and outside the tolerance), tarkistus-2 (6.0 A; mistakes 48 and 7.2), kertaus, exit ticket (9000 C), phone 19.3 Wh, cell 222 Wh, 37 Wh against 45.6 Wh, 12 : 3.7 = 3.24.
- Every prediction has exactly one correct option, and each distractor's feedback cites the right model values and names the actual mechanism (E grows; R_s stays constant in the model).
- Experiments: each one locks all non-varied parameters, and simState gives I, E, soc, tFull, Wlat and eta at the stated setups.
- sim.js implements I = (U_ch − E)/(R + R_s) with E = E0 + kq, the exponential x(t), a full-charge cut-off, empty-cell protection, W_batt = ∫E dq and the losses split in proportion to the resistances. The model box states its limits: linear E, no diode, real chargers are CC-CV.
- Current directions: in the purku-lataus figure, the charging-circuit figure and the sim, the current runs inside the battery from + to − while charging and from − to + while discharging.
- The theory, summary, glossary, model answers and tarkistus-1/-3 agree. The battery is neutral and stores chemical energy, not charge; losses are worded as internal energy transferred as heat.
- Scope is within the FY6 contents "akut ja akun latauspiiri" (batteries and the battery charging circuit). The exponential is only in the sim's code, not taught.
- Hash at start and end: b19e65e1df4f95a9.
