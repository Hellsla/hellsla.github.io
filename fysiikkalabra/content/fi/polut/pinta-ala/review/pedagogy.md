VERDICT: PASS
CONTENT-HASH: aed13b1f449e045e

## Blocking
None.

## Polish
1. Minor, fi-easy `criteria[4]`: "kerroit, milloin pinta-alalla on merkitys" does not state the condition, so a student can tick it for a wrong rule (fi and en state it). Replace with:
   "d: pinta-alalla on merkitys, kun pystyakselin suure kertoo, paljonko toinen suure muuttuu, kun vaaka-akselilla mennään yksi yksikkö. Sinulla on esimerkkinä ainakin yksi neljästä tehtävästä."
2. Minor, fi-easy `question_intro`: "kuinka nopeasti veden määrä virtaa" is muddled (an amount does not flow). Replace the sentence with:
   "Tilavuusvirta kertoo, kuinka paljon vettä virtaa minuutissa."

## Checked
- Path: constant force, linearly rising velocity, stepped power (unit conversion), stepped current, then a new context with a signed area, a total-versus-change error and a counterexample (position graph). Demand rises and the lead points to the chapters without giving task values.
- Arithmetic: 190 J, 22.5 m, 780 kJ, 4.0 Ah, +20 l, 100 l; model answers a-d are physically correct.
- The model answer opens only after the student writes; the figure is needed for b and does not give the answer.
- Phone (390 px) fi, fi-easy, en: graphs legible; the b) chain wraps into aligned rows, so the earlier draft review's condition is met in the fi, fi-easy (390) and en (1280) captures opened.
- 1280 px fi and the FY9 "Teemapolut" box: usable and clear. Workload is modest.
- `polku.py check` passes; hash unchanged at start and end.

## Delta (aed13b1f449e045e)
- Polish 1 and 2 above are fixed (fi-easy criterion d and "kuinka paljon vettä virtaa minuutissa").
- d) now opens by introducing a second graph (fi, fi-easy, en): the switch from the tank is clearer. The fi model answer change is punctuation only (semicolons), read from the diff.
- Tank figure (height 310, origin "0"): in the fi, fi-easy and en captures at 390 px and 1280 px the "0" is clear, nothing is clipped and the graph stays legible; no answer disclosed.
- Hash matches. No new findings.
