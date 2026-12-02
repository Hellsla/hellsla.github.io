VERDICT: PASS
CONTENT-HASH: 601ff325f09a7007

Audit (full), round 1, fi. I recomputed every number in the unit text, inquiry.json, exit ticket, teacher.md and the nine Sovella tasks independently: 120 values in one script, and all agree within rounding. The rubric points add up (8 × 15 + 20 + 12 − 15 = 137 as teacher.md states; s3 20, s9 12). I checked figures fy7-7/trace, fy7-10/fit, fy7-5/flux-task-2 and fy7-2/track-sign against the catalog. All four match the data the tasks use.

## Critical
None.

## Major
None.

## Minor
1. **s3 d, intercept (the visual reviewer asked).** The text does explain b ≈ 11 µT. The task says "Anturia ei nollattu". The model answer for a) notes that the curve levels off above zero, b) flags the intercept, and d) attributes it to the Earth's field component plus the sensor zero offset, says to check it with the current off, and compares it with the 14 µT horizontal field. Missing piece: the circuit's return leads also give a nearly constant background. Fix: add it under *Hyväksytään myös*. Also, the visible `source_note` "niihin on lisätty noin $11\,\mu\text{T}$:n vakiokenttä" gives away d's answer. Fix: move that sentence to answers.py.
2. **Notation, unit.md Valo legend.** In the same legend, "$n = \tfrac{c}{v}$ taitekerroin" and "$n = 0, 1, 2, \ldots$ kertaluku" use one symbol for two quantities. The prior items, s4, s5 and lt-6 use $d\sin\theta = k\lambda$. Fix: name the clash, or use $k$/$\theta$ consistently outside the MAFY formula line.
3. **Peak value symbol.** The formula section uses $u_0$, but tarkistus-1 and s1 use $e_0$. Same for $\ell$ in the formulas against $l$ in "$e = vBl$", lt-4 and s7. Fix: pick one symbol for each.
4. **Thin film rule, unit.md.** "kun molemmat kääntävät, $2nd = k\lambda$" leaves out the case where neither reflection inverts (B). Fix: "kun kumpikin tai kumpikaan ei käännä".
5. **s2 b, ray model in a fibre.** The 0,7 µs delay of the steepest ray is a step-index multimode effect. answers.py calls the values "single-mode", and a single-mode link has no such ray spread (B, unstated). Fix: add one sentence of model assumption, or delete the comment.
6. **siipi mistake 0.1095.** This uses the rounded 14 µT. The exact horizontal component $\sqrt{52^2-50^2} = 14{,}3\,\mu\text{T}$ gives 0,112 V. Fix: widen the mistake's match, or list both values.
7. **Term, s8 c.** It uses "taittokulma", while the unit uses "taitekulma". Fix: use one glossary term.

## Checked
- Unit text: the hook numbers (174 A, 15 kW = 38 %; 2,0 A, 2,0 W) and the figure *siirto*. The conditions of every formula, the derivations ($r = mv/(QB)$, $P_\text{h} = RP^2/U^2$, critical angle) and the Virheet list.
- Inquiry: in lt-1…lt-6, aineisto (18,69 mW and its mistakes), virhe-siirto, lue-kuvaaja, rata (right-hand rule), aurinkolasit, siipi, sirius, ikkuna, oljy and tarkistus-1…3, every item has exactly one correct option, and the physics of every distractor's feedback is right. The exit ticket is correct (2,42).
- Sovella s1–s9: all answers, intermediate values and tolerances. Rainbow 42,4°/40,6° (minimum deviation). Grating 533/532 nm, small-angle values 562/692 nm, range 529,6–534,8 nm, $x_3$ 2,66 m. Cyclotron (γ = 1,0085, so the classical model is fine). LHC interval 2,99762–2,99799·10⁸ m/s, which contains c. s3 least-squares fit: k = 2,421 ± 0,027 µT·m, b = 10,5 µT, residual 0,93 µT. The 0,9 % difference in µ0 is inside the uncertainty. The finite-wire factor of 0,894 at 50 cm supports the "liian suuri" claim.
- No later-course physics is used in the solutions. The relativity remark in s7 b is framed as a limit of the classical model. The CERN facts are cited with a date.

## Scores
- 1 Physics and mathematical correctness: 4
- 6 Experimental reasoning (physics: models, uncertainty): 4
