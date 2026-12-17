VERDICT: FAIL
CONTENT-HASH: 809ac7964f2339ff

## Blocking
- inquiry.json:426 (check-3, criteria 4): A (assessment). The criterion "Erotan, että voimamittari mittaa painoa, ei massaa" asks for something the prompt does not ask. The prompt asks only about mass, weight, interaction and units, and the model answer never says it either. A student who answers the prompt fully fails this criterion. Fix: either add a sentence about the voimamittari to the prompt and the model answer, or replace the criterion with one the prompt asks for (for example "Annan massan kilogrammoina ja painon newtoneina").
- inquiry.json:210 (johtopäätös, criteria 4): A (assessment). The criterion "Erotin simulaation laskemat arvot mittauksista" is not asked. The prompt asks for G/m, how weight depends on mass, what changed with the place and what the meter measures. Fix: add one question to the prompt (for example "Ovatko lukemat mittauksia vai mallin arvoja?") or drop the criterion.

## Polish
- inquiry.json:414 (check-2 solution, Vastaus): the text says "kaksi merkitsevää numeroa kuten massassa 50 kg ja painossa 440 N". By the house rule, 440 N has three significant figures. The 50 kg value is the one that limits the answer, so say "kuten massassa 50 kg".
- lesson.md:219 (scene aria-label): the label says "Venymät on piirretty mittakaavassa", but the picture has no rest length to check this against. The total spring lengths are about 3:1, not 6:1. Either say what the rest length is, or drop the to-scale claim.
- sim.js: the note "Massa on sama kaikkialla…" and the label "Taivaankappale" are literals in the code, not in lang/fi.json (house rule; not a physics issue).
- sim.js damping animation: the fixed ω does not depend on m. This is drawing only, so it is C. Mentioning it in Mallin oletukset is optional.

## Checked
- I recomputed every number in one script and all of them agree: example (1177 N → 1,18 kN; 445 N), pysähdy items, kertaus 4,5 cm and its distractors 5,5, 6,0 and 3,0, pred-1 98,1 and 294 N, pred-2 248 N and the ratio 2,53, kalibrointi 3,5 N (distractor 8,96 ≈ 9,0), virhe 4,91 N, siirto 72,7 N with mistakes 19,44, 117,72 and 7,41, check-c2 ≈ 15 N, check-2 8,8 m/s² with mistakes 0,114 and 44,9, exit ticket 7,5 cm, 70 kg → 690 N.
- In every choice item exactly one option is correct, and every distractor's feedback is physically right.
- The force-extension figure is to scale: 0,4 cm/N, a line through the origin, the points on the line.
- The weight-mass figure is to scale: the end points give Earth 981 N, Mars 371 N and Moon 162 N, and Jupiter's slope is 24,8 m/s².
- The forcemeter figure is consistent: G for one block, 2G and 2x for two.
- Experiments: exp-1 locks the body (Earth) and varies m; exp-2 locks m = 10 kg and varies the body. simState gives m, g and G. Both setups isolate the varied parameter.
- Sim: G = mg; stretch and arrow are purely proportional to G on one scale (2480 N); the ruler tick y0 + 190·F/2480 lines up with the pointer at rest; the bars are scaled to m·24,8; the model box says g is constant at the surface.
- The johtopäätös model answer calls the numbers model values, and it says the sim computes G = mg.
- Scope: force only as a measure of interaction plus G = mg. No Newton's laws; N = kg·m/s² is deferred to FY4.
- Definitions (voima, paino, massa, g in m/s²) agree with the glossary. The ISS caption (falling together around the Earth) is correct.
