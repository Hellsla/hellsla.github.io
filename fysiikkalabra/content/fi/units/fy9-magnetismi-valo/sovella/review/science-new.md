VERDICT: PASS
CONTENT-HASH: 73713bb341f34292

Round 2 (re-review of the fixes in commit b26f15d4, fi, en and fi-easy).

## Blocking
None. All five round-1 items are fixed:
1. s12 c tolerance is now 0,04 ($12\,\text{mm}$ is $3{,}2\,\%$ off), and s16 b $v$ is now 0,03 ($0{,}15\,\text{m/s}$ is $2{,}0\,\%$ off). The rounded model answers now pass.
2. s14: $T = 8{,}00\,\text{ms}$ in the task, solution and rubric. $f = 125\,\text{Hz}$ with three significant figures is now consistent. No $8{,}0\,\text{ms}$ is left in any language.
3. s15: $5{,}0\,\text{V}$ and $2{,}0\,\text{A}$ are now the effective values of the transformer secondary, and rectification and smoothing are explicitly ignored. Part b asks for the transformer's output power. The source_note says modern chargers are switch-mode. $N_2 = 100$, $P_\text{otto} = 11{,}96\,\text{W}$ and $\eta = 84\,\%$ still hold.
4. s15 c now asks about the laminated core, which matches criterion 4 and the solution.
5. s16 d now asks how to test the prediction. The solution gives that test, and criterion 4 matches it.

## Polish
- s12 a (the `math` criterion still requires the unasked remark that $v$ does not depend on mass or charge) and s13 a (the `uncertainty` criterion) are unchanged. Neither is blocking.
- s14 d: $191\,\text{V}$ is now justified by $230\,\text{V}$, but $t = 2{,}0\,\text{ms}$ has two significant figures. The reason is still weak. The tolerance accepts $1{,}9\cdot10^2\,\text{V}$ either way.
- s15 b Järkevyys: "laturin sisäenergiaksi" is fine under the stated simplification. "muuntajan" would match the new wording better.

## Checked
I recomputed every changed value:
- s11 c: $0{,}403\cdot0{,}010/500 = 8{,}06\,\mu\text{Wb} \to 8{,}1\,\mu\text{Wb}$. The rubric and solution now agree.
- s13 d alternative: $0{,}91\cdot10^{-3}\cdot9{,}81/0{,}046 = 0{,}194\,\text{T} \to 0{,}19\,\text{T}$. The old $0{,}20$ was wrong and is now corrected. It lies within the 0,04 tolerance of $0{,}195$.
- s14: $f = 125\,\text{Hz}$, $U = 12{,}0\,\text{V}$, $u(2{,}0\,\text{ms}) = 191\,\text{V}$.
- s15: $\eta = 0{,}836$.

Other checks:
- The s11 and s13 sum blocks were only re-wrapped. The terms and totals are unchanged (9,5 and 23,5; 20,8 and 22,75).
- s11 a: justifying the two significant figures by $0{,}050\,\text{m}$ is correct.
- The s11 d rubric now says "käämin kehyksen pyörrevirrat".
- s13 c now says "etelänapa", and its hint now names the middle finger as the force direction, which is correct.
- s15 c now uses "vastajännite".
- en and fi-easy carry the same changes: tolerances, $8{,}00\,\text{ms}$, the s15 text and the extended questions.

`python3 scripts/practice.py check units/fy9-magnetismi-valo` returns OK for fi, en and fi-easy (16 tasks, 247 points each). The unit hash was unchanged from start to end.
