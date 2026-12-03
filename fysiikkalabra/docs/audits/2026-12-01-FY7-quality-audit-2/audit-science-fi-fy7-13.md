VERDICT: FAIL
CONTENT-HASH: 880eb21def25b46b

## Blocking
- lesson.md:177 (Esimerkki task) — B, Minor: the task never says the screen is perpendicular to the beam, but stage 2 (line 187) treats "Varjostin on kohtisuorassa säteeseen nähden" as given and builds tan θ = x : L on it. The Mittaus activity and the exercises state this condition; the worked example does not. — fix: add it to the task text, e.g. "Hilasta $2{,}00\,\text{m}$:n päässä on säteeseen nähden kohtisuora varjostin, ja sillä ensimmäisen kertaluvun maksimit …".

## Polish
- lesson.md:94 (figure "white") — In the front view the second-order band runs only violet→yellow, and the overlap zone (from about 21° outward) shows only third-order violet and blue. The second-order orange–red end, which reaches 24,8°, is missing, so a reader may think the k = 2 spectrum has no red. — fix: blend or stripe both orders' colours in the overlap.
- lesson.md:50 (figure "pattern") — Both curves are normalised to 1, so the 8-slit peaks look as bright as the double-slit peaks, while the text calls them "kirkkaita". — fix: alt/caption "kumpikin käyrä suhteessa omaan suurimpaan arvoonsa".
- lesson.md:17 — "Koherentit lähteet saadaan … kahdella raolla" is true only when both slits are lit by the same wavefront (laser, or Young's small source). Line 35 and the exit ticket say so; this sentence could suggest that a lamp shining straight on two slits is enough. — fix: "kun molemmat raot saavat valonsa samasta aaltorintamasta".
- lesson.md:158 (figure "setup") — The alt text and the text give 532 nm (a green laser), but the beam and spots are drawn pink/red. — fix: draw them green, or describe the colour neutrally.
- sim.js readout — "maksimia ei synny, koska $2\lambda > d$" is also shown when 2λ = d (e.g. N = 1000, λ = 500 nm). — fix: "$2\lambda \ge d$".

## Checked
- One script recomputed 45 lesson/inquiry numbers with my own formulas: worked example 647 nm (tan → 660 nm), setup 18,6° / 33,7 cm, white 6,89° / 12,12° and k3-in-k2 overlap, koe-1/2/3 angles and x (all on the 1,80 m screen), mittaus 533 nm with ranges 530–536 and 526–536, every mistake value, siirto 61,45°, tarkistus-2 36,09°. All agree.
- Every prediction, the retrieval item, Etsi virhe and check-1 each have exactly one correct option, and every distractor's feedback is physically right.
- Experiments: each locks the other two parameters, and simState gives theta1, x1 and x2 at the set values. The kmax logic (kλ < d) is strict and correct.
- The model box states perpendicular incidence, a single wavelength, directions only and that the brightness is illustrative.
- Pattern curve shape (8-slit residual ≈ 0,04 at 3,2), setup and white figures are to scale; the young/geometry figures show the right geometry.
- Scope: interference, diffraction, grating and laser measurement fit LOPS FY7; thin films are a separate chapter per the scope notes.

## Scores
- 1 Physics and mathematical correctness: 4. All numbers are right; one unstated geometric condition in the worked example.
- 6 Experimental reasoning (physics): 5. Uncertainty is handled by extreme values and the far-order argument is quantified; model values and example data are labelled.
- Severities: Blocking B Minor; Polish all Minor.
