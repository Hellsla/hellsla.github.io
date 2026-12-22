VERDICT: FAIL
CONTENT-HASH: 501ead87a92157e2

## Blocking
- **A, la-t step 7 (fi, en; fi-easy in part).** The sentence is not true over the range.
  - "Vajaan parin litran" / "up to a couple of litres": 38 of the 150 liesi rows have more than 2 kg of water, up to 2,50 kg.
  - "kestää muutamia minuutteja": 80 of 300 rows are under 2 min (minimum 45,8 s) and the maximum is 805 s, over 13 min. The student who gets 45,8 s reads that a few minutes makes it plausible. fi-easy "yleensä muutaman minuutin, joten tulos on järkevä" has the same gap.
  - Fix: for example "Muutaman litran tai pienemmän vesimäärän lämmittäminen kotitalouden laitteella kestää alle minuutista reiluun kymmeneen minuuttiin", or narrow the ranges to fit the sentence.

## Polish
- la-dt step 7 "Vesi ei lämpene yli sataa astetta" holds at normal air pressure; add "normaalissa ilmanpaineessa".
- la-p, vedenkeitin: 305–999 W is low for a kettle (la-t uses 1,2–2,4 kW). The rule `vastaus < 1000` causes it; a kW answer or shorter times would be more realistic.
- `la-t-ei-muunnosta`: "Kilojoulet ja kilowatit supistuvat keskenään": only the prefixes cancel (kJ/kW = s). `la-dt-kerroin` and fi-easy say it right.
- Figure: a mug with a handle on a hotplate, while the alt text says "Kattila" and half the tasks are about a kettle.

## Checked
- `rutiini-hash` was the same at the start and the end: 501ead87a92157e2.
- All 12 tests recomputed in SI units: all match.
- All 900 rows recomputed, answers and both error values: 0 mismatches.
- Ranges: la-t 45,8–805 s, la-p 151–999 W, la-dt 6,59–80,0 K. No temperature rise is over 90 K, so the water can stay liquid.
- The condition "kaikki energia siirtyy veteen" is stated in la-t and la-dt; la-p asks the power used to heat the water.
- Every feedback matches its error formula (factor 1000, multiplied by $P$, minutes, both conversions, missing mass).
- Step 7 of la-p is true in every row; $\Delta T<100\,\text{K}$ in la-dt is true in every row.
- $c=4{,}19\,\text{kJ/(kg K)}$ is right. Figure symbols $P$, $m$, $c$, $\Delta T$, $t$ agree with the text.
- fi, en and fi-easy say the same physics apart from the item above. `physics_phrases.py`: 0 hits.
