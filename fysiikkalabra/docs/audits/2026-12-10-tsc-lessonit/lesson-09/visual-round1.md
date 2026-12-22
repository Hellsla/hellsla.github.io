VERDICT: FAIL

## Major
- [data-table, Table 1, 390 px] Raw LaTeX source is shown instead of the column labels: each row reads "Foil cup, $\Delta\varthet a\ (\text{K})$" and "Wool cup, ..." (after-390-04, after-390-05; all 10 row groups). At 1280 px the same headings render correctly (after-1280-03). Why it matters: the phone stacked-table layout repeats the column heading as a plain-text label, so the unit and symbol are unreadable and the text wraps mid-command. Fix in the shared table component (render the stacked label through KaTeX like the cell content), or, if that is not possible, make the 390 px label the plain words "Foil cup, drop (K)". Do not change the lesson text; the other tables (vocabulary, Table 2, language, criteria) are fine at 390 px because their headings have no maths.

## Minor
- [activities, work-activities] At 390 and 1280 px a line breaks right after "(" so that "(" is left at the line end and "8 min)" starts the next one: "...the readings in a table (" / "8 min)." (after-390-09, after-1280-05, also activities 1-3 in after-390-02). Fix in the shared inline-maths handling (no break after an opening bracket).
- [fig-groups, Figure 2] At 390 px the in-figure labels ("gap", "1.0 K", "mean 9.7 K", the legend line) are about 9 px and hard to read (after-390-05). Geometry is correct: dots 9.0 to 10.5 and 6.5 to 8.0, dashed means at 9.7 and 7.2, gap 8.0 to 9.0 equals 1.0 K, colour is backed by the text labels foil/wool. Raise the label size a little or enlarge the figure on a phone.
- [fig-graph, Figure 1] The leader line of "each dot is one reading" starts under the left end of "the curve follows the trend" and nearly touches it (after-1280-01). Move the second label lower or shift the first leader. Alt text and caption are good.
- [do-errors] "Name two sources of error from Table 2, if you can one random and one systematic." lacks punctuation. Write "if you can, one random and one systematic."
- [sol-ex6] The subscripts "0-2" and "8-10" use a hyphen; use an en dash "0\text{--}2". Also the display chains for Exercise 2 and Exercise 6 have their first row left of centre and the next rows indented, while the one-row blocks are centred; acceptable, matches lessons 7/8.

## Checked
- Opened all 17 phone captures (after-390-01 to 17) and all 11 desktop captures (after-1280-01 to 11).
- Figures 1 and 2 at both widths; Tables 1 and 2, vocabulary, language and criteria tables at 390 and 1280 px; all formula blocks and the six exercise solutions plus the check-yourself answers (open): units upright with thin space, aligned rows, no clipping, decimal point.
- Paragraph length, heading structure (Start, Learn, Investigate, Challenge, Exercises, Wrap-up), English tone and consistency with lessons 7/8: good. No plain number-with-unit seen in prose (the unit-less "10 and 7" in Exercise 5 is the deliberately faulty paragraph). No empty gaps beyond the usual one-column layout.

## Scores
illustrations 4 · typography 4 · English 4 · accessibility 3 (Table 1 on a phone)
