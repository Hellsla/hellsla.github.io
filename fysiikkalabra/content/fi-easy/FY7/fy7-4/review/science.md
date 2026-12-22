VERDICT: PASS
CONTENT-HASH: dab4dc6e74528987

## Blocking

## Polish
- inquiry.json simulaatio `model` — "Vain johtimen vaakasuora alaosa on kentässä" conflicts with the side view: the vertical lead crosses the upper drawn field line (fy7-4-sim-1280.png). The redraw did not change this. The next sentence (the lead forces are horizontal) covers the physics — "Pystysuorat tulojohtimet ovat osin kentässä, mutta niihin kohdistuvat voimat ovat vaakasuoria…".
- inquiry.json check-1 correct feedback — "puolen kierroksen jälkeen takaisin" does not match the theory and the pysähdy, where the forces turn the loop back once it passes the position perpendicular to the field — "kun silmukka on ohittanut asennon, jossa se on kohtisuorassa kenttää vastaan, voimat kääntäisivät sitä takaisin".
- inquiry.json tarkistus-3 model — "Silloin kela ei liikkuisi": the net force is zero, but a field across the axis could still give a torque — "Silloin kelaan ei kohdistuisi kokonaisvoimaa, eikä se liikkuisi akselin suuntaan".
- lesson.md Kaiutin, last sentence — "kelan ja magneetin sisäenergiaksi, eli ne lämpenevät" is right, but it is mainly the coil, and the guardrail wording goes on "joka siirtyy lämpönä ympäristöön".
- lesson.md "Kahden virtajohtimen välinen voima" — B₁ = μ₀I₁ : (2πr) and the old ampere definition need long straight wires, and the text does not say so — "Kahden pitkän rinnakkaisen virtajohtimen …".

## Checked
- The diff since main changes only how sim.js draws: background, table and shadows, shaded stand, scale and pole pieces, layered copper wire, white edges under field lines and arrows. `state()`, the force sign, simState, the adapter, the controls and the texts are unchanged.
- fi-easy sim capture (1280 px): the new drawing shows the same readings (245,30 g), the poles, B to the left and the α arc. The before/after captures are identical in readings, arrows, ⊙/⊗ and α arc, and at α = 0 there is no force.
- One script recomputed every number with my own formulas: pysähdy 0,25 N; the example 4,90 m and 6,98 ≈ 7,0 N, about 70 × the weight of 10 g; kertaus 10 / 5,0 µT; the sim's 247,75 / 242,85 g and Δm 2,45 / 1,22 / 1,22 / 2,12 g; F = 0,0240 N and B = 0,080 T; virhe 0,15 (0,26; 0,30); siirto 2,0·10⁻³ T and 0,60 N, mistakes 0,0060 / 3,77 / 0,30, about 60 g and 40 × Earth's field; tarkistus-2 0,20 (0,346; 0,40); exit 0,30 N. All agree with this text and with lesson-answers.py.
- Directions checked by cross products: swing figure and hand rule, motor (counterclockwise), speaker (toward the cone), wires, angle figure (into the page), exit ticket 2 (up), and the sim's F > 0 for I > 0 with B from N to S.
- The added explanations are correct: johtavuuselektronit, homogeeninen, säteittäinen, μ₀ as a constant (nearly the same in air), and inertia keeping the loop turning.
- koe-1 and koe-2 each isolate their parameter, and simState gives `lukema`. Every prediction and check has exactly one correct option, and the distractors' feedback is right. Scope matches the slot.
