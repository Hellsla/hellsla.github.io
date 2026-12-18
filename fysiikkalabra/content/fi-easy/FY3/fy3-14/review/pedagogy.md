VERDICT: PASS
CONTENT-HASH: a5891d1023b923fd

## Blocking

## Polish
- sim.js (water colour, extra-8-kuuma-vesi-390.png) — at 36,9 °C the water is drawn greenish-grey, which reads as "dirty" rather than "warm"; the scale from blue (cold) to a warm hue is not intuitive in the middle. Temperature is also printed as text, so nothing is lost. Fix: keep the hue between blue and orange without passing through green.
- inquiry.json "howto" — "Palkin osa, joka ylittää oranssin palkin korkeuden, on piirretty himmeänä" is long for an S2 reader; the sim picture (dashed light part above the dashed line) shows it better than the text. Fix: shorten to "Himmeä osa on se, mitä veden lämpö ei riitä tekemään."
- lesson.md "Tapauksessa 4 ... tason 3 tehtävässä" — "tason" is jargon for an S2 student. Fix: "vaikeustason 3 tehtävässä".

## Checked
- Read the whole packet (lesson text, inquiry.json, exit ticket, sim-spec, goals). Only the sim's drawing code changed, so I judged the sim states and the lesson path they sit in.
- Opened all eight 390 px captures (extra-1 to extra-8): start, melting, all melted, ice left, cold ice at start, water freezing, all frozen, hot water.
- Sim states match the lesson's four end cases. The bars show heat given by the water (orange), warming the ice (dark blue) and melting (light blue) to scale. The dashed dim part and the dashed line tell the student at once whether the water's heat is enough.
- Colour is never alone: bar names (vesi, jää), the legend (luovuttaa, lämmitys, sulatus), values over the bars and temperature text all carry the meaning.
- Labels are legible at 390 px and nothing is clipped. "jäätyi" and the ice mass in grams are shown when the state needs them.
- The bar scale switches (0–50, 0–250 kJ) and the axis shows it. The reader can check 25,1 / 33,4 kJ against the prediction without the answer being given in advance.
- Learning path and activities unchanged: prediction, then koe-1 (varies only the water temperature, three locked parameters), conclusion, optional koe-2; staged example; exit ticket tests the core idea. Predictions can be refuted by the model values. Workload fits one lesson.
- Content hash at start and end: a5891d1023b923fd (unchanged).
