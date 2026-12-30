VERDICT: PASS
CONTENT-HASH: 89e5efbf3920b407

## Blocking
None.

## Polish
- inquiry.json:655 (`siirto`) — the task says only "yksinkertaistetussa mallissa"; that the magnet has one pole pair and that the flux varies as in a coil turning in a uniform field is first said in the solution — add "magneetissa on yksi napapari, ja vuo vaihtelee kuten tasaisessa kentässä pyörivässä käämissä" to the prompt.
- lesson.md, *Pyörivä käämi magneettikentässä* — $f$ in $\varphi = 2\pi f t$ is used before it is defined in the formula section — add "missä $f$ on pyörimistaajuus".
- inquiry.json:492 (`calc`) — the voltage axis of the simulation switches from ±8 V to ±20 V when $e_0$ exceeds 8 V, so curve heights are not comparable across the switch, and no text says so — add one sentence. Koe 1 and koe 2 stay on ±8 V over their whole ranges.
- assets/sims/fy7/fy7-7/sim-spec.md — still says "sivujen induktiovirta" though the model has no load and no current (the student texts are right) — "induktiojännitteen suunta".

## Checked
- Delta review of 117.4: only the changed lines were judged, in context. The rest stands on the PASS of version 81176b0f7b201021.
- New exit question recomputed from its text: 100 · 0.25 T · 0.020 m² · 2π · 12 Hz = 37.7 V, about 38 V; T = 83.3 ms; without 2π 6.0 V, as the answer says. All agree.
- The conditions are stated: rotation axis perpendicular to the field, steady 12 revolutions per second. The formula is the lesson's own.
- Numbers of the changed files compared across fi, en and fi-easy by script: no difference.
