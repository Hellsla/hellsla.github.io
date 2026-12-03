VERDICT: PASS
CONTENT-HASH: 32d6ae5497573525

## Blocking

## Polish
- content/fi/FY3/fy3-14/lesson.md:82 — case 3 ($Q_\text{v} < Q_\text{j,läm}$) also contains case 4, where all the water freezes, so "osa vedestä jäätyy" is exact only together with item 4 right below it. Not wrong as read in the list; optionally add "mutta kaiken veden jäätyminen riittää" to make the four cases disjoint, and note that at exact equality all the water freezes at $0\,{}^\circ\text{C}$.

## Checked
- Delta only (teacher-figure + wording): Miksi question "vain nollan asteen" → "enintään nollan asteen lämpöistä". Correct: ice at normal pressure is at $0\,{}^\circ\text{C}$ or colder, and the lesson's model includes ice below zero ($Q_\text{j,läm} = c_\text{j} m_\text{j} \Delta T_\text{j}$). The old "vain" contradicted that model.
- Case 3 "osa vedestä voi jäätyä" → "jäätyy". Correct: if cooling the water to $0\,{}^\circ\text{C}$ cannot bring the ice to $0\,{}^\circ\text{C}$, the system cannot balance without freezing (water cannot cool below $0\,{}^\circ\text{C}$ while ice below zero remains), so freezing is certain, not possible. Freezing releasing energy agrees with the guardrail (direction of energy).
- The new wording now matches inquiry.json (fi :115 "osa vedestä jäätyy; kun kaikki vesi jäätyy…") and sim-spec.md's four cases.
- Cases 1, 2 and 4 unchanged; boundary case $Q_\text{v} = Q_\text{j}$ still ≥ (item 2 and line 105).
- No numbers or symbols changed; previous recomputations stand.
- Content hash at the start and at the end: 32d6ae5497573525 (the packet's header hash differs; the current diff against base 45044e4 is only these two lines).
