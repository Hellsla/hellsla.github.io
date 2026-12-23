VERDICT: PASS
CONTENT-HASH: 41f98b1f6aaa43ad

## Blocking

## Polish
- solutions.md fy6-s1, Yleisiä virheitä: "$R_\text{s}$ laskee $U : I$ yksittäisestä mittauksesta" — write "$R_\text{s}$ lasketaan suhteena $U : I$ yksittäisestä mittauksesta".
- solutions.md fy6-s2 d, Kysytty: the lamps' voltage is missing, although the task asks for it.
- tasks.json fy6-s3 source_note: say that the 5,0 m/s of part c is also made up for the task (the text calls it a measurement).

## Checked
- Every number recomputed in my own script; all agree with tasks.json, solutions.md and answers.py.
- s1: fit −1,194 V/A and 4,598 V, largest deviation 0,02 V; 0,50 A, 2,0 W, 13 %; ±0,08 Ω; drift 0,06 Ω; charge-carrier drift speed 0,07 mm/s.
- s2: 2,5 A, 10,0 V, 16,7 W; without B 1,76 A, 18,7 W, cable 2,5 W; with C 4,3 A, 8,6 V, cable 15 W. Fuse and cable limits are judged correctly.
- s3: 3,0·10⁵ V/m, 1,8·10⁻⁷ N, weight 2 %; 13,4 m/s; 14 % kinetic; 3,2·10⁻⁹ N. The drag on such a droplet (radius about 46 µm) at 5 m/s is about 2·10⁻⁷ N, so the given 5,0 m/s and the balance explanation fit.
- s4: 14,85 J; 6,86 J, 46,2 % against 27 %; 26,4 A, 6,9 kW; 0,30 A as an initial, idealised value.
- Criteria match what is asked and sum to each part's points (15 + 15 + 16 + 14 = 60). Other valid methods are accepted.
- Figures: polarity, meter positions, field direction and the fitted line are right.
- Scope, heat wording, assumptions and rounding reasons are right. The invented data is marked as such, apart from the Polish item.
- Delta after the full check (from b9120e6e1c3b483b): only the W₂ substitution in s4 b was re-broken into more rows; numbers, signs, units and order are unchanged, and it still gives 7,99 J.
- Hash the same at the start and the end of the delta check.
