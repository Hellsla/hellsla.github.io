VERDICT: PASS
CONTENT-HASH: c9ec631750e9b852

## Blocking

## Polish
- content/fi/FY6/fy6-10/lesson.md:225 — "kummankin varauksen kaksinkertaistaminen nelinkertaistaa" is still there. It is right if "kummankin" means both charges ($2\cdot2 = 4$), but a reader who takes it as "either one" gets it wrong. — "molempien varausten kaksinkertaistaminen" removes the doubt. (Carried over from earlier rounds.)

## Checked
- Delta: inquiry.json ennuste-1 has one figure per option (`opt-half`, `opt-quarter`, `opt-same`, `opt-slight`) and `"layout": "figures"`. The prompt, the options, `correct` and the feedback texts did not change.
- Each figure's arrow length matches its option: 0,50 L for "puolittuu", 0,25 L for "neljäsosaan" (the one correct option), 1,0 L for "pysyy samana" and 0,90 L for "pienenee vain vähän". Every distractor's picture shows the wrong claim it stands for, and only that claim.
- Recomputed $F = k q_1 q_2 / r^2$ with $q = 20\,\text{nC}$: 3,99 mN at 3,0 cm, 0,999 mN at 6,0 cm and 0,250 mN at 12 cm. These match the feedback numbers, and the ratio is 1/4.
- The figures say they are to scale. In figures.py the centre distances are 100 px and 200 px for 3,0 cm and 6,0 cm, which is right. Arrow lengths are factor × L, measured from the ball surface.
- Force diagram: both charges are positive. On each ball the force points away from the other ball (repulsion). The two forces are equal in length (a third-law pair), red as forces should be, labelled $\overline{F}_0$ and $\overline{F}$, and no velocity is drawn.
- The figure names and captions give the drawn arrow length, not a verdict. Only `opt-quarter` is marked "reveals". It sits on the correct option, whose feedback is gated by `reveal.after: koe-1`.
- Checked the 390 px capture of `opt-quarter` against the code.
- The hash was the same at the start and the end.
