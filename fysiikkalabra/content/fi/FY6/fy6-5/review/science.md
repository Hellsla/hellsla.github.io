VERDICT: PASS
CONTENT-HASH: 43181d39726aa6af

## Blocking

## Polish

## Checked
- Delta review: only the two sentences on lesson.md lines 70 and 102 changed since round 1 (fi, plus the matching en and fi-easy lines). Hash 43181d39726aa6af was the same at the start and the end.
- Line 70, "kaksi lähteen kautta kulkevaa silmukkaa" (definition and model): the circuit is the source, then R1 = 10 Ω in series, then R2 = 30 Ω in parallel with R3 = 60 Ω. It has three loops: source–R1–R2, source–R1–R3, and R2–R3, which does not pass through the source. "Two loops through the source" is therefore exactly right. The old wording, "two loops", left out the R2–R3 loop. The fix answers the round 1 finding.
- Line 70, the numbers in each loop, recomputed: R23 = 20 Ω, I1 = 9,0 V / 30 Ω = 0,30 A, U1 = 3,0 V, branch voltage 6,0 V, 3,0 + 6,0 = 9,0 V. The conclusion that parallel branches have the same voltage follows from the two loops and from both branches being connected between the same two points.
- Line 102, magnitudes without signs: "the source's rise 9,0 V equals the resistors' drops 3,0 V and 6,0 V together" is correct (9,0 = 3,0 + 6,0). The old mix of a signed rise with signed drops, which made "equal" read as +9 = −9, is gone. The sentence agrees with the signed form of the voltage law on line 68 (rises and drops sum to zero).
- Consistency: line 102 agrees with the circuit figure (A 9,0 V, B/C 6,0 V, D/E/F 0 V), with the potential graph and its aria-label (rise 0 → 9,0 V, drop to 6,0 V at B, drop to 0 at E, flat in the wires), and with the "+9,0 V" label on the graph (line 146), which marks the rise as a signed change. No conflict.
- Causality and energy: the energy sentence on line 68 is unchanged and agrees with the reworded lines.
- Nothing else in the lesson depends on the reworded sentences. The sim (drawing-only change) and the rest of the lesson stay as passed in round 1.
