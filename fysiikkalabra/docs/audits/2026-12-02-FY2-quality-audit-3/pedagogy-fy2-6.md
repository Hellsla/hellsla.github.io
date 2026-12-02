VERDICT: PASS
CONTENT-HASH: a49e621fe4bda732

Audit (fi, full, round 1). No Critical finding.

## Findings
**Major**
1. Slot goal "ympäristövaikutuksiin liittyviä suuruusluokkia" is not practised in the lesson. `lesson.md` "Vertailun kriteerit": "**Ympäristö:** päästöt, maankäyttö, luonto ja jätteet." and "Voimaloiden päästöt ... käsitellään luvussa *Energiantuotanto, ympäristö ja ilmastonmuutos*". The inquiry (data-fi, data-yksikko, data-viikko) compares only production and power; price, safety and emissions have no figure or task. Emission factors (g/kWh) and cost per MWh first appear in exercises L2-07 and L3-05 (defined in the task text only). Fix: one emission or land-use magnitude row in the Tutki data, or move the goal wording to the next chapter. (Not checked whether the next chapter teaches the factors.)

**Minor**
2. `lesson.md` "Suuruusluokat": "pisteiden välimatka kertoo, montako kertaa kymmenen teho kasvaa" is circular; the axis is called logarithmic only in the aria-label, and the 5 kW to 1600 MW jump is the first log axis most FY1 students meet. Better: "montako kymmenkertaistusta teho on kasvanut".
3. `inquiry.json` hook: "Sähköä tulee ydinvoimaloista, vesivoimaloista, polttoainevoimaloista ja vähän tuulesta." lists nuclear first and wind as "vähän", which cues ennuste-1 (which source produced most) before the student commits. Use a neutral order.
4. `data-yksikko` ("1600 : 5") is one division and adds little; it sits in an optional box, so the key path is data-fi, data-viikko and johtopaatos. Acceptable; could replace with a log-axis reading.
5. `virhe` distractors "365 h" and "ei virhettä, koska voimala on iso" are weak; the correct option states the fix ("P = E : t ≈ 1,6 MW"), giving the answer in the option text.
6. `tarkistus-3` model answer is one dense paragraph; criteria are observable but the first (three criteria) is not separately visible in the model answer.

## Checked
Packet in full (lesson.md, inquiry.json, exit ticket); contact-1 (captures 1-12: hero, plants, fi-bars, unit-power, example, Pohdinta, Ennusta, Tutki at 390 px). Figures legible; example staged in seven steps; prerequisites (teho, hyötysuhde, lämpöarvo) retrieved. Predictions can be refuted by the Tutki table; feedback per option repairs misconceptions (tuuli uusiutuva = säädettävä, nimellisteho = keskiteho). Recomputed 14 GWh/8760 h = 1,6 MW; 20,2 TWh/8784 h = 2,30 GW; 13,1-4,3-0,4 = 8,4 GW. Exercises not judged (own audit).

## Scores
- 2 Conceptual clarity: 5. Mechanism, misconception box and the properties-not-classes point are explicit; only the log-axis sentence is circular.
- 3 Pedagogical effectiveness: 4. Prediction, data, conclusion, error item and transfer in order; the environmental goal has no student activity.
- 4 Exercise quality and variety: 4. Lesson-side tasks (siirto, virhe, three checks, exit ticket) are sound; weak distractors; sets reviewed separately.
- 5 YO readiness: 4. Units, prefixes and unit conversion strongly practised; no open argued comparison beyond tarkistus-3.
- 6 Experimental reasoning and data analysis: 4. Real statistics with source, invented week marked as example; no uncertainty or data-limitation question in Tutki.
