VERDICT: PASS
CONTENT-HASH: a49e621fe4bda732

# Science audit fy2-6 (fi, lesson): full, round 1
The hash was the same at the start and the end. No Critical or Major findings.

## Blocking
(none)

## Polish
- [Minor, C] content/fi/FY2/fy2-6/inquiry.json:261 (siirto) and :101 (data-yksikko): the rounding reason says "kolme merkitsevää numeroa kuten tehossa $1600\,\text{MW}$". Under P7, 1600 MW has four significant figures, so three is not a reason drawn from that datum. The answer 14,0 TWh is fine. Fix: give the reason as "kolme merkitsevää numeroa (teho annettu likiarvona)", or write the power as $1{,}60\,\text{GW}$.
- [Minor, C] inquiry.json:378 (tarkistus-3 model): "Kumpaakaan ei voi säätää nopeasti". Wind output can be cut quickly, and the lesson itself says nuclear output can be reduced. What neither plant can do is *raise* output quickly. Fix: "Kumpaakaan ei voi nopeasti nostaa".
- [Minor] lesson.md:288 (Tiivistelmä): "osa muuttuu hukkalämmöksi". FY2 is allowed this wording, but Ydinajatus already uses the better form "päätyy lämpönä ympäristöön". Fix: use the same words in both places.
- [Minor] fi-bars figure: the bars add up to 79,1 TWh, while the description and the data-fi table give a total of 79,9 TWh (the difference is "muut 0,8"). Nothing is wrong, but the total cannot be read from the figure. Fix: add "muut 0,8" to the description, or leave it as it is.

## Checked
- I recomputed every number in one script: kertaus 36 GWh; the worked example 1598 kW and 0,32 (check 43,8 GWh); data-fi 2,2996 GW (mistakes 2300 and 0,0023 match the errors they name); 320 turbines (mistake 0,003125); the week, Thursday 8,4 and Monday 0,6 (mistakes 8,8 and 12,7); siirto 14,016 TWh, 17,5 %, mistake 0,000183; tarkistus-2 8,76 → 8,8 GWh; virhe 122 640, against about 3,4 TW of world electrical power, gives about 36 times ("kymmeniä kertoja").
- answers.py and lesson-answers.py run and match my values.
- fi-bars: the bar lengths follow 10,5 px per TWh exactly (to scale, as the text says); 31/79,9 = 0,39 ("kaksi viidesosaa"); wind 25 % ("neljännes").
- unit-power figure: positions match log10 within 0,1 px; the gap from the turbine to OL3 is 2,5 decades, a factor of 320.
- The data-fi table adds up to 79,9. The source note and year are given, and the example week is marked as invented.
- Exactly one option is correct in each choice item; every distractor's feedback names the right reason.
- The capacity-factor model (keskiteho/nimellisteho) is used the same way in theory, the example, the checks and the exit ticket.
- Scope: E = P·t and orders of magnitude only; no FY3 content.
- Not checked against outside sources: the exact 2024 Tilastokeskus figures.

## Scores
1 Physics and mathematical correctness **5**: every number reproduces and the models are stated; only minor imprecision in rounding reasons.
6 (physics of data and models) **4**: real data is sourced and invented data is labelled, and both are interpreted; the week table has no uncertainty or variability discussion (not needed for statistics).
