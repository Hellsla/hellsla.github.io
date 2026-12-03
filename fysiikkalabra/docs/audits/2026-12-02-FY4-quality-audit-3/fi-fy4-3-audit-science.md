VERDICT: PASS
CONTENT-HASH: 51a92cdb314392cb

## Blocking

## Polish
- lesson.md:372 — Tulos says that $48\,\text{kN}$ "tulkitaan tarkaksi arvoksi", so the result is not rounded. A rated thrust is a two-figure datum. — Say "$96\,\text{kN}$, kaksi merkitsevää numeroa kuten $48\,\text{kN}$". (Minor)
- lesson.md:178–253 (figures.py `systeemit`) — the right-hand diagram uses a smaller scale (0,76), so $\overline{G}_A+\overline{G}_B$ is drawn as long as $\overline{G}_A$ on the left. Two diagrams side by side suggest one scale. — Draw both at one scale, or say in the description that the scales differ. (Minor)
- inquiry.json `siirto` solution, `voimakuvio` fence — the trailer's $G = N = 1000\,\text{N}$ is invented. With the $680\,\text{N}$ pull it gives a ratio no real trailer has (≈ 100 kg). — Use a realistic weight such as 7000 N, or leave the vertical arrows unscaled. (Minor)
- lesson-answers.py — the exp-1 numeric answer ($9{,}0\,\text{m}$, which I recomputed as $\tfrac12 m v_0^2/F_\mu$) is not computed there. — Add it. (Minor)
- figures.py `collision_data` — at $t = 0{,}15\,\text{s}$ noise is added to a force of order 1e-32, which gives readings 0,03 and 0,01 N where contact has ended. — Use `F > 1e-9`. (Minor)

## Checked
- I recomputed every number in one script (scratchpad `fy43/check.py`): worked example 96 kN; sim $G$; push forces 130, 110, 100, 90 N; sliding distances 1,125, 2,25, 4,5 m and times 0,75, 1,5, 3,0 s; frictionless 12 m in 4,0 s; exp-1 9,0 m; siirto 680 N. All agree with lesson-answers.py.
- Collision data: peak −4,02 / +3,94 N; at 0,07 s −1,37 / +1,31 N, which matches the distractor feedback's "noin 1,4 N"; contact 0,05–0,15 s.
- sim.js: the integration is exact for each phase; `s`, `tl` and `vl` come from the release point; the slider allows $3{,}0\,\text{m/s}$; locking `v0` isolates `pinta`; no friction acts at rest. The model box states the limits.
- Force diagrams: curling stone (no forward force, exaggerated friction stated), car, airliner (arrow lengths 2·38,5 = 77 for $F_\text{v}$), skaters (third-law pair on separate bodies, equal lengths), lamp model. No velocity is drawn as a force.
- First law stated with its condition. Third law: same kind, different bodies. Book's $G$/$N$ correctly not a pair.
- Every choice item (kertaus, pred-1, pred-2, tormays, virhe, check-1, check-2) has exactly one correct option, and each distractor's feedback is right.
- Exit ticket and explain model answers agree with the theory.
- The lint has no `physics [...]` warnings; its four warnings are about exercises/solutions.md, which is out of scope here.

## Scores
- Dimension 1 (physics correctness): 5. No errors and the conditions are stated.
- Dimension 6, physics consistency: 5. Theory, inquiry, sim and exit ticket agree; the only figure inconsistency is the scale noted in Polish.
- Severities: all five Polish items are Minor. There are no Critical or Major findings and no A or B findings.
