VERDICT: PASS
CONTENT-HASH: 74c7ce7c9c11bcc6

## Blocking
None.

## Polish
- inquiry.json:117 — 'Jos himmeänä on osa lämmityksestä, sen lämmön antaa jäätyvä vesi' fails when all the water freezes: the ice never reaches 0 °C and freezing gives only part of that heat (0,10 kg at 5 °C, 0,50 kg at −40 °C: 39,9 kJ faded, 33,4 kJ from freezing). The same text names that case, so not blocking — add 'jos vettä on tarpeeksi'.
- inquiry.json:417 — 'Se vähentää teen luovuttamaa lämpöä, ennen kuin seos alkaa lämmetä': melting does not reduce what the tea gives out, and the tea cools — 'Sen verran vähemmän lämpöä jää lämmittämään nestettä 0 °C:sta'.
- inquiry.json:250 — the hint calls the table's model values 'mitattu'; the model box says they are not measurements — 'kirjattu'.
- lesson.md:165 — 'ei riitä sulattamaan jäätä' can be read as melting no ice, though some melts below 26,6 °C — 'ei riitä sulattamaan kaikkea jäätä'.

## Checked
- Full review: read all of this language's lesson.md, inquiry.json, exit ticket, sim-spec and sim.js in the packet; not the exercise set.
- I read the packet at 144ed27ee1a653d7; the lesson was edited during the review. A diff of the two packets shows one change, the 26.6 °C sentences removed from prediction 1's correct feedback; I judged it (still right). Hash 74c7ce7c9c11bcc6 the same before and after writing.
- Recomputed with my own enthalpy balance: limit 26.57 °C; ice left 24.7, 62.4, 5.9, 18.5 and 224.7 g; difference 12.6 g; final temperatures 6.05, 10.07, 40.06 and 40.07 °C; lemonade 39.9 g; exit ticket 66.8 kJ, 12.5 g.
- Mistake values 239, 53, 18.5, 4.2, 43.9, 438, 56 and 35 match the errors named.
- The four end states and their boundaries agree in theory, figure, summary, feedback, calculation box and solve().
- Each choice item has one correct option; feedback numbers right.
- Each experiment varies one quantity and locks the other three.
- sim.js run in Chromium outside the built page, English strings, ten settings, all four cases: Tf and iceLeftG equal my balance, no liquid below 0 °C or ice above it, mass conserved, no errors.
- Figures 2–5 and the simulation viewed in the 390 px captures: bars to scale, ice area about 4 : 1, corner at 26.6 °C.
