VERDICT: PASS
CONTENT-HASH: d9ad4cb6d0c94503

## Blocking

## Polish
- inquiry.json:438 (`esimerkki-lasit`, last criterion) — the prompt gives no tilt angle, but the criterion wants a horizontal axis (exactly 90°); a smaller tilt also brings glare back — "turns the transmission axis towards the horizontal, so the reflected light has a component along it", or give 90° in the prompt.
- inquiry.json:76 (`ennuste-kierto`, step option) — "halving happens only in the first film", yet an analyser at 45° also halves (`ennuste-kolme` says so) — "Halving whatever the position happens only in the first film".
- inquiry.json:584 and 591 (`tarkistus-2`) — "laser light is already polarised" reads as general, while the theory says many lasers — "this laser light".

## Checked
- English text read in full (lesson.md, inquiry.json, exit-ticket.json, figure and sim strings); laws, conditions and directions agree with the Finnish text.
- Recomputed: two films 50; 46.65; 37.5; 25; 12.5; 3.35; 0 %; three films 0; 9.375; 12.5; 9.375; 0 %.
- Recomputed: worked example 281.8 W/m²; Brewster 53.1° and 56.3°; lake 2.128 m; laser 2.066 mW; every listed mistake value.
- Fit of the seven readings: slope 360.7 lx, uncertainty 2.4 lx, constant 14.6 lx; answer (361 ± 2) lx is justified.
- Experiments 1–3: one parameter varied, the others locked; sim.js gives i1, i2, i3 as the feedback states; initial states seen in captures or code.
- sim.js: I0/2, then Malus from the previous axis; amplitude as √I; ideal films and scale limits stated.
- Choice tasks: exactly one correct option each; distractors wrong, feedback numbers right.
- Figures: four option graphs, polariser, crossed films, three films (vector lengths 56, 48.5, 24 fit 30°), glare; Brewster angles and right angle; components at 35°.
- Malus and Brewster are marked as extension; the core path is qualitative, as the scope requires.
