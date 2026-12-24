VERDICT: PASS
CONTENT-HASH: c32ff3a84fb9ce8b

## Blocking
None.

## Polish
- inquiry.json:395 (siirto, Järkevyys) — (15,3 m/s)²/12,0 m is 19,5 m/s², not 19,6; the unrounded 15,34 m/s gives 19,6 = 2g — substitute 15,34 m/s.
- inquiry.json (exp-1 question) — the page's general ±2 % rule accepts 15,7 m/s, although the solution says it is already too much. Not Blocking: the method and √(μ₀gr) = 15,66 m/s are right, only the rounding direction differs, and the solution that opens corrects it. 16 gets "Lähellä", never "oikein".
- inquiry.json (pred-2, right option's feedback) — after the grip fails the model's friction is perpendicular to the car's velocity, so it no longer points exactly at the track's centre — "Kitka kääntää autoa yhä sisäänpäin mutta ei riitä kääntämään sitä radan tahtiin".

## Checked
- Full review of the packet. The hash changed once during it (3e238f90 → c32ff3a8): the packets differ only by the removed mistake entry 16, which the page never showed.
- The earlier Blocking is resolved: the limit 15,66 m/s is rounded down to 15,6 m/s (56 km/h). Friction needed is 7301 N at 15,6 and 7395 N at 15,7, against 7357,5 N available.
- Answer check run in the browser with 15,6 and 2 %: 15,6, 15,66, 15,7 and 15,9 right; 16 and 15,2 close; 22,15 wrong.
- Recomputed: 15,34 (18,79; 10,85) m/s, 148,0 N (47,12; 294,3), 0,765 N and 1,67 N, 6000 N, μ₀ ≥ 0,510, mass experiment ratio 0,920.
- Simulation run: dry 15 m/s holds; 20 m/s slides but stays on the asphalt (52 m); 25 and 30 m/s leave it; wet 15 holds, 16 slides. Forces match mv²/r and μ₀mg.
- Each experiment locks everything but its varied quantity; the slide's simplification is stated.
- Theory, summary, feedback and exit ticket agree: a_n perpendicular to v, keskeisvoima a sum of real forces, keskipakoisvoima only in the rotating frame.
- Force diagrams viewed: N < G on the crest, N > G in the dip, friction towards the centre; each wrong option has one error. Puck model judged from its code.
- One correct option in each choice.
- Hash the same at the end.
