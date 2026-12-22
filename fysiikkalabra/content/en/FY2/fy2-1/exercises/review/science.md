VERDICT: PASS
CONTENT-HASH: ca2195fd373612f9
SCOPE: delta added-exercise from bb80515a60a9b5f8 base 16be6589b711

## Blocking

## Polish
- content/en/FY2/fy2-1/exercises/solutions.md (fy2-1-L1-11 Reasonableness) — "since the heating value of wood is clearly smaller than that of petrol" reads as the reason the comparison holds; it explains why the petrol mass (1.5 kg) is smaller than the wood mass (4 kg). — Say "less petrol than wood is needed, because …" (C).

## Checked
- Hash ca2195fd373612f9 at the start and the end. Delta judged: fy2-1-L1-11 only (task, choices, solution, answers.py lines).
- Recomputed in one script with my own E = Hm: 4 logs × 0.8 / 1.0 / 1.5 kg at 16.2 MJ/kg = 5.2e7 / 6.5e7 / 9.7e7 J, all 10^8 J (factor > 3 rounds up); agrees with answers.py and the key.
- Distractors recomputed: kJ/kg misread 6.5e4 J → 10^5; one 1 kg log 1.6e7 J → 10^7; 10 kg logs 6.5e8 J → 10^9. Each feedback names the error that really gives its option; exactly one option correct.
- Physics: chemical energy released and changed to thermal energy fits FY2's energy-forms model; H = 16.2 MJ/kg is MAFY's dry-wood LHV, consistent with L1-10's source. A 1 kg dry log (forearm-long, palm-wide) is realistic.
- Petrol comparison 64.8 / 43.4 = 1.49 kg correct.
- Solution complete: asked, principle, assumptions, symbols, head estimate, closer calculation, answer, reasonableness. In FY2 scope.
