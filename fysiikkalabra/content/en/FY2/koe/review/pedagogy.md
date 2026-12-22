VERDICT: PASS
CONTENT-HASH: 05b279ee6a53ec00

## Blocking
None.

## Polish
1. solutions.md keeps the Finnish headings "### Yleisiä virheitä" and "### Hyväksytään myös" (lines 33, 87, 147, 153 and others). I assume these are parser keys, as in the FY1 translation. If the page shows them, an English reader sees Finnish. Check the built page, or have the build map them to "Common mistakes" and "Also accepted".
2. The translation is more verbose than the Finnish: solutions.md is about 5100 words against about 3700. Nothing is wrong, but k4 and k7 could be tightened.
3. k6 intro: "fictional example data" and "The figures are not real measurement results" say the same thing twice. One sentence is enough.
4. k3 c criterion: "IPCC default emission factors" is fine. Check the term "emission factor" against the English chapter fy2-8 for consistency.
5. k1 f: the options are only prefixes on 1.6 (kW, MW, GW, TW). That is acceptable as an order-of-magnitude item. It is the same as the Finnish.

## Checked
- Structure: tasks.json minus the prose fields equals the Finnish exactly. That covers ids, kinds, points, answers, tolerances, correct indices, skills, links and criterion keys. There are 10 items of 2 p in Part 1, four tasks (choose 2) in Part 2 and two tasks (choose 1) in Part 3, with a maximum of 70 p and 120 min.
- Numbers in the prose, options and criteria match the Finnish after the decimal comma changes to a point (for example 42.7, 3.6 MJ, 175.2, 8200). They also match answers.py.
- The meaning of the distractors is preserved. The error-based options in k1 c (540 J, 15 kJ), k1 e (30 %, 3.3), k1 i and k1 g are intact, and the correct option in each is unchanged.
- Rubrics: each criterion is observable, and the point sums per part are unchanged. The reuse of intermediate results is kept. The "either conclusion" openness of k3 d and k5 d is kept.
- Terms: heating value, efficiency, base load, greenhouse effect, power versus energy. They are correct and consistent with the course. There is no formula naming in the demanding parts, as in the original.
- Solutions follow the Given, Find, Principle, Formula, Conversions, Substitution, Answer, Reasonableness form. The seven Common mistakes sections are present and the Also accepted sections are present. k4 a keeps its Graph step.
- The figure description and the axis label "kk" are translated ("month").
- Delta check (88.4b, B 535): git diff shows only two lines changed. In k6 d the Answer now reads "varies strongly during the day, as the table shows", and in k5 b the third criterion now reads "Part of the heat escapes ...". Both match the approved wording. No other mention contradicts them: the k5 b model answer already says "Part of the heat", and the k6 table and its note are consistent. `practice.py check FY2/koe` is OK in all three languages.
- Hash checked at the start and the end: 05b279ee6a53ec00.
