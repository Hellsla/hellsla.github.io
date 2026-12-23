VERDICT: PASS
CONTENT-HASH: b48d8b6e59446d85

## Blocking
(none)

## Polish
- [Minor] inquiry.json, ennusta 2, correct-choice feedback — the sentence "Suurillakin $N$:n arvoilla ... (kun $N$ oli $200$, $32\,\%$)" reads tersely — consider "(kun $N$ oli $200$, osuus oli $32\,\%$)".
- [Minor] lesson.md, Ydinajatus first paragraph — still about 190 words in one block; split before "Jarrutussäteilyn spektri" (carried from the earlier report).
- [Minor] fig-2 (rontgen) — the left bone has no leader line while the right one does (carried from the earlier report).

## Checked
- The only change is the feedback text in inquiry.json (ennusta, choice "Kymmeniä..."). Every number there is inline LaTeX, with $200$ and $32\,\%$ and the thin-space units in the same form as the surrounding text. The case endings ($N$:n, $20$:llä) are correct.
- That feedback is shown only after answering. The captures open-ennusta-1280-1 and -2 show the question and its choices at 1280 px; the question is laid out correctly, nothing is clipped, and the feedback itself is not visible in the capture.
- Before/after sheet fy8-14-ennen-jalkeen.png at 360, 390 and 1280 px in all five states. The simulation graphics are clearer after the change and nothing is clipped. Labels, axis units and the N readout read well, and the dark "ei kuvaa" state is clear.
- The earlier figure and layout checks carry over: the diff touches no figure and no layout.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
