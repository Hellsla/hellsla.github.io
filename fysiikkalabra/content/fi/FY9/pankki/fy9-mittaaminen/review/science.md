VERDICT: PASS
CONTENT-HASH: 0c6b3dd791c666c6

Checked (round 3, delta): I read `git diff HEAD~2 -- content/*/FY9/pankki`. In this unit's bank files the only changes are p-11 (title), p-12 (title and stem), p-17 (fi stem, "pannulle" -> "vaa'alle"), p-24 (the second mistake and its feedback) and p-27 (stem). This holds in fi, en and fi-easy. No answer, tolerance, unit, figure, option or correct flag changed. I re-read the changed tasks in all three languages. I recomputed p-24 and p-17 and ran the values through `flJudge`/`flMistake` (templates/virhe.js) in node, and through the matching rule for a task's own `mistakes` in templates/inquiry.js part 4.

Round-2 findings resolved:
- p-24 (fi, en, fi-easy): k = (49 − 25) °C / (4,0 · 60 s) = 0,10 °C/s. 0,10 is "ok". 6,0 and 360 are "no", and each then matches its own mistake entry within 2 %. The new value 360 = 6,0 · 60 is exactly the error its feedback describes ("Kerroit luvun 6,0 luvulla 60"). The feedback is true and is the same in all three languages.
- p-27 (fi, en, fi-easy): the stem no longer mentions a figure. No figure is attached, and nothing in the task refers to one. The physics is unchanged and correct.

Other changes verified:
- p-12: the stem "kuusi mittauspistettä ja suora" agrees with the catalog description of `fy1-4/pick-centre` (six points, a line through the middle). The options and the solution are unchanged and still rely only on the description.
- p-11: title only. p-17 (fi): the wording is now right. 48,7 − 3,2 = 45,5 g, which is "ok".

## Polish
- The tier-2 numeric solutions p-21, p-22 and p-24 still give no reason for the number of figures in the answer (rule 7 (6)). This carries over from round 2.
