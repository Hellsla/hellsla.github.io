VERDICT: PASS
CONTENT-HASH: 466500469ead8733

## Blocking
None.

## Polish
- Carried from round 5, unchanged: the *Kirjoita koevastaus* prompt names the (t, v) graph for the student; the figure map is about 1 870 units tall (check at 360 px); Sovella is 37 min of 90, so a slow class may leave *Työ pinta-alasta* for home; s9 a and s10 a/b name the method; s1 c could say a shared start delay cancels.
- In the re-cut rows the display-math blocks end with a comma or no punctuation before the sentence continues ("sama arvo", "joten ..."). Readable, no action needed.

## Checked
- Hash 466500469ead8733 at start and end. Full mode, round 6, packet only, no captures. Deterministic check (practice.py) OK.
- Only change since the PASS at e96f0567727860ed is layout: long formulas re-cut into aligned rows. Compared old and new text line by line: no number, sign, unit or wording of the argument changed.
- s9 (T^2 model answer and criterion detail): 4,04 s^2/m * 1,50 m - 0,003 s^2 = 6,06 s^2, T about 2,5 s. Same values, sign and units as before.
- s10 (extrapolation to 8 s): 15,0 m/s - 2,99 m/s^2 * 6 s = about -2,9 m/s, same sign and conclusion (the car would reverse; model invalid there). Criterion detail 15,0*2,0 + 0,5*15,0*5,0 = 30,0 + 37,5 = 67,5 m, unchanged.
- Työ pinta-alasta, Järkevyys: the factor 1/2 * 75 N/m is now written on both terms, 1/2*75*(0,120)^2 = 0,54 J minus 1/2*75*(0,040)^2 = 0,06 J gives 0,48 J. Equals the trapezoid answer 0,48 J; the 0,54 J comparison for 0-12 cm still holds. Units N/m, m, J correct.
- Kirjoita koevastaus model answer: s = 1/2 a t^2 = 1/2 * 2,0 m/s^2 * (6,0 s)^2 = 36 m, unchanged and consistent with the criteria (36 m, 2,0 m/s^2). The check is still a separate-method cross-check.
- Same edits are mirrored in fi and en (not judged here); fi-easy texts, teacher.md and unit.json are untouched, so earlier pedagogy findings stand: stepped-down help, retrieval in Pysahdy, observable criteria, clear fi-easy register.
- Aligned rows break at operators, so each row is shorter and easier to follow for a weak reader; this helps rather than hurts the reasoning steps.
