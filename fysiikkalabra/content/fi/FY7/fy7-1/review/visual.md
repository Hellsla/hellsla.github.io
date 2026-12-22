VERDICT: PASS
CONTENT-HASH: 652ecf0757780170

## Blocking
(none)

## Polish
- [Minor] inquiry.json, correct-prediction feedback: "nopeammin kuin kääntäen verrannollisesti etäisyyteen tai sen neliöön" is understandable but stiff. Fix: "paljon nopeammin kuin jos se olisi kääntäen verrannollinen etäisyyteen tai sen neliöön".
- [Minor] inquiry.json, solution, Järkevyys: the two cases are worded unevenly. Fix: "Jos kenttä olisi kääntäen verrannollinen etäisyyden neliöön, suhde olisi $2^2 = 4$, ja jos etäisyyteen, $2$."
- [Minor] sim note (carried, unchanged): "Vedä kompassia hiirellä tai sormella." omits the arrow keys. Fix: add "tai siirrä sitä nuolinäppäimillä".
- [Minor] inquiry.json howto (carried): add "Ylös- ja alas-nuoli muuttavat etäisyyttä, vasen ja oikea nuoli suuntaa."
- [Minor] shared templates/sim-embed.js (carried): the handle's aria-valuetext is bare numbers, without quantity names or units.

## Checked
- Delta: the three changed sentences in inquiry.json (two prediction feedbacks, one solution).
- preview/fy7-1.html and the existing captures predate the change (stamp ffca24b2ba7096c1). No rebuild: I put the three new sentences into a scratchpad copy of the preview and captured that.
- Opened my captures: feedbacks (ok-390, ok-1280) and the solution (sol-390, sol-1280).
- KaTeX renders, decimal commas and case endings are correct, text stays inside its cards at both widths.
- Figures and sim unchanged; not re-inspected.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
