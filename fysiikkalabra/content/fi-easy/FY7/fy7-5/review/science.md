VERDICT: PASS
CONTENT-HASH: 2b474d91810c3150

## Blocking

## Polish
- content/fi-easy/FY7/fy7-5/lesson.md:168 (rod figure, pics/fy7/fy7-5-rod.webp) — the aria-label calls the crosses evenly spaced, but the picture has unequal columns and none around the rod, although the field is uniform there too; the text and forces are right. — Space the crosses evenly across the whole region when the picture is next redrawn.
- content/fi-easy/FY7/fy7-5/inquiry.json:197 — the criterion says e·Δt is the same at every speed. At the optional 0.15 m/s the readout is −30.0 mV and a rounded 0.67 s, so the student gets −20.1 mV·s. — Add "to rounding accuracy" in the page's language.
- content/fi-easy/FY7/fy7-5/inquiry.json:3 — `contribution` (not shown to students) says "jännite on vuon kuvaajan kulmakerroin"; the slope must be multiplied by −N. The page text itself is right. — Write "jännite saadaan vuon kuvaajan kulmakertoimesta".

## Checked
- Recomputed the pause boxes, worked example, retrieval, error-spotting, transfer, rod check, exit ticket and every listed mistake value with my own formulas: all agree with the text.
- Ran the simulation on this language's preview page at 1280 px: v = 0.05, 0.10, 0.15, 0.20 m/s (N = 10) and N = 1, 5, 20 give e = −NBlv, Δt = l/v and 0 inside.
- sim.js: overlap, flux, sign and phase times implement the stated model; the field tint is now one even colour. Assumptions (sharp edge, no current, no braking) are stated.
- koe-1 isolates v and koe-2 isolates N; both record keys the simulation gives after a run.
- Flux graph to scale: breakpoints 0.5/1.5/2.5/3.5 s, 2.0 mWb, ∓20 mV; e is minus N times the slope.
- Rod figure: B into the page, v right, magnetic force on the electron down, electric force up, E down, lower end negative.
- Flux figure: 5, 3 and 0 lines through the loop. Faraday figure: opposite deflections in and out, zero at rest.
- Every choice task has exactly one correct option; each distractor is wrong and its feedback is right.
- Conditions stated where used: Φ = BA, e = vBl, average versus instantaneous voltage. The exit ticket now uses the tangent slope. No self-induction; scope fits FY7.
- Compared with the Finnish text: same numbers, answers, tolerances, correct options and figure geometry; no physics meaning changed in the simplified sentences.
