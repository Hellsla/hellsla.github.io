VERDICT: PASS
CONTENT-HASH: 09cb2d0dd07b1508

## Blocking

## Polish
- lesson.md:25 — "Lepokitka on yhtä suuri kuin veto" holds for a horizontal pull. The figure under it says so, the sentence does not. C, but "vedetään vaakasuoraan" would close it.
- lesson.md:156 / :158 — $F_{\mu 0}$ names both static friction in general ($\le \mu_0 N$) and lähtökitka ($= \mu_0 N$). This follows the house convention and is not wrong, but students may confuse the two.
- lessons/FY4/fy4-6/sim-spec.md:1 — says the force diagram is drawn "yhdessä mittakaavassa", but sim.js:149 sets the scale per mass (`S = S0*4/m`). The canvas note states this, so students are not misled. Only the spec is out of date.
- pics/fy4/fy4-6-kalteva-ydin.webp — in the situation picture, the plank's upper end does not rest on the post, so the plank looks unsupported. This is for the visual reviewer; the force diagram is correct.

## Checked
- One script recomputed every number (Moon/Earth weight, example 48,0 N and 1,48 m/s², pred-1 3,41/6,71/8,60 N, slip 26,57°, 5,24 N, 3,22 m/s², exp-1 0,4986 with tan 26° and 27° in tolerance, aineisto 0,3504, siirto 20,31 N, check-2 0,3057, check-3 184/46/67/113 N, every mistake value and voimakuvio fence): all agree.
- $N = mg\cos\alpha$ carries its conditions everywhere. Lepokitka is only as large as needed. Lähtökitka is named in full. The model's limits are stated. Friction opposes sliding, not motion. No liikekitka.
- Worked example: symbolic first, signs from the diagram. The SVG is to scale (0,95 px/N), with the 25° arc right.
- The kitka graph is to scale (50 N, 35 N).
- Force figures: forces, directions and lengths are right, and components are dashed. Each wrong option has one error. In virhe, the error is only the vertical N.
- Every choice item has exactly one correct option, and all feedback is accurate.
- The sim implements the model. simState gives the measured keys. exp-1 isolates α and exp-2 isolates m. The slip falls between 26° and 27° as stated.
- The lesson stays within FY4 scope. Hash is the same at start and end.
