VERDICT: FAIL
CONTENT-HASH: e6006d1f1e203ca1

## Blocking
- inquiry.json:428 (check-3 `model`) — B: "Hissin nostovoima on yhtä suuri kuin kuorman paino" is true only at constant speed. The prompt does not say so, and the model answer drops the condition that the Kaava section states. — Fix: "Kun hissi nousee tasaisella nopeudella, sen nostovoima on yhtä suuri kuin kuorman paino." (or put "tasaisella nopeudella" in the prompt).

## Polish
- lesson.md:50 (crane caption) — "potentiaalienergia" is FY4 in the scope notes, and the rest of the lesson says "nostetun kappaleen energia kasvaa". Use those words here too.
- lessons/FY3/fy3-2/sim-spec.md — "työ muuttuu lämmöksi" breaks the heat-into guardrail. The sim's `model` box is already correct; the spec should say the same.
- sim.js:849 — with F = 0, *Vedä* still moves the box (W = 0). That fits the stated model (friction = pull = 0), but a student can read it as motion without a cause. Keep it still or say so in `model`.

## Checked
- Every number recomputed in one script: pr-paino 98 N; pred-1 600/1200 J; pred-2 120/30 W; example 4,0 J (Etsi virhe 8,0 J); siirto 240 W with mistakes 9,6 and 0,24; check-1 ratio 3; check-c2 98 J (distractors 589 and 491 J); check-2 180 J and F_ka 22,5 N; exit ticket 20 J.
- Joule table: ΔU/W ≈ 0,99 on every row. Joule's 1850 value is ≈ 4,16 J/(g·K) and the modern value is 4,19.
- Every condition is stated where it is used: W = Fs (constant force along the motion), P = Fv (uniform motion), the area rule, mgh (lift at constant speed).
- The spring figure, which says it is to scale, really is (ticks every 0,05 m and 10 N). The other figures are schematic and do not claim a scale.
- Energy wording: work raises internal energy, and the heater's internal energy is transferred as heat. The "lämmöksi" distractor's feedback correctly says why it is wrong.
- Sim: W = Fs, P = W/t, the area grows linearly, and the speed control changes only the pace. simState has W and P. exp-1 locks F and t and varies s; exp-2 locks F and s and varies t; the suggested values are inside the slider ranges.
- Every choice task has exactly one correct option, and each distractor's feedback is right.
- Scope is FY3. The mention of a force component is qualitative only (C).
