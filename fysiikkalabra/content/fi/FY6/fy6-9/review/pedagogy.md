VERDICT: FAIL
CONTENT-HASH: e18bfcb706811c39

## Blocking
- inquiry.json:20 (`hook.question`) — "Mikä latauksen aikana muuttuu niin, että akkuun kulkeva virta pienenee, vaikka laturi pysyy samana?" states that the current decreases, and the next stage asks exactly that (`ennuste-1` "Miten virta muuttuu, kun lataus jatkuu?"). Two of the four options ("pysyy", "kasvaa") are ruled out before the student commits — fix: "Mikä latauksen aikana muuttuu niin, että lataus hidastuu loppua kohti, vaikka laturi pysyy samana?"

## Polish
- inquiry.json `koe-2`, `johtopaatos` — on a phone they sit in the closed box "Lisää tutkittavaa" (stage-tutki-390-2/-3), although `ennuste-2` is revealed only by `koe-2` — fix: `"core": true` on `koe-2`.
- lesson.md "Energia latauksessa" — "Todellisissa laitteissa se jää usein alle 100 %, koska osa otetusta energiasta ei päädy määriteltyyn hyödylliseen käyttötarkoitukseen. Latauksessa näin käy aina" is heavy and contradicts "usein" — fix: "Latauksessa hyötysuhde on aina alle 100 %, koska virta lämmittää resistansseja R ja Rs."

## Checked
- Packet read in full: path, slot goals (Ah, Wh, charging circuit), predictions, option feedback, three experiments, explain tasks, worked example (7 stages), checks, exit ticket.
- Recomputed model values used in feedback and model answers (current 2,2 → 1,5 → 1,0 → 0,66 A; −0,88 A; avoin-1 times; 9,0 = 7,6 + 1,1 + 0,3 Wh); siirto and its mistake values.
- Captures opened: contact-1 to 3, lab-1280-1, theory-1280-2 and -3; figures legible.
- Not checked: the simulation was not driven; theory-1280-1/-4, tarkista and ennusta 1280 px captures not opened; exercise set not reviewed.
