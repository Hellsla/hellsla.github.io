VERDICT: FAIL
CONTENT-HASH: 0110decde432e0f3

## Blocking
- inquiry.json:38 (pr-numerot, feedback of "Kuula vierii täsmälleen 2,40 s …") — **B**. "Merkitsevien numeroiden määrä kertoo, mihin asti tulokseen voi luottaa" holds only for a result already rounded to its uncertainty. Here 2,40 s is a raw stopwatch reading, so the sentence says it can be trusted to 0,01 s. That contradicts the other feedback of the same task ("epävarmuus voi silti olla paljon suurempi", "Lukeman tarkkuus ei silti ole sadasosa"), the theory (*Lukeman epävarmuus*) and check-c2, where exactly this is the wrong option. — Fix: replace the sentence with "Merkitsevät numerot kertovat tässä, että kello näyttää sadasosat. Ne eivät kerro, kuinka lähellä oikeaa arvoa tulos on: käsin otetun ajan epävarmuus on paljon suurempi kuin sadasosa."

## Polish
- lesson.md:231 — the correction x = x_lukema − Δx_sys uses an error found at one reference value (ice water, empty scale) for other readings; add "kun virhe on koko asteikolla yhtä suuri".
- lesson.md:6 (hero picture) — the ball's ghost images are evenly spaced although it speeds up down the slope, and the ball is mid-ramp while the alt text says the watches have stopped; widen the gaps downhill and put the ball at the end block when the picture is next redrawn.

## Checked
- All numbers of the text, inquiry and exit ticket recomputed in one script with own formulas; they match lesson-answers.py.
- Worked example: 19,09 s / 6 = 3,18 s; 0,12 s; 3,8 %; five of six results inside the interval.
- Sim series (0,15 s): mean − T = −0,22, +0,076, −0,0005 s at n = 1, 5, 40; half-range 0, 0,25, 0,26 s; with +0,30 s the mean is 2,70 s.
- Exp-3: 0,525 / 0,085 = 6,2; the mistake value 6 is outside the tolerance.
- Karkea virhe: shift 0,19 s, half-range 0,09 → 0,62 s; the outlier rule follows the guardrails.
- Siirto 5,44 g and its four mistakes; check-2 2,08 %; exit 19,9 g and 2 %.
- Figures: dots, means, intervals and bands match their stated values; scale picture 48,7 − 1,2 = 47,5 g.
- Experiments lock the controlled parameters; simState gives the measured keys; model limits stated.
- Every choice has exactly one correct option; the other distractors' feedback is right.
