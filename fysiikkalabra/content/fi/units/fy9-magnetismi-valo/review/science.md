VERDICT: PASS
CONTENT-HASH: e1f2d294da4b0c0e

Full review, round 1: unit.md, inquiry.json, teacher.md, exit-ticket.json, sovella/tasks.json, solutions.md, answers.py, figures.py. One independent script recomputed every number. The task figures (fy7-7/trace, fy7-2/track-sign, fy7-10/fit, fy7-5/flux-task-2) were checked against their catalogue data.

## Blocking
None.

## Polish
1. inquiry `siipi`: the mistake value $0{,}1095\,\text{V}$ uses $14\,\mu\text{T}$. A student who works out $\sqrt{52^2-50^2} = 14{,}3\,\mu\text{T}$ gets $0{,}112\,\text{V}$, which is 2 % away and may not get this feedback. Use 0.1117, or keep both values.
2. s7 a: hint 2 writes kehän pituus $\ell$ but $s = Nl$. The solution's Annettu has $\ell$, but its Periaate and Kaava have $Nl$. Use $\ell$ everywhere, as this round did elsewhere.
3. Tutki model answer: "Kuparin resistiivisyys on pienempi … joten jarrutus voimakkaampi" holds only if the walls are equally thick (only the diameters are said to be the same). Add "yhtä paksut seinämät" to the data or the sentence.
4. unit.md Virheet "Pieni kulma hilassa" uses $\theta$, but the formula block's hilayhtälö uses $\alpha$. The prior list, lt-6 and s5 use $\theta$ and $k$. The new note covers $n$/$k$; the angle symbol could match too.
5. s3 c Vastaus: "kolme merkitsevää numeroa kuten … kuvaajalta luetut arvot". The read value $23\,\mu\text{T}$ has two. The rubric's accepted range $1{,}22$–$1{,}32$ is right; only the stated reason is loose.

## Checked
- Delta since 601ff325: the $\ell$ notation and $u_0$ symbols are consistent. The $n$-kertaluku note is correct. putki-ennuste has exactly one correct option, and every distractor's feedback is right (eddy currents, Lenz, a slit breaks the current loop). Tutki: the constant-speed assumption is now stated as an assumption. It is physical: $\tau = v/g \approx 16\,\text{ms}$, so the magnet reaches steady speed almost at once.
- Recomputed and matching: hook ($174\,\text{A}$, $15{,}1\,\text{kW}$, $37{,}8\,\%$; $2{,}0\,\text{A}$, $2{,}0\,\text{W}$); lt-5 ($41{,}1^\circ$, $1{,}164$); Tutki ($18{,}69$, $34{,}62\,\text{mW}$, $0{,}45\,\text{s}$, $0{,}15\,\text{mJ}$); power line ($455\,\text{A}$, $826\,\text{kW}$, $1{,}65\,\%$, $3{,}0\,\text{GW}$); $8{,}5\,\text{V}$; siipi $0{,}391\,\text{V}$; Sirius $9925\,\text{K}$; ikkuna $3{,}42\,\text{m}$; öljy $580\,\text{nm}$ (one phase reversal, correct); transformer $0{,}24\,\text{A}$; exit ticket $2{,}42$; teacher $12{,}5 \approx 13\,\text{A}$.
- s1–s9: every answer and intermediate value matches, including:
  - rainbow $42{,}4^\circ$ / $40{,}6^\circ$ (my own minimum-deviation computation);
  - CD angles $24^\circ$ / $14{,}5^\circ$;
  - s3 least squares $k = 2{,}421\,\mu\text{T}\cdot\text{m}$, $b = 10{,}5\,\mu\text{T}$; the read points lie on the drawn line to within $0{,}5\,\mu\text{T}$;
  - s3 d: the finite-wire correction (factor 0,89) points the way the text says;
  - s5 ranges $529{,}6$–$534{,}8\,\text{nm}$, $x_3 = 2{,}66\,\text{m}$;
  - s6 relativistic $v$ only 0,5 % below the classical value;
  - s7 rounding interval contains $c$;
  - fy7-10/fit slope 1,49 through $(0{,}30;\,0{,}44)$ and $(0{,}60;\,0{,}89)$.
- Directions: the right-hand rule in `rata`, lt-3 (S pole facing the magnet), the hopping ring, and the s9 Lenz signs with no reversal at $\Phi = 0$.
- Scope: all FY7 with FY1/FY4–FY6 tools. The LHC part avoids relativistic formulas and says why the classical formula fails.
- Assessment: one correct option each; criteria add up to each part's points; total 137 matches teacher.md. Hyväksytään myös covers the alternative methods.

## Scores
Physics accuracy 5/5 · Quantitative 5/5 · Internal consistency 4/5 · Assessment 5/5
