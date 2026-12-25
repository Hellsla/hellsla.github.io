VERDICT: FAIL
CONTENT-HASH: c990c70033233449

## Blocking
- inquiry.json:265 (koe-3, solution, Järkevyys) — **A**, assessment/quantitative. "… ≈ 2,3 värähdystä, eli kaksi täyttä huippua ja vähän päälle, kuten kuvaajassa" is false for the graph on the screen: with T = 2,20 s the peaks are at T/4 + nT = 0,55 s, 2,75 s and 4,95 s, so data set 3 shows three peaks (points 8,24 cm at 4,9 s and 8,34 cm at 5,0 s). — Fix: count oscillations, not peaks, e.g. "eli kaksi täyttä värähdystä ja vähän yli neljäsosa kolmannesta; siksi kolmas huippu on aivan kuvaajan oikeassa reunassa".

## Polish
- inquiry.json:375 (siirto) — the deck is said to oscillate at 0,50 Hz "kun sillalla juostaan tahdissa", but runners take about 2,5–3 steps per second, and a driven deck oscillates at the driving rhythm; 0,50 Hz would be one step in 2 s. The answer is unaffected. — Drop the cause ("Riippusillan kansi värähtelee tuulessa pystysuunnassa …") or change the source of the motion.

## Checked
- All lesson and inquiry numbers recomputed with own script: example 0,60 s, 2,618, 2,0 cm; degree-mode 0,046 and 0,18 cm; siirto 3,804 cm; check 2 0,556 Hz; check 3 0,800 s and 1,25 Hz.
- Every numeric mistake value reproduces the error its feedback names (0,0877; −3,8; 1,11; 0,185; 1,1; 0,455).
- Koe 1: d = 1,85 / 0,13 / 3,70 cm at A = 3 / 6 / 12 cm; koe 2: N = 6 / 3, f = 1,25 / 0,625 Hz; same in the running sim's simState.
- Koe 3: the best grid fit is A = 8,5 cm, T = 2,20 s, d = 0,127 cm; neighbours T ± 0,05 s give 0,84–0,89 cm.
- Sim in the browser: noise at most 0,25 cm, weight follows the data, marker the model, playback stops at 5 s; limits stated in the model box.
- Definitions of T, f, A, x and equilibrium agree in theory, summary, feedback and exit ticket; condition for x = A sin(2πt/T) stated at each use.
- Circle derivation and quarter points; fit constants A, B, C, D and the sign of C.
- Figures osat, kuvaaja, ympyra, sovitus, tarkistus-kuvaaja and the four options: scales, T and A right.
- Choice items: exactly one correct option each; distractor feedback right.
- Scope: no ω, no later-chapter dynamics; radians only as the sine's argument.
