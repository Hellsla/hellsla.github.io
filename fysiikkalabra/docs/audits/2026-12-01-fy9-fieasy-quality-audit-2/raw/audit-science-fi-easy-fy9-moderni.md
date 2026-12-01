VERDICT: PASS
CONTENT-HASH: 3636de61f06855aa

Audit (science, full) of fi-easy fy9-moderni: unit.md, inquiry.json, teacher.md, sovella/tasks.json, solutions.md, answers.py. Physics also checked against NOTES §12 (Selkeä suomi must not change the physics) by comparing with content/fi/units/fy9-moderni.

## Critical
None.

## Major
None.

## Minor
1. unit.md:166 (B, definition): $\Delta m$ is defined as the reaction's mass difference ("se massa, joka häviää reaktiossa"), and the same sentence block then gives $E_\text{B} = \Delta m\,c^2$ with no separate definition of the mass defect (nucleon masses minus nucleus mass). A reader can take binding energy to be reaction energy. The same wording is in fi.
2. unit.md:11 compared with the `fotonit` figure (aria label and brackets): the text says nuclear levels "ovat miljoonia elektronivoltteja", but the figure says they are of the order of keV to MeV and marks a 662 keV gamma. The two disagree slightly (inherited from fi).
3. teacher.md:33 (consistency): "Kaikki aineistot ovat keksittyjä esimerkkejä" is wrong for s7. Its data are real (Yle/LLNL: 3,15 MJ, 2,05 MJ and about 300 MJ), and s1 marks its constants as real.
4. sovella/tasks.json:1117/1123/1160 compared with unit.md:166–168: in s8, μ is called "vaimennuskerroin", but the theory calls it "heikennyskerroin". It is one quantity under two names.
5. Significant figures differ between solution and rubric. s6 a/b solutions.md:391/401 say three significant figures (37,2 %, 1,34·10²⁰, 1650 kg, 1,51 kg), but the rubric units_precision (tasks.json:797, 844) gives two (37 %, 1,3·10²⁰, 1,7·10³ kg). s2 b (tasks.json:257) writes "d ≈ 100 Mpc, kaksi merkitsevää numeroa", but 100 is ambiguous and the solution writes 1,0·10² Mpc.
6. solutions.md:314 (s4 b, C/B): "Kun ikkunat ovat kiinni, radonia hajoaa yhtä paljon kuin sitä tulee sisään" leaves out the radon removed by ventilation and leakage. Steady state is inflow = decay + ventilation. The rubric gives the right picture.
7. inquiry.json:185 (aineisto solution): "Taulukosta: … 5,5 mm" is wrong. The value is given in step 3 of the text, not in the table.

## Checked
- One script (scratchpad chk.py) recomputed every numeric answer from the task text with my own formulas. All 27 answers in tasks.json match within tolerance: s1 1,873 pm / 1048 Bq/kg / 0,0681 mSv / 0,327 ng; s2 656,5 nm / 7080 km/s / 101 Mpc / 497,6 nm; s3 least-squares fit h = 6,611·10⁻³⁴, f₀ = 5,435·10¹⁴, residuals ≤ 0,015 V, the read-off points agree; s5 fit 153,1 s, two-point 150,8 s, no background subtraction 157,1 s, group's interpolation 166,3 s; s6, s7, s8 and s9 all agree.
- Inquiry numbers: 5,79 mm (with mistakes 4,09 and 6,17), and the Al correction to 5,50 mm; 0,01908 nm; 2701 a (with mistakes 10470 and 3192); 3,270 MeV (with mistakes 942,8 and 5,24·10⁻¹³ J); 16 µSv/h; 57,8 ng (with mistakes 115,4, 40,07 and 1,832·10⁻⁶); laser 1,34·10¹⁶ s⁻¹; n-decay Q 0,79 MeV; radon 0,42 %.
- Each part's criterion points add up to its points. Task totals are 15/15/20/15/15/15/15/13/13 = 136, which matches teacher.md.
- Every choice item has exactly one correct option, and the distractor feedback is right.
- Figures: the `fotonit` log axis (1,9 eV, 12,6 eV, 60 keV and 662 keV at the right x positions) and the `puolitus` curve (½, ¼ and ⅛ placed correctly) are to scale.
- NOTES §12: every answer value and model statement agrees with the fi version. The Selkeä suomi splitting changed no physics, and every finding above is inherited from fi.

## Scores (1–5)
- Definitions 4
- Models and conditions 5
- Causality 5
- Quantitative 5
- Simplifications 5
- Internal consistency 4
- Assessment 5
