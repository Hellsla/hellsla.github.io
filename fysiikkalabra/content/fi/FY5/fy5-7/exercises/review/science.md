VERDICT: FAIL
CONTENT-HASH: a002f3cf50e9829c

## Blocking
- exercises.json:355 (L3-01, 0,15) — **A** — "puoli amplitudia ei saavuteta puolessa neljännesjaksosta" is false as written. Half of a quarter period is 0,15 s, and x = A/2 is reached already at T/12 = 0,10 s; at 0,15 s x = 0,71A. The sentence says the mass has not got there yet, so it steers the student to a time over 0,15 s and contradicts solutions.md ("saavutetaan jo kolmasosassa tästä ajasta") — "Liike ei ole tasaista, joten puoleen amplitudiin ei kulu puolta neljännesjaksosta. Käytä sinimallia." (correct the same sentence in en, "is not reached in half a quarter period").

## Polish

## Checked
- Scope narrowed by the coordinator: only the added `mistakes` hints (diff against origin/claude/5d-fy5) were judged. Any other change in the packet's diff was not reviewed here.
- One script recomputed every right answer and wrong value from the task data. All match, every wrong value is at least 10 % from the answer (beyond tolerance and the 5 % "Lähellä" band), and no two wrong values in a task overlap.
- Wrong values: 1/f swaps, bottom-to-top distance, A and 2A for 4A, 40·1,6 = 64, B taken as f, 900/60 = 15 Hz, 1/0,37 = 2,7 Hz, T/8 = 0,15 s, 15·sin(0,942°) = 0,2467 cm. Figure l1-kuvaaja: amplitude 2,5 cm, 5 cm bottom to top.
- No hint gives the answer.
- Hash a002f3cf50e9829c at the start and the end.
