VERDICT: FAIL
CONTENT-HASH: 4ee92e3c158fc60b (units.py hash at start and end; audit, full)

## Critical
None.

## Major
1. Target: unit.md "Kuvaajat ja kaavat koneella", formula $k = \Delta y/\Delta x$ and figure "graph" (capture fy9-koe-stage-selita-1280-2).
   Evidence: the text says "$\Delta y$ ja $\Delta x$ ovat suoran kahden pisteen pysty- ja vaakakoordinaattien erotukset", but the figure beside it labels the vertical difference "$\Delta x = 2{,}48\,\text{m}$" and the horizontal one "$\Delta t = 4{,}0\,\text{s}$", with "$k = \frac{\Delta x}{\Delta t} \approx 0{,}62\,\text{m/s}$". In the figure $\Delta x$ is the vertical leg, in the text it is the horizontal one.
   Why it matters: a student who has just read the rule can read the figure as contradicting it, in the one figure meant to teach reading a slope.
   Fix: say in the text that for a $(t, x)$ graph the slope is $\Delta x / \Delta t$ (vertical over horizontal) and name the pattern "pysty per vaaka", or draw the figure with generic $y$ and $x$ axes. The figure may wait only if the text is changed instead.

## Minor
1. Target: inquiry.json "Kaksi vastausta, yksi tehtävä", Vastaus B, capture fy9-koe-stage-tutki-390-1. The last row "F = 64 kg · 1,111 m/s² = 7,1 N" stands in a bullet of its own, so a bullet marker floats beside a math block with no label, after "Sijoitus:". Fix: put the second chain under the "Sijoitus" bullet.
2. Target: unit.md "Täydellinen ratkaisu". "Perustelu kertoo, miksi juuri tämä laki pätee juuri tässä tilanteessa" repeats "juuri". Fix: "…miksi tämä laki pätee tässä tilanteessa".
3. Target: unit.md same section, capture selita-1280-1. "Tämän kirjan mallivastauksissa vaiheet on otsikoitu lyhyesti: Annettu ja Kysytty ovat vaihe 1, Periaate vaihe 2, …" repeats the numbered figure beside it word for word. Fix: replace by one sentence that points to the figure ("Vaiheet on numeroitu kuvan mukaan").
4. Target: figure "graph". The figure stands beside the paragraph about Graphical Analysis, not beside the paragraph that explains slope reading; on 1280 the picture starts below the $k$ formula. Fix: place it after the paragraph "missä Δy ja Δx…".

## Checked
Contact sheets 1, 2, 4; fy9-koe-intro-1280 (hero, goals); stage-selita-1280-1, -2, -3 (steps and graph figures, tables, text); stage-tutki-390-1 (worked example). The second graph (fy9-koe-s2-graph, in a solution) was not opened. Sovella 1280 captures were judged from the contact sheets only (no clipping or overflow seen).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
