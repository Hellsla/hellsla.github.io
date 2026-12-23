VERDICT: PASS
CONTENT-HASH: 182dcd469591ab8d

## Blocking
None.

## Polish
- s5 a, tick 1: one tick now holds choosing the axes, the line through the origin and the slope (the build's tick check flags fi for this). A student with only some of these cannot tell whether to tick. MEANING: splitting or trimming changes the tick.
- s5 b, graph tick: a gradient taken from a software fit still cannot be ticked. MEANING: adding the fit would widen the tick.
- s5 d, tick 3: it now accepts a 0.01° goniometer or a clearly finer grating on its own, but the model solution presents these only alongside the second order. One "Hyväksytään myös" sentence would show the student they count.
- s3 d, tick 1 detail: it gives the 7.6 cm thickness without the 4500 mm^2 area it follows from, since the tick no longer names the area.
- s1 b, "Hyväksytään myös": the energy route computes W numerically before solving v, although the equation tick says "before substituting numbers".
- s5 c, "Hyväksytään myös": the graph route names only the calculation tick, so whether the equation tick is earned is unclear.
- s5 d, tick 3: the three accepted options are chained with commas and are hard to separate in plain Finnish. Numbering them would help without changing the meaning.
- s3 d, model solution: in m = ρlA the symbol ρ now means density, while the same task uses ρ for resistivity. A distinct symbol or the word "density" at the formula would avoid the confusion.

## Checked
- Delta review of the rubric change and its teacher-approved corrections (commits dc34f655, c24ea45f): ticks s3 b1, d1, d2; s4 b3; s5 a1, b1, d3, and the "Hyväksytään myös" sentences naming them. The rest rests on the earlier delta review.
- Fixed since the last report: the second act in s4 b3; the s3 d ticks now match the 30-fold estimate; s5 b1 now matches its detail and the solution; s3 b1 states the same-power condition.
- Each changed tick is something a student can see in their own answer; points and part sums unchanged.
- Naming sentences point to the new tick openings.
- fi-easy changed ticks and naming sentences match fi.
- Commit 3982e273: the two s3 formulas with the quantity in front (m =, F/l =) are correct.
