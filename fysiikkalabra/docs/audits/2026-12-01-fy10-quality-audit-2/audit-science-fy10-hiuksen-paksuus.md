VERDICT: PASS
CONTENT-HASH: e98134b4daccc02f

## Blocking
(none)

## Polish
- [Minor] investigation.md lines 197 and 226: the result form $d = (d \pm \Delta d)\,\mu\text{m}$ uses $d$ both for the quantity and for its numerical value, so the template reads as self-referential. Suggested form: $d = (\ldots \pm \ldots)\,\mu\text{m}$ or $d = (d_0 \pm \Delta d)\,\mu\text{m}$.
- [Minor] Lines 200–206: $\Delta a$ may be either the program's *keskivirhe* (a standard error) or half the difference of the steepest and shallowest lines, and is then added linearly to $\Delta\lambda/\lambda$ and $\Delta L/L$. The two estimates differ in kind and usually in size. This is a C-level simplification, not an error. One clause could say that the steepest/shallowest estimate is usually the larger one and matches the sum rule.
- [Minor] teacher.md line 7: "Etäisyys $L$ mitataan laserista eikä hiuksesta varjostimeen" is correct inside the misconception list (it describes the mistake), but read alone it sounds like an instruction. "$L$ mitataan virheellisesti laserista …" would remove the ambiguity. With the hair a few centimetres from the laser, the bias is only about 1–2 % at $L = 2$–$4\,\text{m}$.

## Checked
- Content hash at the start and at the end (`investigations.py hash`): e98134b4daccc02f.
- Slit minima $d\sin\theta_m = m\lambda$ with the pairwise-cancellation argument (path difference $m\lambda$ between the edges): correct. Every symbol is named. The page says the rule applies to dark points, not bright ones.
- Babinet's principle is stated for a far screen and excludes the central point. The direct beam at the centre is mentioned. The far-field condition $L \gg d^2/\lambda$ is stated. Recomputed $d^2/\lambda$: $3.8$–$15\,\text{mm}$ for a hair ($50$–$100\,\mu\text{m}$, $650\,\text{nm}$) and $0.14\,\text{m}$ for the $0.3\,\text{mm}$ wire, both well below $2$–$4\,\text{m}$. All four model conditions are listed.
- Small-angle claim: below $0.1\,\text{rad}$, $\tan/\sin - 1 = 0.50\,\%$ (at $6^\circ$, $0.55\,\%$), so "under one percent" holds. Typical $\theta_4 = 0.026$–$0.052\,\text{rad}$.
- Derivation from $x_m = \lambda L m/d$ to $a = \lambda L/d$ to $d = \lambda L/a$. A line through the origin follows from the model. Synthetic end-to-end check (exact $\arcsin$/$\tan$ data, $d = 72\,\mu\text{m}$, $L = 3.00\,\text{m}$, $m = 1$–$5$): the origin fit gives back $d$ within $0.07\,\%$. Typical $x_1$ is $13$–$52\,\text{mm}$, so "at least four minima per side" is feasible.
- Relative-uncertainty sum, $\Delta(2x_m)$ as the sum of two readings and $\Delta x_m$ as half of it, and half the label's range for $\Delta\lambda$: consistent with the guardrails. Overlapping intervals are said to show agreement, not equality.
- Side maxima at $4.7\,\%$ and $1.7\,\%$ of the centre (recomputed), which matches "muutaman prosentin tai vähemmän". The central lobe is twice as wide as the others.
- Figures: pattern minima at $\pm 66$, $\pm 132$ and $\pm 198$ px, evenly spaced. Geometry figure: $\tan\theta_m = x_m/L$, with $L$ measured from the hair. Model graph: the dashed $\Delta m$/$\Delta x_m$ corners lie on the line ($y = 197.3$ and $114.7$ px). Both schematic figures say they are schematic.
- Extension: the micrometer measures the narrow diameter, while diffraction measures the projected width. This is correctly hedged ("suunnilleen", "voivat aidosti erota").
- Laser safety (class 1/2, beam below eye level, reflections, laser switched off during changes) matches in investigation.json, investigation.md and teacher.md. Module references (FY5 mechanical waves, FY7 light) are correct.
- Recomputation script: /tmp/claude-0/-home-user-hellsla-github-io/acc8e203-140f-5db8-bef5-11d9ffe5f39c/scratchpad/hius.py

## Scores
1 physics and mathematical correctness 5 · 6 experimental reasoning (models and uncertainty) 4
