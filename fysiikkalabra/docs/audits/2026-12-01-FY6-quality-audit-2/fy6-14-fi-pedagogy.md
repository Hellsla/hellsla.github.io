VERDICT: PASS
CONTENT-HASH: 45629dba57e420f0

Audit, round 1, full. Judged from the packet text only (the packet had no captures; the simulation was not moved).

## Blocking
(none)

## Polish
1. **Major** — inquiry.json (activities `koe-1`, `koe-2`, `koe-4`, `tarkistus-2`; learn goal 1 "selittämään diodin päästö- ja estosuunnan sekä kynnysjännitteen ominaiskäyrän avulla"). No required activity makes the student act on the diode/LED characteristic curve or find a threshold. Koe 1 and 2 work with table numbers, koe 4 (the threshold per component) is optional, and the only graph check (`tarkistus-2`) is the solar curve. Fix: make a graph check on the LED curve (figure `ominaiskayra`: read the threshold of red vs blue and say what that means for the resistor), or make koe-4 non-optional.
2. **Minor** — lesson.md hook, line 1 `> Miksi` and inquiry.json `pohdi`: "LED syttyy vain toisin päin kytkettynä" is ambiguous, because the hero picture shows the reversed LED unlit. Fix: "LED syttyy vain yhteen suuntaan kytkettynä".
3. **Minor** — inquiry.json `hook`: "paneeli ei anna 1,2 W:n tehoa millään kuormalla" already states the result that ennuste-2 and exit ticket 2 ask for. Fix: give only "6 V ja 200 mA" and leave the question of the power open.
4. **Minor** — inquiry.json `simulaatio.model`/`calc` call the 10 mA voltage (1,90 V) the "kynnysjännite". The glossary and lesson define it as the extrapolated voltage where current starts (red about 1,8 V). Fix: call the 10 mA point "jännite 10 mA:n virralla".
5. **Minor** — lesson.md "Miksi LED tarvitsee etuvastuksen" is about 150 words and repeats the bulb sentence from Ydinajatus. Split it in two and drop the repeat. `tarkistus-3` says the bulb "rajoittaa itse virtaansa" without noting it is a bulb rated for that voltage. Add "mitoitettu 4,5 V:lle".

## Checked
- The opening question gets an answer through ennuste-1/2, koe-1/2/3 and the conclusion; the prior is only Ohm, series connection and power.
- Both predictions can be refuted by an experiment with locked parameters. Wrong options name real misconceptions (Ohm for the LED, the maximum at the largest current, the maximum at the largest voltage). Their feedback repairs the misconception with model values.
- The worked example has seven stages with one step each, the check includes power balance, and it does not repeat any exercise.
- `siirto` has three progressive hints and real mistakes (74,24, 99,0, 1,56). The ennuste-1 option "kumpikaan ei muutu" is a weak distractor.
- `tarkistus-1` and `tarkistus-2` test concepts with misconception distractors. The criteria of `johtopaatos` are observable.
- Finnish: no errors found. The unit cases are correct and glossary terms are used consistently.

## Scores
- 2 Learning path/alignment: 4. Prior and goals fit, and the example is staged. The threshold goal has no required activity (Major 1).
- 3 Activities/inquiry: 4. Predictions can be refuted and variables are controlled. The hook discloses part of the result (Minor 3).
- 4 Lesson form: 4. Figures sit by their paragraphs and the example is staged. One paragraph is about 150 words (Minor 5).
- 5 Finnish/language: 4. Clean; one ambiguous Miksi wording (Minor 2) and terminology (Minor 4).
- 6 Phone/usability and workload: 4. The layout checks pass. The workload is full: three required experiments plus solar power and efficiency.
