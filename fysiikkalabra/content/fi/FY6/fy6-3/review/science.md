VERDICT: PASS
CONTENT-HASH: 9832cd54f05de118

## Blocking

## Polish
- inquiry.json:478 and :481 (tarkistus-3) — the heating reason ("johdin ei saa lämmetä") is gone from both the criterion and the model answer. The voltage-drop reason holds on its own, so leaving heating out is not an error. Joule heating comes in a later chapter, so it could come back as an optional extra point there, not here.
- The previous Polish items (the sim's wire thickness is not to scale; "mallissa" for the constant temperature) are outside this diff. They are unchanged and still optional.

## Checked
- Diff, tarkistus-3 criterion 3 and its model answer: the voltage drop in the cord, $U = RI$, grows with the cord's resistance at the same current, so less voltage is left for the appliance. The condition "samalla virralla" is stated. This is the right mechanism (cord and appliance in series share the source voltage). Category C: it suits the level.
- The criterion and the model answer say the same thing. The criterion asks only what the prompt asks (resistance, resistivity, why thicker for a long cord).
- I recomputed the unchanged parts of the model answer: $R = \rho l : A$ with copper $\rho = 1{,}7\cdot10^{-8}\,\Omega\cdot\text{m}$. Doubling $l$ doubles $R$ (0,0113 → 0,0227 Ω per 1,5 mm²), and doubling $A$ as well brings it back to 0,0113 Ω. This agrees with the text.
- The diff touches nothing else in the lesson: no numbers, options, experiments or sim code changed. My previous checks stand.
- The content hash is the same at the start and at the end (9832cd54f05de118).
