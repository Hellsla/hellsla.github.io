VERDICT: PASS
CONTENT-HASH: 560b46b2a41d3e66

## Blocking
None.

## Polish
- inquiry.json:117 — "sen lämmön antaa jäätyvä vesi" fails when all the water freezes — add "jos vettä on tarpeeksi".
- inquiry.json:250 — the hint calls the table's model values "mitattu" — "kirjattu".
- lesson.md:165 — "ei riitä sulattamaan jäätä" can be read as melting no ice — "kaikkea jäätä".

## Checked
- Full review of the current files, sentence by sentence against the Finnish version: same meaning, conditions and numbers (token comparison by script finds no difference).
- Theory: the four end states and their boundaries (≥ where exact), T_j ≤ 0 °C < T_v and the Celsius-only warning agree in the text, state figure, summary and sim boxes; the all-frozen exception is stated.
- Recomputed with my own energy balance: 24,7 g; 62,4 g; 10,1 °C; 5,9 and 18,5 g (difference 12,6 g); limit 26,57 °C.
- Worked example 6,05 °C, balance 18,8 kJ on both sides; soda 39,9 g (mistake 43,9 g); tea 40,06 °C; error task 0,225 kg of ice left; exit ticket 66,8 kJ and 12,5 g.
- Sim code read: solve() has the four cases with the right boundaries, stateAt() keeps liquid water at or above 0 °C and ice at or below it; ice counts as used up at 0,05 g, and the water level rises when the ice goes in. The pace is said to be illustration only.
- Captures of the simulation, Koe 2 and the state figure opened: 25,1 / 33,4 kJ and 24,7 g; 31,4 kJ and 5,9 g; right.
- Experiments lock everything but the varied parameter; one correct option in each choice, distractors and their feedback right.
- Hash the same at the start and the end.
