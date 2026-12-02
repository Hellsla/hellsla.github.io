VERDICT: PASS
CONTENT-HASH: 22831973392a4008
## Blocking

## Polish
- **Minor (6, B)** fy4-s1 data / source_note / solutions a): table 1 is constant-acceleration data, but part e's drag model ($a = a_0 - kv^2$, $a_0 = 0{,}449$, $k = 0{,}00432\,\text{m}^{-1}$) says run A's acceleration falls from $0{,}43$ to $0{,}33\,\text{m/s}^2$ over the same speed range (2,1 → 5,2 m/s). Integrated, that bends the $(t, v)$ curve by about $0{,}1\,\text{m/s}$ at mid-run, and the noise std is $0{,}027$. Yet the model answer says "kiihtyvyys on lähes vakio". The slope and $\mu$ results do not change (the mean $a$ matches: $0{,}386$ vs $0{,}390$). Fix: regenerate vA (and vB) from the drag model plus the same noise, or drop "kiihtyvyys on vakio" from the source note and say in a) that the line gives the mean acceleration.
- **Minor (2, B)** fy4-s3 d) model answer and the third criterion: "Δv on sama, oli selkänoja jäykkä tai joustava" holds only for a seatback that yields and absorbs energy. A springy one that rebounds makes the occupant's Δv larger, and rebound is a known whiplash factor. Fix: "joustava, energiaa vaimentava (takaisin ponnahtamaton) selkänoja".
- **Minor (6)** fy4-s3 e) "eli laskettu arvo on alaraja" is true only for this one assumption, because the next two bullets can lower $v_\text{B}$. Fix: "tämän oletuksen osalta laskettu arvo on alaraja".
- **Minor (6)** tasks.json fy4-s3 b units_precision gives "$\approx 50\,\text{km/h}$", while the conclusion criterion and the solution give $49\,\text{km/h}$ ($13{,}64\,\text{m/s}$). Fix: use $49\,\text{km/h}$ in both.

## Checked
- One script recomputed every number from the task text. All agree with answers.py: $g\sin\alpha = 0{,}684$, $g\cos\alpha = 9{,}786$, fit slopes $0{,}3895$ and $0{,}2447$ (the circled reading points lie on the fitted lines), $\mu_\text{A} = 0{,}030$, $\mu_\text{B} = 0{,}045$, accepted ranges inside the tolerances, $\Delta\mu = 0{,}002$ (reading and $\pm 0{,}1^\circ$), $a_0 = 0{,}449$, $\mu_\text{A0} = 0{,}024$ (range $0{,}022$–$0{,}026$), $C_dA \approx 0{,}50\,\text{m}^2$ (plausible). FBD fence values: 706,32 / 704,60 / 21,19 N. Zipline: $17{,}16\,\text{m/s} = 61{,}8\,\text{km/h}$, $F = 29{,}1\,\text{N}$ (4,8 % of the weight), 57 % turned to internal energy, $13{,}57\,\text{m/s}$ (via 29 N: $13{,}58$). Collision: $v' = 7{,}86\,\text{m/s}$, $v_\text{B} = 13{,}64\,\text{m/s}$, $E_\text{k}$ 158 → 91 kJ (42 %), $F = 4455\,\text{N} = 6{,}7\,mg$, friction impulse $\le 2605\,\text{N·s}$ (11 %), $v_\text{B} \le 15{,}2$, and $\mu$ would have to be 0,50 for 40 km/h.
- Collision figure: $p_\text{B} = p'$ to scale; the velocity ratio is right.
- Points add up in every part (19, 14, 16). Every criterion asks only what the task gives. "Hyväksytään myös" covers line fits, the 29 N route and Newton II plus kinematics.
- Physics: the cable force does no work; $N = mg\cos\alpha$; drag is a systematic error with the right sign and A affected more; momentum is used only over the short collision (the friction force of 21,7 kN is about 4 times below the 82 kN collision force); the impulse and Newton I explanation of whiplash; P1 wording kept. Scope is FY4 only. Significant figures are justified.
- Hash 22831973392a4008 at start and end.

## Scores
Physics 5/5 · Quantitative 5/5 · Internal consistency 4/5 · Assessment 5/5 · Scope 5/5
