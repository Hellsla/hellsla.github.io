VERDICT: FAIL
CONTENT-HASH: a87d1199dc24605e

## Blocking
- [Major] exercises.json L2-05 (3-?), L2-06 (3-17), L3-04 data tables — the table cells use decimal points ("41.2", "6.92", "26.56", "717.9", "5.2", "28.5") while all prose and solutions use the decimal comma. Seen in the 3-17 table capture. The Finnish convention is broken in the data a student reads. Fix: write the cells as "41,2", "6,92" and so on, or as `$6{,}92$`. Check that the answer checkers do not read these cells.

## Polish
- [Minor] figure fy5-3/karuselli (tasks 3-10 and 3-19) — the label `r_B = 1,80 m` ends on the rim of the carousel, and the outline crosses the "m". The `r_A` label also sits on the spokes. Move the labels inside the circle or shorten them. The figure is otherwise clear, to scale and has a good description.
- [Minor] L1-05, L1-08, L2-03, L2-06, L3-02, L3-03 — "Anna vastaus yksikössä m/s", "1/min" and "km/h" are plain text. L1-11 already writes `$\text{km/s}$`. Make them consistent, for example `$\text{m/s}$`. These are bare units, not number plus unit.
- [Minor] solutions.md L1-07 Vastaus — "Kaksi merkitsevää numeroa. Tulos annetaan kahdella merkitsevällä numerolla, kuten sen pyöristetyssä muodossa ilmoitetaan." says the same thing twice and the last clause is vague. Replace it with "kaksi merkitsevää numeroa kuten pyörimistaajuudessa $3000\,\tfrac{1}{\text{min}}$" or similar.
- [Minor] task cards at 1280 px (for example 3-15, 3-19) — the expand icon in the card's top-right corner overlaps the end of the first line of text. This is the shared component; refer it to the template, not the lesson.
- [Minor] the L3-04 table header `\varphi\,({}^\circ)` and the "Geostat." abbreviation in the 3-17 table are slightly cramped. Optional.

## Checked
- Contact sheets 5 and 6, which cover all of level 1, 2 and 3 with solutions open at 1280 px.
- Full-size captures: level 1 parts 8, 9 and 10 (3-9, 3-10 with the figure, 3-11), level 2 parts 3, 7 and 8 (3-14, 3-15, 3-18, 3-19 with the figure), and the stage Tehtävät at 390 px.
- Checked in the captures: the carousel figure and its description, formula chains, aligned rows, answer boxes, Järkevyys blocks, the data tables and the multiple-choice cards with open feedback.
- Not individually opened: the level 3 parts beyond the contact sheet. They looked consistent.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
