VERDICT: PASS
CONTENT-HASH: 92945597f4b61392

## Blocking

## Polish
- k3 c, N tolerance 0,17: the band is $25{,}3$–$35{,}7$. With $N_0 = 800$ or $803$, this band covers readings $T_{1/2} = 3{,}01$–$3{,}34\,\text{min}$:
  - $3{,}0 \to N = 25{,}0$–$25{,}1$, just below the band.
  - $3{,}1 \to 28{,}0$.
  - $3{,}2 \to 31{,}1$.
  - $3{,}3 \to 34{,}3$–$34{,}4$.

  Part b accepts $2{,}99$–$3{,}37\,\text{min}$. To include $T_{1/2} = 3{,}0$, use 0,18 (lower edge $25{,}01$, borderline) or 0,19. This is not blocking: the exam page has no answer field, and the follow-through rule scores a 3,0 reading.
- k3 c, λ tolerance 0,05: the band is $0{,}207$–$0{,}229$, which excludes the $0{,}23\,\text{min}^{-1}$ that Hyväksytään myös accepts (and $T_{1/2} = 3{,}0$ gives $0{,}231$). 0,06 would match.
- k3 Hyväksytään myös: "(vastauskentässä sallittu vaihteluväli 26–35)". An exam has no answer field (`long_check_field` returns None for exams), so this bracket describes something the page does not have. Drop it.

## Checked
- The hash was 92945597f4b61392 at the start and at the end. Full review. Since the last PASS (46ac8e1c30d0df71), b45c3420cc changed only the k3 c N tolerance (0,08 → 0,17) and its Hyväksytään myös line. That line is consistent with the fits: a ln-fit gives $\lambda = 0{,}2180$, $N_0 = 802$, $N(15) = 30{,}5$; a nonlinear fit gives $0{,}2169$, $800$, $30{,}9$; λ from $0{,}21$ to $0{,}23$ gives $N = 34{,}3$ to $25{,}4$, all inside the band.
- One script recomputed every answer from the task data with my own formulas:
  - k1: 3,71·10⁻¹⁹ J; 5,4; 2,74 V (3,96 and 1,32 for the distractors); 20 h (7,75 h linear); 5·10⁷; 20 and 1,0 mSv.
  - k2: f; LS $h = 6{,}81 \cdot 10^{-34}$, intercept −0,11 V; read 6,76; extreme lines 7,37 and 6,18, $\Delta h = 0{,}60 \cdot 10^{-34}$. Both extreme lines stay inside all five bars (checked point by point).
  - k3: 3,18 min; 3,5 %; 11 %.
  - k4: 28,30 MeV, 7,07; D 1,11, T 2,83; 17,59 MeV both ways; 3,37·10¹⁴ J/kg; 1,1·10⁷.
  - k5: 656,5 nm; 121,6 nm; 6,20 and 2,80 eV; 365 nm.
  - k6: net and ln tables; μ 0,1137 mm⁻¹ (0,110 without background); 6,1 mm; 31,4 mm; 3,9 % (3,4 and 3,7 %).
  - k7: 0,321; 1540 MBq; 511 keV, 2,43 pm; 5,32 mSv, 0,90; 0,0022; 2,7 TBq.
  - All agree with answers.py and the text.
- Exactly one correct option in every k1 item, and every distractor's stated origin reproduces.
- Physics is right:
  - Photon counting in the photoelectric effect; absorption lines.
  - $\Delta m$ from atomic masses; Coulomb barrier and short range.
  - $\sqrt{N}$ and quadrature uncertainties; the inverse square times attenuation; extrapolation is stated.
  - Momentum in annihilation; $w_\text{R}$.
- Scope is FY8.
- The rubric points add up (practice.py check OK).
