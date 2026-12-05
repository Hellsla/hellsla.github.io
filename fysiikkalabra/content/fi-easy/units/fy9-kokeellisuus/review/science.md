VERDICT: PASS
CONTENT-HASH: 418e69e7b187f44a

Round 4 (B 239): the whole fi-easy unit and task set read against the physics and the passed fi version (7ab2622e60aa4fde).

## Blocking
None.

## Polish
None.

## Checked
- **Drift against fi:** every number inside LaTeX is the same in fi and fi-easy for each task (s1–s10), each solution section, both Taitopolku sections and every inquiry activity. All non-text JSON values (points, answers, tolerances, `correct` flags) in tasks.json, inquiry.json and exit-ticket.json are the same. The five SVGs are the same apart from their aria-labels. The claims in the simplified sentences say the same physics.
- **s9 a:** the voltmeter criterion (1 p) says "volttimittari muuttuvan vastuksen rinnalle, ei sarjaan, ja ampeerimittari pariston puolella volttimittarin liitoskohtaa". This matches the task text, the model answer and the c principle $U = E-(R_\text{s}+R_\text{A})I$. Part a is still 1+1+1 = 3 p. Recomputed: $R = 2{,}3\,\Omega$ and $E = 4{,}52\,\text{V}$; $R_\text{s} = 1{,}8\,\Omega$; error $27{,}8\,\%$, or $21{,}7\,\%$ of $R$.
- **s9 d:** the reading drops by $R_\text{A}I$, "sama, kun virta on sama". This is a systematic error in the slope only. Recomputed: $U(0{,}50\,\text{A}) = 3{,}62\,\text{V}$, slope $-1{,}8\,\Omega$, and $E$ is unchanged.
- **s10:** a $1{,}451$ (worst-case ±0,5° range $1{,}372$–$1{,}536$); b $30{,}94^\circ$; c $2{,}40\,\%$ / $0{,}318\,\%$, or $2{,}39\,\%$ / $0{,}314\,\%$ from the end values, ratio $7{,}55$ ("prosentti koskee sinin muutosta" is clear); d $1{,}478$, $2{,}6\,\%$ and $0{,}8\,\%$ below $1{,}49$.
- **virhe-ja-muutos:** the only correct option is the voltmeter's zero offset. The other distractors are rightly wrong.
- **Reliability table:** systematic heat loss: water gets $15{,}8\,\text{kJ}$, so $2{,}2\,\text{kJ}$ ($12\,\%$) is lost; resolution $1{,}1\,\%$ (random); timing $0{,}07\,\%$ (random). Kinds and directions right. Worked example: $c$ mean $4755 \to 4750$, $\Delta c = 90$, $13\,\%$ high, improvement $4206 \to 4200$.
- **Drawings list:** voltmeter in parallel and ammeter in series, field lines that do not cross, angles from the normal, absorption up and emission down. "Liikevoima" appears only as a flaw. Force diagram: $G = 196\,\text{N}$, $N = 156\,\text{N}$, $T\cos30^\circ = F_\mu = 69{,}3\,\text{N}$. The arrows are to scale (0,5 px/N, T at 30,1°). Velocity is drawn apart from the forces.
- **Inquiry `lampotilan-nousu`:** $\Delta T = 10\,\text{K}$, $Q = 12\,570\,\text{J}$, $t = 209{,}5 \to 210\,\text{s}$; mistake 105 s. `parannus-kappale`: wrong and right $n$ and angles recomputed.
- `practice.py check`: OK for fi, en and fi-easy (10 tasks, 140 p). answers.py agrees. Unit hash 418e69e7b187f44a at the start and the end.
