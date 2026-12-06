VERDICT: PASS
CONTENT-HASH: bc8ecd97bc6b84d3

## Blocking
(none)

## Polish
- lesson.md Esimerkki / Vertailu havaintoon — s0 = 119,0 AU (Burlaga) differs from the teacher's brief value 119,7 AU (JPL), which gives about 143 AU for February 2026; the lesson's 142,6 AU then needs the "within 1 AU" caveat. Use the brief value or state why 119,0 is chosen; science reviewer to confirm.
- inquiry.json ennuste-1 / koe-1 — the prediction is near-trivial and the sim only evaluates s = vt, so the experiment confirms the arithmetic (the packet's own warning). The real misconception is in ennuste-2 and koe-2, which work well; consider making ennuste-1 optional or merging it into koe-2's contrast.
- inquiry.json "aineisto" — asks the student to "piirrä pisteet ja sovita suora" but offers no plotting tool and then a multiple-choice; on a phone the drawing will be skipped. Say "hahmottele" or show the graph as a figure with the table.
- lesson.md Ydinajatus — the light-trails photo teaches little (its caption says it cannot show uniform motion); drop it or tie it to a question. Also "matka = paikan muutos" gives a negative Δs for v < 0 in the Pysähdy item; add "(positiiviseen suuntaan liikkuessa)" or "paikan muutos".
- inquiry.json kertaus — the retrieval plots (s, t) with t vertical, the opposite of this lesson's (t, s); use (t, s) to avoid a clash with the convention being taught.

## Checked
- Opening Voyager question is answered in reflection and the worked example; goals (linear model, s = s0 + vt, direct proportionality) covered, nothing beyond FY1 scope.
- Ennuste 2 targets a real misconception (position doubles with time); wrong-option feedback repairs it with numbers; koe-2 can refute it.
- Experiments lock s0 and v, vary t only; students compute s:t themselves (sim does not show it).
- Worked example: seven stages, one step each; day count (2922), unit conversion and 144,9 AU verified; reasonableness check present.
- Etsi virhe and the cyclist transfer have real mistake feedback and complete solutions.
- Exit ticket tests unit conversion and the s0 ≠ 0 idea.
- 390 px sim capture: controls and readout legible; 1280 px lab has sim beside experiments, text behind boxes.
- Finnish reads clearly; units in LaTeX; workload about one lesson.
- Hash matched at start.
