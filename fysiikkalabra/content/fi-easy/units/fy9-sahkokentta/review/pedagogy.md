VERDICT: PASS
CONTENT-HASH: 137acf5ff5ff7a9c

Delta review of the changes on claude/fy9-vastausrajat against origin/main (d92d32ba7), fi-easy fy9-sahkokentta: Sovella s1, s3, s4, s5, s6, s8, the common mistake of s7 and the s3 figure description; the rest not re-judged.

## Blocking
None.

## Polish
- s1 d: the solution accepts 6,4 cm for the exact solution, but the rubric line says only r ≈ 6,3 cm (tasks.json, unchanged line).
- s4 b: the question asks for the effective value, and 'Hyväksytään myös' also accepts the peak value (d ≈ 6 mm); the rubric names only 4 mm.
- s4 b, s4 c, s8 d 'Kysytty'/'Find' lines now chain the added part after a second 'ja'/'and' ("..., ja ..., ja ..."), slightly clumsy to read.
- s6 c rubric still asks for 'työntövoima on radan suuntainen', which the question does not ask for (unchanged line).

## Checked
- Every changed question now asks for what its rubric scores (s3 d uncertainty, s4 a calculation, s4 b safety judgement, s4 c reporting, s6 c constant mass, s8 d series resistor); hints and model answers agree with them.
- s3 a: the hint and rubric now rest on the product C·d, and the figure description no longer states the limit; same data without the answer it asks for beyond the previous version.
- s5 b conclusion and s6 c 'thrust alone' wording are clear in fi, en and fi-easy (diff).
- s8 c: 127 and 130 ohm both accepted, rubric and answer require rounding up to 130 ohm.
- Captures: parts of s3, s4, s8 at 360 px (fi); other captures not opened.

Round 2: judged only the changed 'Kysytty'/'Find' lines of s4 b, s4 c and s8 d (diff) against the question, model answer and rubric. Each now names everything the question asks (safe distance, reporting the damage, series resistor), and model answer and rubric cover it. The earlier finding that s4 c and s8 d omitted these is resolved. No new captures; the rest not re-judged.
