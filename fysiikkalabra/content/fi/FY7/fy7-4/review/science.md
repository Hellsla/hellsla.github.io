VERDICT: PASS
CONTENT-HASH: 6a18abcd9e48b83e

## Blocking

## Polish
- inquiry.json tarkistus-3 model — "joten kela ei liikkuisi": a uniform field gives the closed coil no net force, but a field across its axis would still give a torque — "joten kelaan ei kohdistuisi kokonaisvoimaa eikä se liikkuisi akselin suuntaan" (the lesson's "kelaa ei työntäisi mikään" is already right).
- inquiry.json check-1 correct feedback — "puolen kierroksen jälkeen takaisin" does not match the theory and the pysähdy, where the forces turn the loop back once it passes the position perpendicular to the field — "kun silmukka on ohittanut asennon, jossa se on kohtisuorassa kenttää vastaan, voimat kääntäisivät sitä takaisin".
- lesson.md "Kahden virtajohtimen välinen voima" — B₁ = μ₀I₁ : (2πr) holds for a long straight wire, and that condition is not said here — "Kahden pitkän rinnakkaisen virtajohtimen …".
- lesson.md Kaiutin, last sentence — "muuttuu … sisäenergiaksi": the guardrail wording goes on "joka siirtyy lämpönä ympäristöön". Optional.

## Checked
- The diff since main (`git diff origin/main`) changes only how sim.js draws: background gradient, table and shadows, shaded stand, scale and pole pieces, layered copper wire, white edges on field lines and arrows. `state()`, the force sign, simState, the adapter, the controls, the label positions and the texts are unchanged.
- Before and after captures (alku, a0, I4-a90, I-neg-a45; 390 and 1280 px): the readings, arrow directions, ⊙/⊗ symbols and α arc are identical. The new shading hides no label or arrow. At α = 0 the reading is 245,30 g and no force is drawn. The I4-a90 state (247,75 g) is 4 A with magnet B, and I-neg-a45 (242,71 g) is −6 A, 45°, magnet B. Both match my numbers.
- One script recomputed every number with my own formulas: pysähdy 0,25 N; the example 4,90 m and 6,98 ≈ 7,0 N, about 70 × a 10 g weight; kertaus 10 / 5,0 µT; the sim's 247,75 / 242,85 g and Δm 2,45 / 1,22 / 1,22 / 2,12 g; F = 0,0240 N and B = 0,080 T; virhe 0,15 (cos 0,26, IlB 0,30); siirto 2,0·10⁻³ T and 0,60 N, mistakes 0,0060 / 3,77 / 0,30, about 60 g and 40 × Earth's field; tarkistus-2 0,20 (0,346, 0,40); exit 0,30 N; the ampere 2·10⁻⁷ N/m. All agree with the text and with lesson-answers.py.
- Directions checked by cross products: swing figure and hand rule, motor (counterclockwise), speaker (both gaps toward the cone), wires (attract/repel), angle figure (into the page), exit ticket 2 (up), and the sim's F > 0 for I > 0 with B from N to S.
- Experiments: koe-1 locks α, magnet and l and varies I. Koe-2 locks I, magnet and l and varies α. The slider steps reach the asked values, and simState gives `lukema`.
- Every prediction and check has exactly one correct option, and every distractor's feedback is right. Scope matches the slot. The model box states the sim's limits.
