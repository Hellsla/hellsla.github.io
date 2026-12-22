VERDICT: PASS
CONTENT-HASH: c17063c566eea9b7

## Blocking

## Polish
- inquiry.json:178 — "kymmeniä milliampeereja, sadasosa sulakkeen nimellisvirrasta": 100 mA is a hundredth of 10 A, but 30–50 mA is only 0,3–0,5 %. "alle sadasosa" would be exact (unchanged text).
- inquiry.json:137 — "kaksi merkitsevää numeroa kuten tehossa 1200 W": by the guardrails trailing zeros are significant. Say that the powers are typical values, or give 13,9 A as the conclusion does (carried over).
- exit-ticket.json:4 — "päästää läpi jopa 16 A:n virran": a fuse can carry a small overcurrent for long. "Pitkäaikaisesti vähintään 16 A:n" would agree with the lesson and the new model answer (carried over).

## Checked
- Delta only: the prompt and model answer of the conclusion "mikä suojaa johtoa, mikä ihmistä?" in inquiry.json.
- The old prompt presumed that the fuse trips at 13,9 A. The new one asks why the appliances must not be used together, which is what the table shows: 13,9 A is only 1,4 times the rated 10 A, and a fuse may carry that for a long time.
- The new sentence is right: a fuse sized by the wire protects it from overheating and cuts an overcurrent faster the larger it is. It agrees with lesson.md:28 and the worked example's result (lesson.md:237).
- Recomputed: 2000 W : 230 V = 8,70 A; 1200 W : 230 V = 5,22 A; together 13,91 A; 230 V : 200 kΩ = 1,15 mA; 230 V : 1 kΩ = 230 mA.
- The model answers every part of the prompt and meets all four criteria; the second one (fuse protects the wire) is now stated outright.
- No text in lesson.md, inquiry.json or exit-ticket.json says that the fuse trips at 13,9 A.
- Hash the same at the start and at the end.
