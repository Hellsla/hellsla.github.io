VERDICT: FAIL
CONTENT-HASH: ae032786194f55cd

## Blocking
Both are in solutions.md, both are single-sentence fixes, and the fi source (content/fi/FY7/koe/solutions.md) says the same.

1. **A, fy7-k1 e).** Air drag depends on speed, and the magnet falls much faster in the plastic tube, so the drag is not the same.
   NYT: "Ilmanvastus on kummassakin putkessa sama."
   UUSI: "Ilmanvastus ei selitä eroa. Se ei riipu putken aineen tiheydestä, ja hitaasti putoavaan magneettiin vaikuttava ilmanvastus on pieni."
2. **A, fy7-k2 b) Järkevyys.** The task's table gives r = 66 mm at 240 V (theory 65 mm), which is not about 6 cm.
   NYT: "Ratasäde on $\approx 6\,\text{cm}$, kun jännite on $240\,\text{V}$."
   UUSI: "Ratasäde on noin $6{,}6\,\text{cm}$, kun jännite on $240\,\text{V}$."

## Polish
- k1 e): NYT "ja nopeus pysyy vakiona" -> UUSI "ja nopeus on lyhyen alun jälkeen lähes vakio".
- k2 d) Periaate: the magnetic force is perpendicular to the velocity and the field at every angle. Delete ", kun nopeus on kohtisuorassa kenttään".
- k3 a) Järkevyys: NYT "noin kymmenesosa voltista" -> UUSI "muutama kymmenesosa volttia" (the result is 0,30 V).
- k3 d): the rubric asks for "tekee negatiivista työtä", which the model answer never says. NYT "Oikeassa tilanteessa magneettinen voima vastustaa liikettä." -> UUSI "Oikeassa tilanteessa magneettinen voima vastustaa liikettä ja tekee negatiivista työtä."

## Checked
Read in full: tasks.json, solutions.md (the packet text is identical to the files; graphs seen as images), figures.json, figures.py, answers.py. Looked at all 4 rendered figures.

Computed with my own script:
- k1 d, h, i. The other k1 items were judged by reasoning; each has exactly one correct option.
- k2 a–c: squares, error bars, fit 1,74e11 C/kg, graph reading 1,72e11 C/kg, own scan of the steepest and shallowest lines (1,68 and 1,85e11 C/kg, ±0,084e11 C/kg).
- k3 a, c, and the power balance in d.
- k4 a–c.
- k5 a–c: three grating constants and their uncertainties, k_max = 6.
- k6 a–c, and the transformer-loss figures in c and d.
- k7 b–e: fit, deviation 4,8 %, uncertainties, 9,47 µm, 5269 K, 0,78 µm.

All other printed values agree. Judged by reading: k2 d, k3 b and d, k4 d, k5 d, k6 d, k7 a. Points and criteria sums are right (20; 4 × 15; 2 × 20). Scope is FY7. Invented data are marked.
Not read: the fi exam, except a search for the Blocking and Polish sentences.
