VERDICT: PASS
CONTENT-HASH: 656ee0531a5364a1

## Blocking
None. The earlier finding (s3: power "becomes heat" / "converted into heat") is fixed in all three places: the text now says internal energy.

## Polish
- solutions.md, s5 b Answer (new in the delta): the same quantity has another name everywhere else. NYT: "The grating constant is $d" -> UUSI: "The grating spacing is $d"
- Left from the earlier round: tasks.json, s4 b criterion 3 "billet" -> "slab"; solutions.md, s2 e "the same power requires a larger force" holds only if the light still takes the same power at the lower speed; s5 d: the second order exists only up to about 850 lines/mm for the yellow lines.

## Checked
Full read in the earlier round (hash f8ba644675820dbf), plus the delta from f60eb315eb to HEAD.
- Delta: s3 text, s3 a and its Principle (internal energy); s2 c, where I recomputed the limit as 3.17 m/s = 11.42 km/h: a least speed is rounded up, so 12 km/h is right, and the answer key, criterion, solution and accepted range (11.4–12 km/h) agree; s4 e, where the wavelength now comes from part a, whose peak at 2.0 µm still gives 362 nm; the added words in the Answer lines of s1 d, s2 a, s3 a–c, s4 a, s4 c and s5 b: each names the right quantity. No figure changed.
- Earlier round, read in full: tasks.json, solutions.md, figures.json, answers.py, the packet's scope and docs/physics-guardrails.md; all six rendered figures viewed, including the s1 force diagram.
- Earlier round, computed with my own script: s1 b–e, s2 a–c and e, s3 a–e, s4 a, c, d and e, s5 a–d. All agreed; points equal the sums of the criteria. Judged by reasoning: s1 a, s2 d, s3 d, s4 b, s5 e.
- Not read: figures.py, carry.tsv; the Finnish only for the sentences on heat and the slab. The built Sovella page was not at site/en/FY7-sovella.html in this round, so I judged the delta from the source files.
