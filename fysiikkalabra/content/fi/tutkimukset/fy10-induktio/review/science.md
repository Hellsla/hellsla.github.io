VERDICT: PASS
CONTENT-HASH: c61f12b8b2987d1e

## Blocking
None.

## Polish
1. Line 84, the new sentence on pulse area: "Kaistaleiden pinta-alojen summa on siis $N$ kertaa vuon kokonaismuutos." From $e\,\Delta t = -N\Delta\Phi$ the sum is $-N$ times the change. The text keeps the size right and line 138 asks for the area as an absolute value, so nothing is wrong. Writing "itseisarvoltaan $N$ kertaa" would make it match the formula just above.
2. Not done from the audit (Minor 3): "arvioi epävarmuus vaihteluvälin puolikkaana" (line 171) comes straight after the mean. Guardrails: half the range estimates the scatter and is never the uncertainty of the mean. Suggested wording: "arvioi toistojen hajontaa vaihteluvälin puolikkaana ja käytä sitä pisteen epävarmuutena".
3. Not done from the audit (Minors 1 and 2): teacher.md still gives no expected results ($U_\text{max} \propto v$ and $\propto N$; $S$ does not depend on $v$ and $S \propto N$). The assumptions of $U_\text{max} = cv$ (line 80) still leave out "pudotuskorkeus selvästi suurempi kuin magneetin ja käämin pituus". Line 113 asks about it and teacher.md line 10 mentions it, so this is B/C and not blocking.

## Checked
I read investigation.md, teacher.md and investigation.json in full and checked the diff of commit 46273e48d7. Hash c61f12b8b2987d1e at the start and at the end.
- New Teoria sentence: $e\,\Delta t = -N\Delta\Phi$ is the induction law rearranged, and the strip-area argument is correct. It matches $S = N\Delta\Phi$ on line 202, and ΔΦ there is per turn on average, as on line 61.
- The note "(kuvissa ja tehtävissä sama suure on $U$)" is right: the figures and the tasks use $U$ / $U_\text{max}$ for the induced voltage. With the meter's MΩ resistance and almost no current, terminal voltage ≈ emf (line 63).
- Moving the check box after Epävarmuus and before Johtopäätökset, the "Laajennus on valinnainen" note (it agrees with the tuki I box and teacher.md Eriyttäminen), the split sentence on line 138 (same claim) and removing "jonka sivut eivät ole vielä valmiina" change no physics.
- My own script: the `pulse` polyline (unchanged) gives first and second pulse areas of 4094 and 4101 px², which are equal. The peaks are 111 and 119.5 px, so the second pulse is higher and narrower, as line 200 says. $v = \sqrt{2gh}$ gives 1,40–3,96 m/s for 0,10–0,80 m. Falling 2 cm more from 0,10 m adds 9,5 % to the speed. $\Delta v/v = \tfrac12\Delta h/h$ is correct.
- These are unchanged and correct: $\Phi = BA$ with its condition, Wb = T·m², Lenz's law, the opposite signs of the two pulses, no voltage from a magnet at rest, the polarity and maximum-tool remark, the eddy currents in a metal tube, the sampling-rate systematic error, and the safety points.
