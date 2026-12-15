VERDICT: PASS
CONTENT-HASH: 418e69e7b187f44a

Round 4 (delta) review of the change since round 3 (bc14b869a2 to HEAD): unit.md, inquiry.json, tasks.json, solutions.md.

The changes are sound.
- Reliability table: the type of error (systematic, random) moved into the first column. The table now has two columns and reads better on a phone. The content and numbers are unchanged.
- Drawings: the six-row, four-column table became a list with three lines per drawing (Näkyviin, Yleinen puute, Harjoittele luvussa). It fits a phone, and a student can see what each drawing needs. The chapter links are kept.
- Inquiry feedback on the ammeter resistance now says "Jos volttimittari mittaa myös ampeerimittarin yli". This fixes a real hole. The feedback was only true under that condition, and now it says so.
- s9 a rubric: the 2-point criterion is split into 1 + 1. The new criterion checks the voltmeter in parallel and the ammeter placed on the battery side of the voltmeter junction. This is observable and matches the task's trap. The total points are unchanged.
- s9 d model answer: it gives the mechanism (R_A I is the same each time when the current is the same), which explains why repeating does not help.
- s9 c in the second task: the question now says the percentage is the change of sin α, not of 0,5°. This removes an ambiguity.

Blocking
None.

Polish
- s9 c text: "kun kulma muuttuu 0,5° (...), kun tulokulma on 20° ja kun se on 70°" has two "kun" clauses in a row. Split it into two sentences.
- In the s9 d model answer, "määrällä R_A I, joka on sama, kun virta on sama" is a little heavy for fi-easy. Try "saman verran, koska virta on sama".

Checked
Diff of unit.md, inquiry.json, tasks.json and solutions.md; the s9 rubric against the task; the Finnish of the changed passages; the layout of the drawings list and the reliability table.
