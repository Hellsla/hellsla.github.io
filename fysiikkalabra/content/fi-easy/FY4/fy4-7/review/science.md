VERDICT: PASS
CONTENT-HASH: d6eb36c4a11d687c

## Blocking

## Polish
- assets/sims/fy4/fy4-7/sim.js:174 — the wheels now visibly roll without slipping, while "pieni kitka" acts as a sliding-type force μN (μ = 0,10) on a point cart whose wheels have no rotational energy; this is a fair simplification at this level (C) and the model box only says "kitkavoima vastustaa liikettä" — optional: none needed; if the model box is ever edited, "kitka (myös vierimisvastus) mallinnetaan voimana μN" would match the picture.

## Checked
- Read the whole packet: course goals and scope, slot, glossary, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the screenshot list, guardrails and the report rules; also `git diff origin/main...HEAD -- assets/sims/fy4/fy4-7/sim.js`.
- The diff changes drawing only: background, skirting board, floor and ramp shading, cart shadow and gloss, mass blocks, rolling-wheel spokes, the arrow head, the bar panel edge and bar gradients. model(), state(), the time step, simState keys, controls, adapter and texts are unchanged.
- Velocity arrow: it still runs along the ramp in the direction of v, its tip is at length |v|·kv (so the length stays proportional to the speed), and the head shrinks for short vectors without flipping. Going down, it ends ahead of the cart in the downhill direction.
- Bars: X(e) and the 0–16 J scale are unchanged; bars under 0,5 px are skipped (E_p ≥ 0 here); the dashed E_mek(0) mark is unchanged.
- Wheel spin: rot = s·L.S/r has the right sense for rolling up and down the ramp; the mass-block count (m−0,5)/0,5 is unchanged.
- One script recomputed all the numbers in lesson-answers.py with my own formulas, including a numerical integration of the ramp with μ (0 or 0,10): h 0,051/0,204/0,459 m; same h and v_paluu = 3,0 m/s on 25° and 50°; friction 0,378 m, 2,41 m/s, 2,91 J; worked example 21 573 J → 22 kJ; transfer 9,83 m with mistakes 127 and 19,7 m; check-2 0,50 kg; exit ticket ½. All agree.
- Hero (v/2 at ¾h), ramp figure (2v → 4h), zero-level figure (8,8/3,9/0; 4,9/0/−3,9; Δ −4,9 J), E_k graph (2,0 J and 8,0 J) and the check-2 graph points (2;1), (4;4), (6;9) were checked against the screenshots.
- Predictions and experiment questions each have exactly one correct option; every distractor's feedback is right. Experiments 1–4 lock the parameters they need, and simState gives hmax, Ek0, vback and Emek at the initial values.
- Screenshots sim-1280 and exp-3-390: the new drawing shows the 2,00 J and 4,50 J bars, a correct arrow and the readouts, with no rendering faults.
- Definitions (conservative force, zero level, internal energy rather than "lämpö") and the condition for constant mechanical energy are stated and match the summary, the theory and the feedback.
