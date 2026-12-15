VERDICT: PASS
CONTENT-HASH: a1971e8760d9ba93

## Blocking

## Polish
- lesson.md:287 — "Kappale, joka on kevyempi kuin neste, nousee": "kevyempi" sounds like the weight idea that Yleinen virhekäsitys (line 386) rejects. Fix: "Kappale, jonka tiheys on pienempi kuin nesteen tiheys, nousee" (and "tiheämpi" in the sentence before it is already right).
- lesson.md:244 — density is described as "kuinka paljon nesteen tietty tilavuus painaa ($\text{kg/m}^3$)". This mixes up weight and mass in a chapter about weight. Fix: "kuinka suuri massa nesteen tai kaasun tietyllä tilavuudella on".
- inquiry.json exp-4, correct option — "kun kuutio on vain osittain veden alla" is about mercury. Fix: "osittain elohopean pinnan alla".
- lesson.md:160 (figure "ydin", left and right panels) — a velocity arrow is drawn but there is no resistance arrow. In the rising panel (described as "heti vapautuksen jälkeen", so $v = 0$) this goes against line 287. Fix: either drop $\overline{v}$ from the rising panel or say in the caption that the moment shown is just after release, when the resistance is still negligible. This is a C-level simplification, so it is not blocking.

## Checked
- Recomputed every number in one script with my own formulas, and they agree with lesson-answers.py: the weights 4,41 / 9,00 / 26,5 / 76,5 N; noste 9,81 N; $F_\text{p}$ for pine −5,40 N; $N$ for steel 66,7 N; steel in mercury 57,6 % (133 N fully under); aluminium half under 4,91 N; worked example 0,640 and 6,40 cm; check-2 0,320 dm³; check-3 2,65 / 0,981 / 1,67 N; siirto 288 kg; a person in air 0,886 N vs 687 N; iceberg 917/1020 ≈ 0,90; ρg = 9,81 kPa/m.
- Figures are to scale: in "ydin", $F_\text{noste}/G$ is 0,369 for aluminium (1000/2700 = 0,370) and 0,60 for the rising wood; the floating cube is 60 % under. In "kaava" 60 %, in "esimerkki-tulos" 64 %, and the equal arrows in "esimerkki" are equal.
- check-1 option figures: one correct diagram, and each distractor has exactly one error (noste missing, noste longer than G, an invented upward $\overline{F}$). Each feedback is right.
- check-3 model: $G$, $F_\text{noste}$ and $T$ act at the right points, $T + F_\text{noste} - G = 0$, and the magnitude criterion fits $T > F_\text{noste}$.
- The predictions each have exactly one correct option, and the distractors' feedback is right. pred-3's pressure-difference feedback is correct.
- Experiments: exp-1 holds the cube fully under at 15 cm with a 10 cm side, varying only the material. exp-2 and exp-4 read the settled keys `FnS`, `VsS`, `fracS`, `NS`, which simState sets only once the cube has settled. exp-3 varies only depth with aluminium held, so the measured `Vs` and `Fn` are as claimed.
- sim.js implements $F_\text{noste} = \rho_\text{neste} A h_u g$ from the submerged height, never from the cube's density. The free cube follows $m a = G - F_\text{noste} - c v$ and settles at $\rho_k L/\rho_n$; on the bottom $N = G - F_\text{noste}$. Its limits (wide tank, model resistance, no added water mass, no air noste) are stated in `model`.
- Archimedes' derivation (the fluid-block argument), the helium balloon at the ceiling ($F_\text{noste} = G + N$), the ship's average density, and the floating condition $\rho_k < \rho_n$ are all correct. The conditions for the fourth misconception are stated.
- Exit ticket and johtopäätös model answer agree with the theory and the model values.
- Scope: FY4 noste slot (B 321). No later-course physics.
