VERDICT: PASS
CONTENT-HASH: e196fb1f00536ae4

## Blocking

## Polish
- content/fi-easy/FY4/fy4-2/inquiry.json:101 — The distractor's "jarrutus päättyy" and exp-2's title "jarrutus ja kääntyminen" (line 184) still bring brakes to mind. That is acceptable now: the prompt states that the acceleration stays the same, so the option is clearly wrong. If you want, word it as "hidastuminen päättyy".

## Checked
- pred-2 prompt (line 89): it now states the model ("hidastuu tasaisesti: sen kiihtyvyys pysyy koko ajan samana") and does not give the value. The previous B finding is fixed. $a = (0 - 6{,}0\,\text{m/s})/3{,}0\,\text{s} = -2{,}0\,\text{m/s}^2$ follows from the prompt.
- pred-2: exactly one correct option, the backward motion with $a = -2{,}0\,\text{m/s}^2$. With constant acceleration, both "jää paikalleen" distractors and the "kiihtyvyys muuttuu positiiviseksi" distractor are wrong, and each one's feedback says why correctly.
- pred-2 feedback numbers recomputed: $v(2;\,3;\,4\,\text{s}) = +2{,}0;\ 0;\ -2{,}0\,\text{m/s}$. They agree with exp-2's initial state.
- exp-1 numeric prompt (line 280): the right endpoint $(4{,}2\,\text{s};\,16{,}2\,\text{m})$ lies on the tangent $x = 9 + 6(t-3)$ of $x = t^2$. The slope is $14{,}4/2{,}4 = 6{,}0\,\text{m/s}$. The prompt, hint and solution (line 295) all agree, and so does the answer 6.0.
- exp-1 reasonableness check: the mean velocity $9{,}0\,\text{m}/3{,}0\,\text{s} = 3{,}0\,\text{m/s}$, which is less than $6{,}0\,\text{m/s}$, as it should be.
- Hero/strobe pictures and lesson.md figures: approved by the teacher (carry), not judged.
- Captures opened: none.
