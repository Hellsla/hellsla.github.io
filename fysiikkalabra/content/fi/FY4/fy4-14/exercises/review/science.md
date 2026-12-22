VERDICT: PASS
CONTENT-HASH: c088f7f37033ec15

## Blocking

## Polish
- solutions.md L2-01 Kaava — "$a = 0{,}400\,g$" stands in a task whose mass is in grams; "$a = 0{,}400 \cdot g$" could not be read as a mass.

## Checked
- Delta only: L2-01 now asks the acceleration when the air resistance is $60{,}0\,\%$ of the weight.
- Recomputed: $mg - 0{,}600\,mg = ma$, so $a = 0{,}400 \cdot 9{,}81 = 3{,}924\,\text{m/s}^2 \to 3{,}92\,\text{m/s}^2$ downward. exercises.json (answer, unit, tolerance), solutions.md and answers.py agree.
- The mass cancels, so no conversion is needed; three figures from $60{,}0\,\%$ are justified.
- Physics: falling with $F_\text{v} < G$, so the shuttlecock still speeds up and $a < g$; the terminal-speed remark in Järkevyys is right.
- Force diagram spec: $G = 5{,}10 \cdot 10^{-3} \cdot 9{,}81 = 0{,}05003\,\text{N}$ down, $F_\text{v} = 0{,}03002\,\text{N}$ up and shorter, acceleration down; it matches the text and the equation. Judged from the spec: the capture on disk still shows the old task.
- Hash c088f7f37033ec15 at start and end.
