VERDICT: PASS
CONTENT-HASH: a93411d4035748e5

## Blocking

## Polish
- inquiry.json exp-3 question.prompt — "Piirrä … tangentin kulmakerroin" (a slope is computed, not drawn) — "Laske lukemiesi pisteiden avulla tangentin kulmakerroin". Language only.

## Checked
- Read the whole packet: course, slot, glossary, checks, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, full sim.js, guardrails. Also read the sim.js diff against origin/main.
- The diff is drawing only. xAt, vAt, scale(), vmax, the ±1,2 s tangent, the signed (t,v) area, simState and the adapter are unchanged. The wheel rotation x·pxm/r is rolling without slipping, turning the right way. The arrow tip now marks the length v/vmax exactly, and a keeps its own fixed scale. Ghost alpha and the |v|-scaled streaks do not mislead.
- The sim model is the lesson model (v = v₀ + at, x = v₀t + ½at², x₀ = 0). The model box states its limits (no friction or air resistance, cart size ignored, scales adapt).
- I recomputed every number in one script, side by side with lesson-answers.py, and all agree: hook 1,23/4,91 m; retrieval 2,4 m/s and its distractors; exp-1 1/4/9 m and 5,0 m; exp-2 v 2/0/−2 m/s, x(3) = 9 m, x(6) = 0; exp-3 tangent ends (1,8; 1,8) and (4,2; 16,2), slope 6,0 m/s; fit A = 4,884 m/s², B = 0,126 m/s, g = 9,77 m/s², one-point 10,4; example 76, 8,72 m/s, 9,44 s, −25 s; Etsi virhe 48/24 m; siirto 1,875 m/s², 40 s; check-2 32 m (48/16/0,5); check-3 4,9/14,7 m.
- Experiments lock v₀ and a and vary t (0,5 s slider step). simState gives x and v at the stated times, and the exp-3 capture shows the tangent at 3 s.
- Each prediction has exactly one correct option, and each distractor's feedback names the real error. a ≠ 0 at v = 0 is consistent across exp-2, check-1 and the misconception section.
- The worked example is symbolic first. Its rounding is justified (2 s.f., 60 m exact) and its check is real (mean v · t = 60 m).
- Definitions match the glossary. Sign rule, tangent, signed area and g in m/s² are consistent.
- Figures: check-tv (2→6 m/s in 8 s) and fall-points match their data. The strobe and hero captions say what is to scale. Scope is within FY4. No guardrail breaks ("yleensä" in the fit sentence).
- Hash a93411d4035748e5 at start and end.
