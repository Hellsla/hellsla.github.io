VERDICT: PASS
CONTENT-HASH: cd578eb05aa33728

## Blocking

## Polish
- inquiry.json:317 (tarkistus-1) — the correct option names 90 %, but the prompt gives no threshold, and the lesson says "valitulla todennäköisyydellä, tavallisesti 90 %" — write "esimerkiksi 90 %:n" in the option or name the 90 % boundary in the prompt (C).

## Checked
- One script, my own formulas: 3d→2p 1,8889 eV, 656,47 → 656 nm; 2p→1s 10,2 eV (3,1–6,4 × visible); n², 2n²; siirto 2700 (σ ≈ 39); virhe 18; exit ticket N 1s² 2s² 2p³.
- Own integration: 1s 90 % radius 0,1408 nm; 2s R = 0,483 nm, gap 0,0961–0,1177 nm; 2p tip 0,483 nm; radial peaks 0,0529 / 0,277 / 0,212 nm (model answer "0,2–0,3"); 5,3 % inside the 2s node.
- sim.js replicated in Python (mulberry32, 1s sampler, grid threshold): seeds 1–4 give 8, 9, 9, 10 of 10 and 918, 901, 908, 903 of 1000 (82 outside), as the feedback in ennuste-1 quotes; R = 0,140 nm.
- Samplers right: Gamma(3, ½) → r²e^(−2r); Gamma(5,1) with μ = ∛(2u−1) → r⁴μ²e^(−r); 2s inverse CDF. Constant-density boundary, d > t, binProb norms ¼, 8, 24.
- simState gives k, out, frac, rpeak, R. koe-1 varies only N; koe-2 varies only orb.
- The limits are stated (see-through projection, measurement not this direct, dashed line = expected count).
- Each prediction has one correct option, with correct distractor feedback. The binomial (8–10 inside in 93 % of N = 10 series) backs "vaihtelee selvästi".
- Cloud figure: 902/1000 blue, max projected r 0,1397 nm, circle 0,141 nm on the 0,1 nm bar (to scale). Energy-level figure to scale.
- Theory: n − 1 nodes; more nodes → higher energy (hydrogen; same shape otherwise); amplitude² as probability per volume; 3d→2p = 3s→2p in hydrogen. All in the FY8 scope.
- Glossary, summary, misconception box, tarkistus-4 and the sim boxes are consistent (90 % threshold, no orbit, no smear).
