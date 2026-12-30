VERDICT: PASS
CONTENT-HASH: e9e46a4d3eb1bbb6

## Blocking

## Polish
- exercises/solutions.md:191, 193 (L3-01) — F_axle is defined as the rope's force on the axle (down), but the wheel's diagram and equation use the axle's force on the wheel (up). 2T is right — say that the two are equal and opposite by the third law.
- exercises/solutions.md:207 (L3-01) — the axle force is below the total weight "because the counterweight accelerates downward", yet the cabin accelerates up — say that the heavier body accelerates down.

## Checked
- Mode: delta. Read the diff and the whole tasks and solutions of L3-01, L2-09 and L3-06; the other tasks rest on the previous PASS, and its Polish items on them were not looked at again.
- L3-01, new wording: with the motor and the brake disconnected only the weights and the rope act, so the 1200 kg counterweight accelerates down and the cabin up. This gives the reason for the free acceleration that the solution uses.
- L3-01 recomputed: T = 9418 N, 2T = 18 835 N; the key is unchanged and right.
- L2-09 and L3-06: the points are 0, 1.0, 2.0, 2.9 and 3.9 m/s at 0.5 s steps, so "almost on a straight line" is right. a = 1.95 m/s², T = 1.56 N, m₁ = 1.209 kg, all within the tolerances.
- figures.json: since the last report only the texts of a two-sledge figure were added; no task or solution of this set shows that figure.
- Captures not opened (the change is text). Hash the same at the start and the end.
