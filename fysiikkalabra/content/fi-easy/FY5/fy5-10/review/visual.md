VERDICT: PASS
CONTENT-HASH: 3f82da5720546683

## Blocking
- none

## Polish
- [Minor] fy5-10-sim-390 — the controls (Aalto, Lähde, Jännitys) sit tightly together on a phone, and the value line sits between the graph and the buttons at 1280 px; both are readable and unclipped — no action needed.
- [Minor] sim "Tauko" label (running state) — not visible in the captures (the simulation starts paused); read in the diff only: "Tauko" is a short, clear label — no action.

## Checked
- Delta: sim.js removed the note line under the simulation ("Ylhäällä on aalto yhtenä hetkenä…") and renamed the button label "Pysäytä" to "Tauko". Opened fy5-10-sim-390 and fy5-10-sim-1280.
- The canvas, axes, labels (LaTeX $P$, $y$, $t$, $v$), readout and controls are intact and unclipped. The "Käynnistä" and "Alusta" buttons are visible. The lead paragraph below still explains the picture, so removing the note loses nothing.
- The figures.json and lesson.md changes are teacher-approved figures, covered by carry. The earlier fig-2 drawn-label note (harvennus) is already queued.
- Not opened (a button-label-only and note-removal change leaves them untouched): theory, exercises and stage captures.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
