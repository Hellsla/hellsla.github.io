VERDICT: PASS
CONTENT-HASH: f33e62c59f907e09

## Blocking
(none)

## Polish
- [Minor] inquiry.json `absorb`, correct-option feedback — the colon after the display formula ("= 10.2 eV:" then a lowercase "the photon has…") reads as a stray punctuation mark under a boxed block — drop the colon and start a new sentence: "The photon has exactly the energy of a jump from $n = 1$ to $n = 2$." Acceptable as it is.

## Checked
- Delta only (the change is one feedback string). The shipped sovella captures (stage-sovella-390-3/4/5, 1280-3/4) show the task closed and the solutions open. Those are intact and the layout around them is unchanged.
- No shipped capture opens the absorb feedback, so I rendered it myself from preview/en/fy14-atom-models.html: correct option answered, at 360, 390 and 1280 px (scratchpad a360.png, a1280.png opened). The two-row aligned formula fits its box at 360 px (its right bracket ends inside the box) and is centred and unclipped at 1280 px. The follow-on text wraps normally and nothing else is broken. Page scrollWidth equals the viewport at 360, 390 and 1280.
- check_layout.py at 360 px: OK; the absorb formula is not among the 9 known clipped formulas.

## Scores
illustrations 5 · typography 4 · Finnish 4 · accessibility 4
