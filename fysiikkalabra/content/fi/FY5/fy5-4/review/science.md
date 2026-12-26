VERDICT: PASS
CONTENT-HASH: 6517a41a324c6754

## Blocking
None.

## Polish
- inquiry.json:395 (siirto, Järkevyys) — (15,3 m/s)²/12,0 m is 19,5 m/s², not 19,6; the unrounded 15,34 m/s gives 19,6 = 2g — substitute 15,34 m/s.
- lesson.md:43 — "Narun päässä pyörivään kiveen sen tuottaa narun jännitysvoima" is exact only for a stone on a smooth horizontal surface; in the air the string slants and only the tension's horizontal component is towards the centre — say "vaakasuoralla, liukkaalla pinnalla narun päässä kiertävään kiveen".
- lesson.md:258 — the least coefficient is an "at least" value; the text justifies 0,51 by significant figures only — add that 0,5097 rounds up, which is the safe side.
- inquiry.json (exp-1 question) — the ±2 % tolerance accepts 15,7 m/s, which the solution calls too much. Method and √(μ₀gr) = 15,66 m/s are right, and the solution corrects the rounding.

## Checked
- Full review; hash the same at the start and the end.
- Recomputed: 6000 N, μ₀ ≥ 0,5097, graph 2,0/8,0/4,0 m/s², 15,66 m/s (mistakes 22,15; 245,25), 15,34 m/s (18,79; 10,85), 148,0 N (47,12; 294,3), 0,765 N and 1,67 N.
- Limit: 7301 N needed at 15,6 m/s, 7395 N at 15,7 m/s, 7357,5 N available; rounding down is right.
- Simulation run in the browser, dry, r = 50 m: 15 m/s holds; 20 m/s slides but stays on the asphalt (52 m, edge 57 m); 25 and 30 m/s run off. Wet: 15 holds, 16 slides.
- Simulation forces equal mv²/r or μ₀mg; when the grip fails the readout calls v²/r the acceleration the track needs, not the car's. Slide simplification stated.
- Experiments lock all but the varied quantity; `simState` gave the measured keys; mass ratio 0,920 for all three masses.
- Theory, summary, feedback, model answers and exit ticket agree: a_n perpendicular to v, keskeisvoima a sum of real forces, keskipakoisvoima only in the turning frame.
- Force diagrams viewed: friction towards the centre, N ≈ 0,6G on the crest, 1,4G in the dip; each wrong option and the Etsi virhe figure has one error.
- Worked example's diagram judged from its SVG and the puck model from its code; neither was captured.
- Exactly one correct option in each choice; every distractor's feedback is right.
