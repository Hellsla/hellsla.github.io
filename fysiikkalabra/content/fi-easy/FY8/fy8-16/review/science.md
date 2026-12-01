VERDICT: PASS
CONTENT-HASH: a18ad43328233c12

## Blocking

## Polish
- lesson.md:288 — "Todellisissa mittauksissa pisteet eivät ole täsmälleen samalla suoralla" is stated as an absolute (guardrail "Fits": write *yleensä*). The koe-1 solution already says "eivät yleensä ole". — write "eivät yleensä ole".
- inquiry.json:40 — "Ionisoiva fotoni voi olla minkä energinen tahansa" leaves out the threshold. — "Ionisoivan fotonin energia voi olla mikä tahansa ionisaatioenergiaa suurempi".
- lessons/FY8/fy8-16/lesson-answers.py:29 — the comment says fit-H0 is 69,7, but the code gives 69,83. The koe-1 solution and sim-spec say 69,8. — correct the comment.
- inquiry.json:88 — the pending text names "Teoriatiivistelmän". The stage is now called Teoria. — "Teorian kohdan".
- inquiry.json:103 — "eikä hylkii" (language). — "eikä hylji".

## Checked
- One script recomputed every number from its data with my own formulas, side by side with lesson-answers.py: the eight model galaxies (v, z), LSQ fit through the origin 69,83, hook 669,4/495,8 nm, worked example z = 0,035045, v = 10 506 km/s, H0 = 70,04 (3 s.f. justified by 23,0 nm and 150 Mpc), 1/H0 = 1,397·10¹⁰ a, siirto 86,0 → 86 Mpc and all three mistake values (84,3; 8,6·10⁴; 6020), the virhe distractor (1,4·10¹³ a), tarkistus-2 72 (the LSQ of T2 is 72,4, so the drawn line is fair; age 13,6·10⁹ a). All agree.
- CMB: 3000/2,725 = 1101, Wien peak 966 nm → 1,28 eV, /1100 → 1,2·10⁻³ eV, 1,06 mm. The recombination mechanism (too few photons above 13,6 eV, fewer free electrons, Thomson scattering stops) is correct. BBN Y = 2/8 = 25 %. Planck 2018 gives 4,9 / 26,2 / 68,9 %.
- Figure "spektri": all eight line positions match λ0 and 1,05·λ0 on the 400–720 nm scale. Figure "hubble": all eight points and the line (70) and the dashed reading (200 Mpc, 14 000 km/s) are to scale. Figure "alkuaineet": He-4 at 7,07, Fe-56 at 8,79, Ni-62 at 8,79 MeV, checked from atomic masses. The timeline (9,2 = 13,8 − 4,6 Ga) and composition bar are to scale.
- sim.js implements the stated model: v = 70d + own motion, z = v/c, λ = λ0(1+z), wave stretch 1+8z (the box says eightfold), linear map scale, H0 slider 40–100, readout 1/H0. Its limits (invented values, small z, distances assumed known) are stated in the model box.
- koe-1: the initial state galaksi 1 with H0 = 50 is right. Varying galaksi isolates d. simState gives d, dlam, z, v. The numeric 70 ± 7 % covers a fit by eye. The mistakes 50 and 1/70 are right. The above/below-line claim matches the signs of the own motions.
- Exactly one correct option in kertaus, ennuste-1, ennuste-2, virhe and tarkistus-1. Each distractor's feedback has right physics and model values.
- The explain model answers (johtopaatos, kulta) and the exit ticket agree with the theory: the Fe/Ni peak, s/r-process sites, BBN 3–20 min and Coulomb repulsion.
- Causality is correct in the text: space expanding vs Doppler as analogy only, bound systems do not expand, the Hubble-tension statement is correct and the condition z < 0,1 is stated.
- Scope: "maailmankaikkeuden kehitys" plus dark matter and dark energy per the täsmennys. Wien appears only as data.
- Hash recomputed at the start and the end with --lang fi-easy: unchanged.
