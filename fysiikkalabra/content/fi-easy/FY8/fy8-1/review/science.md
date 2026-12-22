VERDICT: FAIL
CONTENT-HASH: ede0c1b2a5dc6dae

## Blocking
- lesson.md:12 — A — "Natriumilla se on noin $2{,}3\,\text{eV}$": the lesson's value is now $2{,}36\,\text{eV}$, which rounds to $2{,}4$ (the worked example's own check uses $2{,}4$) — write "noin $2{,}4\,\text{eV}$"; zinc $4{,}3$ is right. The glossary entry *irrotustyö* has the same $2{,}3$.
- lesson.md:186 and 188 — A — the pysähdy box gives "Natriumin irrotustyö on $2{,}3\,\text{eV}$", against $2{,}36$ everywhere else — use $2{,}36$ with $3{,}00$ and $6{,}00\,\text{eV}$: $0{,}64\,\text{eV}$ and $3{,}64\,\text{eV}$; "yli viisinkertaiseksi" stays true (5,7).
- lesson.md:38 (figure energia, pics/fy8/fy8-1-energia.webp) — A — the figure says "mittakaavassa", but the picture is still drawn for $W = 2{,}28\,\text{eV}$: measured 57,4 units/eV from the red and violet arrows, level gap 130,8 units = 2,28 eV, so $E_\text{k,max}$ is drawn as 0,78 eV and labelled 0,70 eV — redraw with a gap of 135,5 units, or drop "mittakaavassa".

## Polish
- inquiry.json simulaatio.model — "Mallin tulokset vastaavat sitä, mitä … mitattiin" holds for the threshold, the intensity and the slope, not the counts — add "laadullisesti".
- sim.js picture — a glass tube passes light down to 200 nm — say in `model` that the tube has a quartz window.

## Checked
- One script with my own formulas: λ0 Na 525,4 and Zn 285,7 nm; f0 5,71 and 10,5·10^14 Hz; worked example 0,702 eV; siirto 652,6 nm; tarkistus-2 2,756 eV; exit ticket 2,10 and 2,64 eV; pysähdys 6,9·10^3 s. All agree.
- koe-3: 520 nm gives 0,02 eV and 530 nm none; johtopäätös 0,12 and 0,74 eV; ennuste-2 0,70 eV.
- Graph kuvaaja from its SVG coordinates: both f0 points, both end points and the slope triangle are to scale with the new values.
- sim.js, lesson-answers.py, sim-spec.md, inquiry.json and the exit ticket all use 2,36 / 3,66 / 4,34 eV.
- Sim read in code: E = hc/λ, emission when E ≥ W, Ek = E − W, n = 0,4·I; the experiments lock the controlled parameters.
- Exactly one correct option in each choice item; the distractors' feedback is right.
- The packet's screenshots predate the change (2,28 eV, 544 nm); I did not use them as evidence of the current page.
