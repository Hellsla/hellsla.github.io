VERDICT: PASS
CONTENT-HASH: 5138f0b6c5d52309

## Blocking

## Polish
- inquiry.json:770 (sovitus solution, Sijoitus) — the row reads $0{,}69315 / 0{,}01013 = 68{,}45\,\text{s}$, but that quotient is $68{,}43$. The value $68{,}45$ comes from the unrounded $C = 0{,}010127$. The answer $68{,}4\,\text{s}$ is still right. Fix: write $68{,}43\,\text{s}$, or substitute $C = 0{,}010127\,\tfrac{1}{\text{s}}$.
- inquiry.json:839 (tarkistus-3 model) — "aktiivisuus on pudonnut nollaan" is strictly not true after about $1460$ half-lives (C at this level). Fix: "käytännössä nollaan", which matches the sentence before it.
- inquiry.json:508 (sim `calc`) — "jokainen ydin hajoaa … aikavälissä $\Delta t$ todennäköisyydellä $\lambda\Delta t$" leaves out the condition that the nucleus is still undecayed at the start of the interval. Fix: "jokainen vielä hajoamaton ydin".
- sim.js:1070 / koe-2, koe-3 — when $t$ is locked, the Käynnistä button still runs the time on, so a student can leave the controlled moment $t = 20\,\text{s}$. The readout does show $t$. Fix: disable running while the adapter locks `t` (shared adapter or sim).

## Checked
- One script recomputed these with my own formulas, and all agree with lesson-answers.py and the text: worked example $97{,}6\,\text{MBq}$ (factor $0{,}17754$); Tc-99m $\lambda = 3{,}20\cdot10^{-5}\,\tfrac{1}{\text{s}}$; Etsi virhe $4{,}3\cdot10^{10}$ against $6{,}2\cdot10^{10}$ (31 % low); Ba fit $152\,\text{s}$ against $153\,\text{s}$; tarkistus-2 $5{,}0\,\text{h}$; tarkistus-3 ratio about $44\,000$, about $1460$ half-lives, Cs $97{,}7\,\%$ left; the pysähdy items, hook and exit ticket.
- Pa-234m fit redone independently with a numpy least-squares grid on the 21 printed points: $C = 0{,}010127$, $A = 376{,}6$, $B = 5{,}54$, $T_{1/2} = 68{,}45\,\text{s}$. The mistake values check out: $1/C = 98{,}7$, $C = 0{,}0101$, fit without $B$ $71{,}8$, literature $69{,}5$.
- Sim RNG run in node with sim.js's own mulberry32 code: koe-1 gives 1600/792/399/208, koe-2 gives 7, 12, 13, 7, 10 and koe-3 gives 792–815 (0,489–0,509). These are exactly the values in the predictions' feedback and in the conclusion's model answer.
- The sim implements the constant-hazard model ($\tau = -T_{1/2}/\ln 2 \cdot \ln u$). `simState` has N and frac. The experiments lock N0, T and sarja/t and vary only t or sarja. The `model` box states the limits: stable daughter, no detector, no background, model values.
- To-scale check of the Kaava graph ($\tfrac12$, $\tfrac14$, $\tfrac18$ of $N_0$ at 1, 2, 3 half-lives) and of the Ba fit figure (points, $A + B = 254{,}6$, $B$ line); the activity figure (720 kBq, $T_{1/2} = 5\,\text{h}$) checked from figures.py.
- Half-life table against NuDat (the I-131 rounding note is honest); the Mo-99 β⁻ → Tc-99m recall (Z 42 → 43).
- Predictions and checks: exactly one correct option each, and every distractor's feedback names the actual reason (no memory, independent decays, $\lambda = \ln 2/T_{1/2}$).
- Definitions agree with the glossary. The fit guardrail ("yleensä") is followed, and so are background, A not being activity, and $T_{1/2} = \ln 2/C$. All of it is inside the FY8 hajoamislaki scope and its TVT goal.
