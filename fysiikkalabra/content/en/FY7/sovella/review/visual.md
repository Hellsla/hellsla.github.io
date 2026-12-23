VERDICT: FAIL
CONTENT-HASH: f8ba644675820dbf

## Blocking
- [Major] content/en/FY7/sovella/solutions.md s1 a — the list is not rendered: literal "- " hyphens run inside the paragraph. NYT: "...points upwards.⏎- For the ion to travel straight, ...⏎- The velocity $\overline{v}$ is drawn..." -> UUSI: the same sentences without the "- " markers, as ordinary prose (or a blank line before the list, then check the page).
- [Major] solutions.md s1 d, s2 a, s3 c, s4 c Answer lines — only the first result is set in the answer box; the second half follows as a fragment ("And Δx ≈ 7.2 cm: …", "And U ≈ 9.9 V, …", "Which is about 14 % below…", "And θ ≈ 13.8°, …"), so half of the answer reads as a note. Start each with words, as koe k6 does:
  - s1 d NYT: "$B \approx 0.207\,\text{T}$ and $\Delta x" -> UUSI: "The field is $B \approx 0.207\,\text{T}$ and the distance $\Delta x"
  - s2 a NYT: "$f \approx 33\,\text{Hz}$ and" -> UUSI: "The frequency is $f \approx 33\,\text{Hz}$ and"
  - s3 c NYT: "$U_\text{mine} \approx 17.2\,\text{kV}$, which is" -> UUSI: "The voltage left at the mine is $U_\text{mine} \approx 17.2\,\text{kV}$, which is"
  - s4 c NYT: "$\alpha_\text{r} \approx 80.4^\circ$ and" -> UUSI: "The angles are $\alpha_\text{r} \approx 80.4^\circ$ and"

## Polish
- [Minor] tasks.json s4 b criterion — NYT: "radiated power of the billet" -> UUSI: "radiated power of the slab".
- [Minor] fy7-s5 graph (figures.py) — the reading ring at (1300; 0.780) sits on the measured point (1313; 0.788), so the gradient seems read from data. NYT: point (1300; 0.780) -> UUSI: (1200; 0.720), also in solutions.md and the criterion.
- [Minor] tasks.json/solutions.md s2 — "effective value" while chapters and exam mostly say "rms value". NYT: "the effective value of the voltage" (s2 a) -> UUSI: "the rms (effective) value of the voltage".

## Checked
- Read in full: tasks.json (s1–s5), solutions.md. Figures judged from captures.
- site/en/FY7-sovella.html, all details open: all 390 px tiles (whole page); all 6 figures at 390; all 1280 px tiles as thumbnails.
- Own captures (scratchpad/caps/vis_fy7ks); no KaTeX errors or horizontal overflow. Values not recomputed (science).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
