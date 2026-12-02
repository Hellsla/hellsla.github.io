VERDICT: PASS
CONTENT-HASH: fbde69362b709559

## Blocking

## Polish
- inquiry.json siirto solution — the diagram draws the mean air resistance $1008{,}9\,\text{N}$ as if it were constant, though the Periaate says the force does not stay constant. A note saying the arrow lengths show the mean force would avoid a wrong impression (C-level, not an error).
- lesson.md Kaava, exit-ticket q1 — "$W = Fs$, vain liikkeen suuntainen komponentti" is a fair simplification at this level. Keep it.

## Checked
- I recomputed every number in one script from the task data with my own formulas. Ydinajatus: $648{,}6\,\text{N}$, $66{,}1\,\text{kg}$, $78{,}5\,\text{kJ}$. Worked example: $0{,}1541$, $v = 8{,}694\,\text{m/s}$, $h = 8{,}55\,\text{m}$, $\sqrt{2gh} = 12{,}95 \to 13{,}0\,\text{m/s}$, $a = 1{,}512\,\text{m/s}^2$, $v^2 = 75{,}6$. hissi-data $1{,}023\,\text{m/s}^2$ and its mistakes $10{,}83$ and $-0{,}643$. siirto $60{,}54\,\text{kJ}$, with mistakes $45{,}91$, $14{,}63$ and $31{,}29$. check-2 $48{,}27\,\text{kg}$, with mistakes $61{,}73$ and $473{,}55$. piirra $T = 149{,}6\,\text{N}$ against $G = 176{,}6\,\text{N}$. All of them match.
- Three-slope table ($h = 6{,}0\,\text{m}$, $\mu = 0{,}10$). I get $x_1$ = 10,39/16,48/34,03 m, $v$ = 9,866/9,240/7,138 m/s and $x_2$ = 49,61/43,52/25,97 m. Each row sums to $60{,}0\,\text{m} = h/\mu$, and $\tan\alpha > \mu$ holds on every slope. The frictionless speed is $10{,}85\,\text{m/s}$.
- Lift graph data (figures.py). The readings are 650 N for 1,0–3,0 s and 550 N for 9,0–12,18 s. The stopping time $2{,}046/0{,}643 = 3{,}18\,\text{s}$ brings the lift back to rest, so the graph is consistent with itself and with the stated readings 589/650/550 N.
- Hero figure "mittakaavassa": the hill is 13 m high with slopes of 35° and 16° and $\mu = 0{,}25$. Both flags stand at $h/\mu = 52\,\text{m}$, and $\tan 16^\circ = 0{,}287 > 0{,}25$, so the sled does slide on the gentle side. Consistent.
- Worked-example force diagram, checked against its SVG coordinates. $N = G\cos 20^\circ$, $F_\mu = 0{,}2N$ and $G_x = G\sin 20^\circ$ are to scale. N is perpendicular to the slope and points outward. Friction starts at the uphill corner of the contact face and points up the slope. Components are dashed, and $v$ and $a$ are off the body and point down the slope. The equations follow from the diagram.
- "kolme" figure. Lift: N is longer than G and $a$ points up. Parachute: $F_\text{v} = G$ and $a = 0$. Sled: N is perpendicular to the slope, friction points up the slope and $a$ points down the slope. All three agree with the motion. No third-law pairs share a diagram, and no velocity or acceleration is drawn as a force.
- Models and conditions are stated where they are used. $W_\mu = -\mu mgx$ assumes a straight surface, the same $\mu$ throughout and no extra perpendicular force. $h/\mu$ assumes small air resistance and a short bend, and the slope must satisfy $\tan\alpha > \mu$. The bend's direction of effect is right.
- Correct options. Each prediction, check and retrieval item has exactly one correct option, and each distractor's feedback names the actual error. The scale reads the normal force and depends on acceleration, not speed. At terminal velocity air resistance does negative work.
- Energy wording follows the guardrails: energy becomes "sisäenergiaksi", never "lämmöksi", and the term "liukukitka" is used throughout. The summary's claim that the floor's normal force does work in a moving lift is correct.
- Significant figures: 8,69, 61 kJ, 48,3 kg and 1,02 m/s² are each justified by the limiting datum.
