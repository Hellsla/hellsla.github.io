VERDICT: FAIL

Science review, round 2, TSC Lesson 9 · Data Lab (packet `lesson-09/packet.md`). Every number was recomputed in one script, Table 3 included. All 29 captures were opened (after-1280-01…11 and after-390-01…18; 390-18 is an empty strip).

## Round-1 findings
- Major 1, **[kappale] systematic**: fixed. The sentence now reads "another systematic effect, such as a draught, acts on one cup only and does not cancel".
- Minor 1, **concepts** / **compare**: fixed. Both now say "With this course's simple rule" and "this simple rule".
- Minor 2, the mean as "the centre": fixed.
- Minor 3, **sol-ex6**: fixed. It now gives $1.3\,\text{K/min}$ and says why it uses two significant figures.
- Minor 4, **sol-ex4**: fixed. It now says "agree within our uncertainty (the partner team gives no uncertainty of its own)".
- Minor 5, the raw LaTeX in Table 1 at 390 px: gone, because the headings are now plain text. See Minor 1 below.

## Major
1. **[taulukko] practice-data (Table 3)**: the page does not show the caption. Only "Use this table only if your team has no data." appears, with the headings "Try | Wheel A | Wheel B" (after-1280-05/06, after-390-09/10). The page therefore never says what was measured (the time on a ramp) or in which unit (s), and never says the data is made up. A team with no data is told to "do every step with them" and to write "the numbers with units" (do-calc), but it cannot. The page also breaks its own rule, "a quantity and a unit in each column heading", and the house rule that example data is labelled. The other table captions (Tables 1 and 2, English for results) are not rendered either. That looks like a shared renderer issue, but only for Table 3 does the lost caption remove the quantity and the unit. Fix: put the quantity and the unit in the headings ("Wheel A, time $t$ (s)") or in the lead line, and say "made up for this course" in text that is rendered. Also add Table 3 to the Sources sentence, which still lists only "the figures, Table 1 and the exercises".

## Minor
1. **[taulukko] data-table**: the plain headings "Foil cup | Wool cup" have no quantity or unit, and the caption is not rendered. The organise paragraph does say "Every number in the table is in kelvin", so nothing is lost. Still, the model table breaks the rule stated one paragraph earlier. "Foil cup, $\Delta\vartheta$ (K)" in plain text would fit the stacked layout.
2. **[teksti] do-table**: "Copy the quantity names and units from your test plan". A team using Table 3 has no test plan, so add "or from Table 3".

## Checked, correct
- **Table 3:** the sums are 31.6 s and 28.0 s, the means 6.32 ≈ 6.3 s and 5.6 s, both ranges 0.6 s, and the half-ranges 0.3 s. The results are $6.3\pm0.3\,\text{s}$ (6.0–6.6) and $5.6\pm0.3\,\text{s}$ (5.3–5.9). The intervals do not overlap and the means differ by 0.7 s, which is more than the range. The data gives a clean "differ" case with the simple rule. Half the 0.1 s resolution is less than 0.3 s.
- **Table 1:** the half-range is now shown as 0.75 in both columns and the result as $\pm0.8$. The values agree with unc-2 and Figure 2.
- **Time budget:** input 6+8+6 = 20 min, work 8+10+12+5+10 = 45 min, wrap-up 7+3 = 10 min.
- **Recomputed again:** Ex1 to Ex6 and the exit ticket are unchanged and still correct (5.0 ± 0.2 s; 8.5 ± 0.4 and 8.0 ± 0.4 s; 61.5, 51.8 and 9.7 K; 9.72 and 7.22 K; 2.0 and 1.25 → 1.3 K/min; 3.2 ± 0.1 s, with intervals 11.6–12.6 and 11.9–12.9).
- **Figures 1 and 2** in the captures match the data and their alt texts. Fahrenheit is used only as a difference (5/9 with no 32). The wording stays "suggest" and "support".
