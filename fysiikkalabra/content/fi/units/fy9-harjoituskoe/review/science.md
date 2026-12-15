VERDICT: PASS
CONTENT-HASH: 8f7846df7039553c

## Blocking
None.

## Polish
- s4 c Järkevyys: the line power is 114 W and the devices receive 3,17 kW. That is about 3,6 %, so "noin $4\,\%$" fits better than "noin $3\,\%$".
- s3 d: with the unrounded $f_1 = 65{,}50\,\text{Hz}$ the overtones are 196 Hz and 327 Hz. The solution gives 197 Hz and 328 Hz, which come from the rounded chain.
- s1 Hyväksytään myös d: the accepted answer is 3,12 MJ "kun tarkkuus perustellaan veden lämpökapasiteetilla". But 1,2 l has only two significant figures, so a third figure cannot be justified that way.
- s9 f Periaate: "ytimen sidosenergiaa vapautuu" is loose. The energy released equals the increase in the total binding energy of the products. The model answer ("vapautuu energiaa") is fine.
- answers.py, Osa I item 1: the stale line `12.40 * 3.1` (38 cm²) should be the item's 14,62 · 6,8 = 99 cm². Students do not see it.

## Checked
- Time plan: 25 + 60 + 4·35 + 2·55 + 25 = 360 min. Osa I gets 60/10 = 6 min per item, which matches "kuusi minuuttia". The same numbers appear in the unit.md bullets, the aria-label of the plan figure, teacher.md (fi, en and fi-easy) and `PLAN` in figures.py. The figure is to scale at 560 px per 360 min: the block edges at 39 px, 152 px and 370 px, the Osa II dividers at 206,5 px, 261 px and 315,5 px, and the leader lines at X(12,5) and X(347,5) all match. The support version is 25 + 60 + 70 + 55 = 210 min ≈ 3,5 h, and 20 + 30 + 20 = 70 p.
- The new Rakenne sentence (in the real exam Osa II has 7 tasks and you choose 4; here 8) agrees with the table, unit.json, teacher.md, the koetila setting "Osa II 4 of 7" and the en and fi-easy versions. 20 + 60 + 40 = 120 p.
- I wrote one script with my own formulas that recomputes all 30 answers in tasks.json. Every relative difference is 0,4 % or less. Every rounded value in the solutions is within its tolerance.
- The same script recomputes every intermediate value in the solutions and the Osa I answers and mistake values (99 cm², 11 %, 1,07, 0,497 s, 35,3 Ω, 3,06 eV).
- Points: 8 · 15 + 3 · 20 = 180. Every part's criteria add up to its points.
- Physics checked: the direction of static friction, $a_\text{max} = \mu_0 g$ independent of mass, the open and stopped pipe, Lenz's law and induction, the critical angle and the net force from hydrostatic pressure, the C-14 decay, and the drag model (v² through the origin).
- The fits: s9 residuals are under 0,5 °C, and s10 gives $m_\text{j} \approx m_\text{s}/3$.
- Significant figures and their reasons are correct. Scope is FY1–FY8. The hash is the same at the start and the end.
- teacher.md, 75-minute lessons: session (1) is 25 + 8·6 = 73 min and session (4) is 55 + 2·6 = 67 min, both within 75 min; 8 + 2 = 10 Osa I items, and the earlier 85-minute concern is resolved. The hash changed only by this line.
