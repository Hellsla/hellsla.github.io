VERDICT: PASS
CONTENT-HASH: c4d5780e8f5b63b7

## Blocking
None. No Critical or Major findings.

## Polish (Minor)
1. **s2 b (and s6 b), rounding reason.** In s2 b the solution says "kolme merkitsevää numeroa kuten massa", and the rubric `units_precision` asks for three, but $\eta_\text{s} = 36\,\%$ has two. s6 b's rubric also asks for three, but $\mu_0 = 0{,}60$ has two (the solution then accepts $19\,\text{kPa}$). Fix: give the answer to two figures ($P_\text{s} \approx 170\,\text{kW}$, $\Delta p \approx 19\,\text{kPa}$), state the reason, and accept three.
2. **Sovella `pallo`, rounding reason.** The solution says "$100\,\text{kPa}$, $2800\,\text{m}^3$ … noin kahden merkitsevän numeron tarkkuudella". Under P7, the trailing zeros of a given value are significant. Fix: base the two figures on $\theta_1 = 10\,{}^\circ\text{C}$ (the difference $1/T_1 - 1/T_2$) and do not name $100\,\text{kPa}$ and $2800\,\text{m}^3$.
3. **s9 d, sign of W.** The solution writes "$\Delta U = Q - W$", where $W$ is the work the gas does. The unit's theory teaches $\Delta U = Q + W$ with $W$ as the work done on the gas. The text does define the symbol, so no wrong picture is left, but it differs from the theory. Fix: write $W_\text{k}$, as the inquiry task `manta` does.
4. **s4 b, Järkevyys.** "Kone ei riko lakeja, koska se luovuttaa lähes kaiken lämmön kylmempään" is true but under-justified: giving off most of the heat does not by itself make an engine possible. Fix: add that $6\,\%$ is below the ratio $23\,\text{K} : 276\,\text{K} \approx 8\,\%$ that the small temperature difference allows (the theory's own qualitative rule).
5. **s2 b, Järkevyys.** "kymmenien omakotitalojen": $175\,\text{kW}$ running continuously is about $1{,}5\,\text{GWh}$ a year, which is roughly a hundred or more houses. Fix: "noin sadan".
6. **s9, context.** A student "lämmittää hitaasti" the gas to about $900\,{}^\circ\text{C}$. The physics is right, but the situation is not realistic, and the reasonableness step does not mention it. Fix: one sentence (e.g., a metal cylinder in a furnace), or accept as an idealised graph task.

## Checked
- **Recompute.** One script recomputed every number from the task text with my own formulas: the hook ($285{,}8$/$184{,}8\,\text{kPa}$; $-13{,}6\,\%$/$-19{,}6\,\%$), every inquiry answer and every mistake value (aineisto, luukku, pumppu, pallo, manta, tarkistus-2, tarkistus-3), and s1–s9 with every intermediate. All agree with `answers.py` and the solutions.
- **s3 ääriviivat.** A brute-force search over all range-end pairs gives the same steepest and shallowest lines ($-264{,}5$/$-294{,}4\,{}^\circ\text{C}$). The least-squares fit runs through $(0;\ 37{,}7)$ and $(80;\ 48{,}5)$. The d shift is $-290\,{}^\circ\text{C}$. The teacher.md value at $-25\,{}^\circ\text{C}$ is $34{,}3\,\text{ml}$.
- **s4 b.** $6\,\%$ is below the Carnot limit of $8{,}3\,\%$, so the claim is physically possible.
- **Figures.** pt-suorat and pv-isobaari (catalogue values) and the rengas bars are to scale. kone adds up ($350 + 650 = 1000\,\text{J}$). In the s6 force diagrams, the forces, directions and $N : F_{\mu0} = 1/0{,}6$ are right.
- **Physics.** Models and conditions are stated: ideal gas for a thin gas, constant V/T/p, total pressure versus gauge pressure, isothermal assumptions. Heat-engine causality is right (Q₂ is not a friction loss; lämpökerroin versus hyötysuhde). Every rubric's points add up (15/15/20/15/15/15/15/11/14, as in teacher.md). Every choice has exactly one correct option, and each feedback is right. The data are labelled as invented, except s7, which is sourced from TVO. No later-course physics appears.

## Scores
- 1 Physics and mathematical correctness: **4** (all correct; Minor items are rounding reasons and one symbol convention)
- 6 Experimental reasoning, physics of models and uncertainty: **5** (extreme lines, extrapolation distance, systematic versus random error, direction of each error source, honest data labels)
