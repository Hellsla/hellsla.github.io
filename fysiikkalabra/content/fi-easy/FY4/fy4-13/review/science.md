VERDICT: PASS
CONTENT-HASH: f220434b272c21cd

## Blocking

## Polish
- lesson.md:302 (Tiivistelmä), also :295 and exit-ticket.json question 1 — "vaikuttavat eri kappaleisiin. Ne eivät ole voima ja vastavoima": a force and its reaction also act on different bodies, so this alone is no reason; the summary leaves out the real one — "kuuluvat eri vuorovaikutuksiin (lanka–kärry ja lanka–punnus), joten ne eivät ole voima ja vastavoima".
- inquiry.json:113 (sim `howto`) — values "näkyvät heti, myös ennen käynnistystä": a cart held still has T = m₂g (the lesson says so), yet the sim shows T = 3,27 N at t = 0 — say they are the values after release.
- lesson.md:10 — "Jos väkipyörä liikkuisi, kiihtyvyydet eivät olisi yhtä suuret": true for an accelerating pulley, not for one moving at constant velocity — "Jos väkipyörä kiihtyisi".
- lesson.md:14, picture `tilanne` — measured G₁ : G₂ : T ≈ 157 : 108 : 57, so the cart gives a ≈ 0,36g and the weight a ≈ 0,48g; the order is right and no scale is claimed — draw G₂ at about 80 and T at about 53 (masses 1,0 and 0,50 kg).
- inquiry.json:427, check-1 feedback — "kokonaisvoima on paino miinus jännitysvoima" gives the lighter body's net force the wrong sign (it is T − G₁, upwards) — name both bodies.

## Checked
- Hash the same at the start and the end.
- 27 values (worked example, experiments, data task, transfer, checks, common mistakes) recomputed by solving each pair of equations of motion as a linear system: all agree with lesson-answers.py and the text.
- Formulas, signs and conditions (light inextensible string, light frictionless fixed pulley, no friction or air resistance); scope FY4.
- Etsi virhe picture: N and G₁ now equal (173 and 175 px), the arrow G₂ half of G₁; exactly one error, G₂ on the cart.
- Picture `atwood`: T₁ = T₂, G₂ = 2G₁, T ≈ 1,33G₁, consistent with one acceleration g/3 for both bodies.
- Figures `pulkat` (T/F = 3/8 = m₂/(m₁ + m₂)) and `esimerkki` (12 units/N) are to scale.
- Force diagrams: forces, directions, starting points and names right; v and a outside the bodies; no third-law pair on one diagram.
- Every choice has exactly one correct option; distractors are wrong.
- sim.js implements the model in both situations, m₁ > m₂ included; experiments lock `tapa` and `m2` and vary only `m1`.
- Solutions: symbols first, rounding reasons sound, rounded answers inside the tolerances.
