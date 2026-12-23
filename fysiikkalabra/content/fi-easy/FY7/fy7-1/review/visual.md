VERDICT: PASS
CONTENT-HASH: 563f23020ab31b49

## Blocking
(none)

## Polish
- [Minor] inquiry.json howto — two sentences in a row with "myös", and the arrow keys do not move the compass in screen directions (at 0° the up key moves it east) — "Voit myös vetää kompassia hiirellä tai sormella. Näppäimistöllä valitse ensin kompassi. Ylös- ja alas-nuolet muuttavat etäisyyttä. Vasen ja oikea nuoli muuttavat suuntaa."
- [Minor] inquiry.json prediction feedback — "nopeammin kuin kääntäen verrannollisesti etäisyyteen tai sen neliöön" is heavy for Selkeä suomi — "Jos kenttä olisi kääntäen verrannollinen etäisyyteen tai sen neliöön, se heikkenisi paljon hitaammin."
- [Minor] lang/fi-easy.json fy7-1 "selite" and "kuva_alt" — mention only mouse or finger — add the arrow keys.
- [Minor] sim.js compass handle — accessible name is just the two slider labels, value text is bare numbers ("11, 15") — name the compass and give units.

## Checked
- Delta. Opened sim-390, sim-1280, stage-tutki-390-1; keyboard operation of the compass handle (arrows write r and φ).
- preview/fi-easy was built before the last wording fix (old "suoraan verrannollinen" text). Not rebuilt: the current source sentences were substituted into the loaded page in the browser; checked the solution at 390 px (wraps cleanly). The prediction feedbacks show only after measurements; their wording was judged from the diff.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 4
