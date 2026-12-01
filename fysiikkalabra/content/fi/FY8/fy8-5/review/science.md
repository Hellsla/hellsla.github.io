VERDICT: PASS
CONTENT-HASH: bec3274b604c544a

## Blocking
(none)

## Polish
- inquiry.json:319: the stem of tarkistus-1 does not say which threshold the chemistry book used, but the correct option says 90 %. The theory gives 90 % only as the usual value. Fix: write "valitulla todennäköisyydellä, esimerkiksi 90 %:n" in the option, or put the 90 % into the prompt.

## Checked
- Recomputed everything in one script with my own formulas and compared it with lesson-answers.py. All values agree:
  - worked example 3d→2p: 656,47 nm → 656 nm.
  - tarkistus-3: 10,2 eV; its mistakes 17,0 and 3,4; the 3,1–6,4 × ratio behind "noin 3–6-kertainen".
  - siirto: 2700, with mistakes 5400 and 3000; the stated scatter of a few tens is right (binomial σ ≈ 39).
  - virhe: 18.
  - binomial values for N = 10, and σ ≈ 0,95 percentage points at N = 1000.
- Orbital geometry, from my own integration over r and cos θ:
  - 1s 90 % radius 0,1408 nm.
  - 2s: threshold encloses 90 % with R = 0,483 nm and the gap at 0,096–0,118 nm.
  - 2p lobe tip 0,483 nm.
  - Most probable radii: a0 for 1s, 0,277 nm for 2s, 0,212 nm for 2p (the "0,2–0,3 nm" claim holds).
  - 1s histogram peak is in the 0,04–0,06 nm bin and stays there at N = 5000 (bin probabilities 0,201 vs 0,187).
- Simulation sim.js:
  - Sampling is correct: 1s is Γ(3, ½), 2p is Γ(5, 1) with μ = ∛(2u−1), 2s uses an inverse CDF.
  - The threshold grid, extent, gap and boundary polygons implement the model the lesson describes.
  - I ported mulberry32 to Python: seeds 1–4 give 8, 9, 9, 10 hits inside for N = 10 and 918, 901, 908, 903 for N = 1000, exactly the model values in the ennuste-1 feedback (82 outside).
- simState exposes k, out, frac, rpeak and R at the initial values of koe-1 and koe-2. In both experiments only the varied parameter is free.
- The cloud figure is to scale:
  - The 90 % circle is 58,55 px against a 41,5 px bar for 0,1 nm, i.e. 0,141 nm.
  - 902 blue and 98 grey dots.
  - Every blue dot is inside the circle; 48 grey dots fall inside it, which the caption's see-through note explains.
- The levels figure is to scale (y = 40 + 23,53·|E|).
- Theory: n − 1 nodes in hydrogen; more nodes means higher energy, with the many-electron condition stated (same shape). Also checked:
  - n² orbitals and 2n² electrons per shell, Pauli principle.
  - 3s→2p gives the same line as 3d→2p in hydrogen (fine structure left out: C).
  - The most probable radius equals the Bohr radius and comes from the shell-volume argument; the filling order up to 3p is right.
  - No Schrödinger equation is used; the energy levels are given as data. This stays within FY8 scope.
- Exactly one correct option in each of kertaus, ennuste-1, ennuste-2, virhe, tarkistus-1 and tarkistus-2. Every distractor's feedback is right.
- The model answers of johtopäätös and tarkistus-4 and the exit ticket (N 1s²2s²2p³) agree with the theory and the glossary.
- The worked example works in symbols first and its reasonableness check is a real check: the photon energy lies in the visible range, and 656 nm is the red line of hydrogen.
- CONTENT-HASH was the same at the start and the end of the review.
