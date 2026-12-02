VERDICT: PASS
CONTENT-HASH: a661cc1d34f1b0b1

# Science audit fy2-6 (fi-easy): full, round 1
The hash was the same at the start and the end. No Critical or Major findings.

## Parity with fi (programmatic)
- inquiry.json and exercises.json: ids and order are identical. Every `answer`, `tolerance`, mistake `value`, `correct` flag, level, core, figure, lookup and data cell equals fi.
- The numbers in every text string equal fi, except two activity titles (see Polish).
- In solutions.md (23 sections) and lesson.md, the number multisets equal fi. The one extra number is "366 vuorokautta", which explains the leap year and is correct. The exit ticket has 1 item.

## Blocking
(none)

## Polish
- [Minor] content/fi-easy/FY2/fy2-6/inquiry.json:348 and :370: the titles "2. Laskutehtävä" and "3. Selitä ja vertaile" repeat the numbers 2 and 3, which "2. Nimellisteho ja tuotanto" and "3. Ominaisuudet…" already use. fi has 4 and 5. Fix: renumber to 4 and 5.
- [Minor] lesson.md:287 (Yleinen virhekäsitys): "Oletetaan, että tuuli puhaltaisi aina… Todellisuudessa voimala tuottaa vuodessa vain noin kolmanneksen siitä energiasta." The phrase "siitä energiasta" points to an energy the text never names. Fix: "…kolmanneksen siitä energiasta, jonka se tuottaisi, jos tuuli puhaltaisi aina oikealla nopeudella."
- [Minor, C] inquiry.json tarkistus-3 model: "Kumpaakaan ei voi säätää nopeasti", the same point as in fi. Fix: "nostaa".
- [Minor] lesson.md Tiivistelmä: "osa muuttuu hukkalämmöksi" against Ydinajatus "päätyy lämpönä ympäristöön"; use one wording.

## Checked
- I read every choice and its feedback, the model answers, the mistakes, the hints and the exit ticket. The simplified sentences keep each causal step: why hydro can be regulated, why wind cannot, why nuclear is base load and why the average power is smaller than the rated power.
- The key terms (nimellisteho, keskiteho, perusvoima, säädettävä, sääriippuvainen) are the same as in fi and the glossary.
- The worked example is complete in seven stages, with identical numbers.
- Exactly one correct option in each choice item.
- The recomputed values (see the fi audit) apply unchanged.

## Scores
1 Physics and mathematical correctness **5**: exact numeric parity and faithful simplified physics; one ambiguous sentence (Minor).
6 (data and models) **4**: same as fi.
