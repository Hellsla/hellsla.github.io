VERDICT: PASS
CONTENT-HASH: 3b884fa663c95b70

## Blocking

## Polish
- `inquiry.json` check-1 (ambiguous). NYT: "Käämi liikkuu suoraviivaisesti kääntymättä kokonaan homogeenisen kentän sisällä." -> UUSI: "Käämi on kokonaan homogeenisen kentän sisällä ja liikkuu suoraviivaisesti, eikä se käänny."
- `exit-ticket.json` q2. NYT: "kasvaa, kääntyy tasaisesti kaartuen huippuunsa hetkellä $t_1$ ja alkaa sitten pienentyä" -> UUSI: "kasvaa, saavuttaa pyöreän huipun hetkellä $t_1$ ja alkaa sitten pienentyä"
- `inquiry.json` koe-2 readings table. NYT: kierroksia "5,00", "20,0" -> UUSI: "5", "20" (a turn count is exact).
- `lesson.md` Induktiolaki paragraph is one dense block. NYT: "... Kierrokset ovat sarjassa ..." in the same paragraph -> UUSI: start a new paragraph there (units and minus sign).
- `inquiry.json` tarkistus-3, fourth criterion asks for something the prompt does not. NYT: "Selitä, miksi tangon päiden välille syntyy jännite, ja miksi jännite ei kasva rajatta" -> UUSI: add "Mitä tapahtuu, jos tanko on paikallaan?"

## Checked
- Read in full: packet (lesson.md, inquiry.json, exit ticket, sim spec). Exercises not judged.
- Captures 390/1280 of site/fy7-5.html: full page, hero, Faraday, photo, flux, graph, rod, scene figures.
- Page states: Example 1 all seven stages, misconception, summary, Etsi virhe options, siirto with hints and solution, prediction 1 after evidence.
- Simulation run at several v and N; koe-1 and koe-2 recorded; values match the feedback and can refute both predictions.
- Computed in code: koe values and e·Δt, retrieval, both theory stop questions, rod stop, example, virhe, siirto with mistakes, tarkistus-2 with mistakes, exit q1. All agree.
- Not exercised: drag mode, the other options' feedback on screen, 360/768 px (automated checks).
