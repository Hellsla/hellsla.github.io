VERDICT: PASS
CONTENT-HASH: 8ef566f4528f6157

## Blocking

## Polish
- content/fi/FY1/fy1-8/inquiry.json:339 (tarkistus-2, Järkevyys) — Minor. Problem: "Kaikki lukemat ovat keskiarvon 0,2 s:n sisällä, koska arvio kuvaa yksittäisten lukemien hajontaa." Half the range contains every reading only when the mean is at the middle of the range. That is true here (mean 10,0 s = midrange), but the "koska" gives a general reason that is not true in general. Fix: "Tässä keskiarvo on vaihteluvälin keskellä, joten kaikki lukemat ovat 0,2 s:n sisällä siitä."
- content/fi/FY1/fy1-8/inquiry.json:311 (check-c2, fourth option) — Minor. Problem: the feedback uses battery charge that drifts between runs as its example. That is drift during the series, and holding the batteries "vakiona" does not prevent it either, so it is a weak example of why controls are needed. Fix: use a quantity that really is held constant, e.g. "jos alusta vaihtuu matosta lattiaan kesken sarjan, toistot eivät korjaa sitä".

## Checked
- Recomputed in one script: the worked example (t_min 4 s, s_min 1,68 → 1,7 m rounded up; check 4,9 %; 0,50 m → 1,19 s, 17 %), the pysähdy and exit ticket (10 s), the hook (0,50 and 0,42 m/s), virhe (0,024 m wrong, 2,4 m right), siirto (14 m; the mistake 0,14 is right), tarkistus-2 (2,0 %; mistakes 4,0 and 0,02), kertaus (2,0 s), suunnittele model (1,6 m → 4 s, five equal steps). All agree.
- Group B's record: every mean, half range, ε and v recomputed. They match the table within its rounding.
- Graph: all five points, the error bars (±0,15 and ±0,10 s), the line and the read point (5,0 s; 2,1 m) are at the right pixels. The least-squares slope through the origin is 0,419 m/s, which fits the answer 0,42 within its tolerance. The line through the origin has a physical reason (the clock starts at the line).
- The ε(t) figure is to scale: 20 % at 1 s, 5 % at 4 s and 2 % at 10 s.
- The setup figure is to scale: 150 units per metre, start to finish 300 units = 2,00 m.
- ennuste-1: exactly one correct option. A's interval ±0,10 m/s contains 0,42. B's ±0,01 m/s is consistent with about 2,5–3 % ε. The distractor feedbacks agree with the record.
- Half the range is called a simple, cautious estimate of the scatter, never the uncertainty of the mean. "Tuki, ei todistus" and the outlier rule follow the guardrail wording (exit ticket).
- The models (s = vt, ε = Δt/t) are inside FY1's scope. The constant-speed and reaction-time conditions are stated where they are used.
- The answer-positions FAIL is not physics (it is pedagogy's or the gate's).

## Scores
- Dimension 1, physics correctness: 5. Every number and claim recomputed and correct; the conditions are stated.
- Dimension 6, internal consistency (physics): 5. The theory, the record, the graph, the feedback, the summary and the exit ticket agree; only two minor wording points.
