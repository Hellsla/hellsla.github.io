VERDICT: FAIL
CONTENT-HASH: 2d2e51f58cae6714

## Blocking
- solutions.md:150 (L2-05, Vastaus) — **A**: "kolme merkitsevää numeroa kuten suoralta luetussa kohdassa" is false: the point read is (0,75 m; 3,03 s²), and 0,75 m has two significant figures, so the stated reason would give 9,8 m/s². The change replaced the point (1,00 m; 2,01 s), which did have three — fix: read and write the point as (0,750 m; 3,03 s²) in Kuvaajan lukeminen and Sijoitus (and in the answers.py comment), or answer 9,8 m/s² with two figures.

## Polish
- lessons/FY5/fy5-9/answers.py:34 (L2-07) — the comment still ends "-> 7,2 %", while the key and the solution now say 7 % — fix: "-> 7 %".

## Checked
- Delta review, round 1: only the diff since e896269ab96fc0db was judged.
- L2-05: 3,03/0,75 = 4,04 s²/m, g = 9,772 m/s²; the point is on the line and is not a data point.
- L2-06: 0,49/0,250 = 1,96 s²/kg, k = 20,14 N/m; the point is not a data point; two figures from t10 are right.
- L2-07: 7,17 %; a timing uncertainty of 0,2 s moves it to 6,2–8,2 %, so "noin 7 %" and its reason are right. The window 6,65–7,35 accepts 7; 7,2 and 7,17.
- L3-05 a: 0,5494 s from the formula, 0,5504 s with the factor 1,0019; the added remark is right and agrees with the lesson's table.
- Hash 2d2e51f58cae6714 at the start and the end.
