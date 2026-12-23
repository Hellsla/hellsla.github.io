VERDICT: PASS
CONTENT-HASH: 5959b8dfff6da518

## Blocking
None.

The previous blocking error is corrected: fy7-k7, "Hyväksytään myös", first item now says that the slope of $(1/\lambda_\text{max}, T)$ is $b$. A fit of the task data through the origin gives 2,756·10⁻³ m·K. This agrees with $T = b \cdot \tfrac{1}{\lambda_\text{max}}$ and with the rubric of part a.

The approved Finnish text (content/fi/FY7/koe/solutions.md) still has the wrong slope $\tfrac{1}{b}$. That is outside this verdict and needs the teacher's approval.

## Polish
- k2 d, Periaate: the magnetic force is always perpendicular to both velocity and field. The condition "kun nopeus on kohtisuorassa kenttään" is not needed for that; it only makes $\sin\alpha = 1$.
- k1 d, statement: "magneettivuon $\Phi$ muutos ajan funktiona näkyy kuvassa" can be read as if the graph showed $\Delta\Phi$. "Kuvassa on magneettivuo $\Phi$ ajan funktiona" is exact. The axis label is right.
- k1 g, Perustelu: "$P_\text{h} = U^2/R$ koko jännitteelle" could say that the whole transmission voltage is wrongly taken to be across the line.
- k3 d: "[saisi] vastus lämpöä" could be "vastuksen sisäenergia kasvaisi".

## Checked
- New own script from the task data; every answer in tasks.json is inside its tolerance, and solutions.md and answers.py agree:
  - k1: 0,08 V; 73,7°; 0,12 m.
  - k2: slope 1,797·10⁻⁵ m²/V, 1,74·10¹¹ C/kg; extreme slopes 1,690 and 1,859·10⁻⁵ from a slope scan, ±0,08·10¹¹ C/kg.
  - k3: 0,30 V; 0,060 N; 0,15 W.
  - k4: 40 Hz; 12,4 V; 0,0516 T; 2788 turns; 3,72 A.
  - k5: 3,327, 3,347 and 3,321 µm; ±27, ±12 and ±6 nm; $k_\text{max}$ = 6; 73,4°.
  - k6: 14,4 % and 0,48 %; 500 turns; 334 175 €/a; 8,98 a (9,67 a with transformer losses).
  - k7: 2,758·10⁻³ m·K; 4,8 %; 2,6 %; 9,47 µm; 5269 K; 0,78 µm at 3695 K.
- Rubric points sum to every part; tasks 20, 4 × 15 and 2 × 20 p.
- Osa 1: exactly one correct option per item; distractors wrong, explanations right.
- Lenz direction, energy argument, emissivity shift, polariser, thin film, scope: in order. Invented data is marked as invented.
- Against the Finnish exam: same points, answers and correct options; the only number difference in the solutions is the k7 correction. Model graphs are identical apart from their text descriptions.
- Hash 5959b8dfff6da518 at start and end.
