VERDICT: FAIL
CONTENT-HASH: 2e764754c22f5030

Audit (full), unit fy9-moderni (fi), round 1. The hash comes from `units.py hash fy9-moderni` and was the same at the start and at the end. (`practice.py hash FY9` gives the hash of an empty input and was not used.)

## Blocking

1. **Major, A (assessment): the rubric's precision criteria contradict the solutions.** The worst case is **s2 b**. The rubric's `units_precision` says "$v \approx 7{,}1 \cdot 10^{3}\,\text{km/s}$ … kaksi merkitsevää numeroa kuten Hubblen vakio". But $v = cz$ does not depend on $H_0$. The solution gives "$v \approx 7080\,\text{km/s}$, kolme merkitsevää numeroa kuten aallonpituuksien erotus $15{,}5\,\text{nm}$", which is correct (my value: $z = 0{,}02362$, $v = 7080\,\text{km/s}$). A student who follows the solution would lose the point. The same contradiction appears in four more parts:
   - s1 d: the rubric gives $1{,}4 \cdot 10^{12}$ and $0{,}33\,\text{ng}$; the solution says $1{,}44 \cdot 10^{12}$ and $0{,}327\,\text{ng}$ "kolme".
   - s3 c: the rubric gives $6{,}6$; the solution says $6{,}61 \cdot 10^{-34}$ "kolme".
   - s6 a: the rubric gives $37\,\%$ and $1{,}3 \cdot 10^{20}$; the solution says $37{,}2\,\%$ and $1{,}34 \cdot 10^{20}$ "kolme kuten tehot".
   - s6 b: the rubric gives $1{,}7 \cdot 10^{3}\,\text{kg}$; the solution gives $1650\,\text{kg}$ and $1{,}51\,\text{kg}$.

   In s9 b, the reason "kaksi … kuten nopeus $8400\,\text{km/s}$" breaks the house rule (P7: those trailing zeros are significant). The real limit is $H_0 = 72$.
   **Fix:** in each part, make the rubric detail and the solution give the same rounding, and give the reason from the quantity that actually limits the result.

## Polish

2. **Minor, B: s7 a, and the solution of d.** "$2{,}05\,\text{MJ}$ on laserien polttoaineeseen tuoma energia". The article only says "Kokeeseen kului energiaa 2,05 megajoulea" (I fetched and read it). This was the laser energy delivered to the target, and only a small part of it reached the fuel capsule. The rubric a criterion requires the wrong reading. **Fix:** "laserien kohteeseen tuoma energia". The conclusion "polttoaineesta vapautui enemmän" still holds.
3. **Minor, B: s4 b, solution.** "Kun ikkunat ovat kiinni, radonia hajoaa ja tulee sisään yhtä paljon". In steady state, the inflow equals decay plus removal by the air exchange. The decay rate is $\lambda = \ln 2/(3{,}8 \cdot 24\,\text{h}) = 0{,}0076\,\tfrac{1}{\text{h}}$, which is far below a normal air exchange of about $0{,}5\,\tfrac{1}{\text{h}}$. So the sentence is true only with no ventilation at all. **Fix:** "sisään tulee yhtä paljon kuin hajoaa ja poistuu ilmanvaihdon mukana".
4. **Minor, B: s4 c.** The solution and rubric criterion 1 both say that each photon "joko kulki … läpi tai absorboitui". At $60\,\text{keV}$ in soft tissue, Compton scattering is the main interaction. **Fix:** add "tai sironnut".
5. **Minor, B: s6 b.** The text never says that all fissions are uranium-235 fissions. In a real PWR, plutonium-239 provides a large share of them. **Fix:** add this as an assumption in the bullet list.
6. **Minor, internal consistency: s8.** s8 calls $\mu$ "vaimennuskerroin", while unit.md calls it "heikennyskerroin". **Fix:** use one term.

## Checked
One script recomputed every answer and intermediate value of the nine tasks, and every number in the inquiry, from the task data with my own formulas. All agree within 0,3 %, including:
- every mistake value (aineisto, rontgen, radiohiili, fuusio, suojaus, tarkistus-2);
- the least-squares fits for s3 ($k = 4{,}127 \cdot 10^{-15}\,\text{V s}$, $b = -2{,}243\,\text{V}$) and s5 ($T_{1/2} = 153{,}1\,\text{s}$, raw $157\,\text{s}$, two-point $150{,}8\,\text{s}$);
- the aluminium correction of the aineisto task ($5{,}50\,\text{mm}$).

I also checked:
- The fotonit and puolitus figures are to scale.
- Points add up: 15, 15, 20, 15, 15, 15, 15, 13, 13, which makes 136.
- Each choice item has exactly one correct option, and the distractor feedback is right.
- The scope is FY8 plus FY2–FY3 energy, and the example data are labelled.

## Scores
- **1 Physics and mathematical correctness: 3.** Every number and every theory statement is right. There is one A error in rubric precision (finding 1) and four B findings in solution side arguments.
- **6 Experimental reasoning (models, uncertainty): 4.** s3, s5 and the aineisto task use fits, subtract the background and estimate √N scatter. The s7 system boundary is explained well.
