VERDICT: PASS
CONTENT-HASH: 0db112225106a440

## Blocking
(none)

## Polish
- content/fi/FY7/fy7-5/inquiry.json:104 — two consecutive sentences begin "Kun liikutat käämiä itse", and the second does not say that key steps move at the slider's speed; write "Kun liikutat käämiä itse, jännite lasketaan sen todellisesta vauhdista. Raahattaessa vauhti on enintään $0{,}5\\,\\text{m/s}$, ja nuolinäppäimillä käämi liikkuu valitulla vauhdilla $v$."
- content/fi/FY7/fy7-5/inquiry.json:67 — "yhtä paljon kenttää tulee käämin alueelle kuin sieltä lähtee" suggests a flowing field; write "Kentän sisällä käämin läpi kulkeva vuo $BA$ pysyy samana, koska kenttä ja pinta-ala eivät muutu."
- content/fi/FY7/fy7-5/exit-ticket.json:7 — clumsy; write "Käämin läpi kulkeva magneettivuo kasvaa, kaartuu tasaisesti huippuunsa hetkellä $t_1$ ja alkaa sitten pienentyä."
- content/fi/FY7/fy7-5/inquiry.json:321 — "Mikä tangon elektroneihin kohdistuu" lacks the noun; write "Mikä voima kohdistuu tangon elektroneihin, kun tanko liikkuu kentässä, ja mihin elektronit siirtyvät?"

## Checked
- Changed since the round 1 PASS: coil-motion smoothing in sim.js and its test expectation; judged from code, preview not run.
- e now uses the speed of the same step as the drawn Φ, so e is its slope; this supports the flux-rate idea.
- Stopping or wholly inside/outside the field gives e = 0 without a lag that would contradict the graph.
- Easing (0,05 s) is short enough to feel direct; a key step gives a brief pulse at no more than the chosen v.
- Guided experiments still force constant speed; hand runs cannot be recorded, so variable control is unchanged.
- The model text remains true of the new code.
- Lesson text, inquiry and exit ticket judgements carry over from round 1.
