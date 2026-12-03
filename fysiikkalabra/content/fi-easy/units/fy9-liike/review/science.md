VERDICT: PASS
CONTENT-HASH: cfea436ce4f0c334

Full review (round 1): unit texts, inquiry, teacher.md, Sovella tasks, solutions, answers.py, figures.py; the diff since 80035050b94d69e0 included.

## Blocking
None.

## Polish
- unit.md, figure `kartta`: the visible label now says *siirtymä nopeuskuvaajasta*, but its aria-label still says "Matka nopeuskuvaajasta". Make the two agree.
- inquiry `aineisto`, mistake value $0{,}75$: no velocity/time ratio that can be read from the graph gives $0{,}75$ ($1{,}0$, $0{,}50$, …). The feedback "Jaoit nopeuden ajalla" will rarely be triggered.
- s3 figure: the label says $48{,}5\,\text{s}$, but the plotted fit line crosses the axis at $48{,}8\,\text{s}$; 48–49 s is accepted.
- s1 a: the sig-fig reason counts $108\,\text{km/h}$ as two figures.

## Checked
1. Definitions and models: position, displacement, distance, velocity, speed, mean velocity and mean speed are kept apart. Slope is used to step down a graph level and area to step up. The trapezium derivation is done symbolically. Every formula has its condition: constant acceleration, straight-line motion, small air resistance. The new tram example (0→$10\,\text{m/s}$ in $10\,\text{s}$, $450\,\text{m}$) matches the Tutki graph, which is to scale.
2. Causality: the gap is largest or smallest at equal speeds (s1 c, koira, tarkistus-3). Speeding up or slowing down follows from the signs of $a$ and $v$ (lt-4). At the top point $a = g$. The higher line means the larger coordinate, and "ahead" is stated with the direction (edellä; guardrail followed).
3. Numbers: my own script recomputed every answer; all agree with answers.py: s1 $12{,}0\,\text{s}$, $1{,}25\,\text{m/s}^2$, $17{,}5\,\text{m}$, $15{,}4\,\text{s}$, $307\,\text{m}$, $77\,\text{m}$. s2 $8{,}84\,\text{m}$, $0{,}625\,\text{s}$, $7{,}08\,\text{m}$, Moon $8{,}68\,\text{m}$, $5{,}87$ and $-6{,}13\,\text{m/s}$. s3 (numpy fit) $k=-2{,}31\,\text{km/h/s}$, start $9{,}8\,\text{s}$, stop $48{,}8\,\text{s}$, $481$ and $486\,\text{m}$; the ±1σ slope gives 477–496 m. s4 $81{,}8\,\text{km/h}$, $0{,}59$ and $17{,}8\,\text{km/h}$, range 65–103 km/h. s5 $0{,}94$ $(0{,}74$–$1{,}22)$. s6: numpy refit $A=-4{,}444\pm0{,}048$, $B=-0{,}0075$, $C=1{,}651$; $8{,}88$, ratio 9,3, corrected $9{,}77$, two-point value $8{,}92$. The camera correction direction is right (distance ratio $3{,}30:3{,}00$). s7 and s8 values match the catalogue figures' data. Inquiry: tram $450$, scooter $22{,}5$, moose $46{,}8$, dog $8{,}0$ (distractors $2$, $4$, $5{,}12$ reproduced), pesäpallo $-1{,}81$, lift $16{,}0$, cyclist $30\,\text{km/h}$, tangent $4{,}0\,\text{m/s}$ (figure: $x=\tfrac12 t^2$).
4. Assessment: every choice item has exactly one correct option. Each distractor is wrong and its feedback is right. Every rubric criterion asks only what its part gives and asks, and the points add up. *Hyväksytään myös* covers the other valid methods. Data are labelled as invented examples. Scope is FY1/FY4 kinematics only.
