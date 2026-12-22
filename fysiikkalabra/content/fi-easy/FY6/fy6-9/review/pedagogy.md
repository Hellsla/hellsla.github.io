VERDICT: PASS
CONTENT-HASH: 31f4e3e3dd1770d8

## Blocking

## Polish
- lesson.md:152 — the battery-energy formula is labelled `sähkökentän tekemä työ :: W = U Q`. This is energy stored in the battery, and nothing in the lesson says it is the work done by the electric field, so the label is a stray term here. Fix: `akun energia :: W = U Q`.
- inquiry.json hook — the hook gives "virta pienenee" in its question and half the answer in the story ("Laturi on koko ajan sama"). The student can only name the cause, which is fine for a hook. Optional: ask "Miksi virta pienenee?" openly, or leave as is.
- lesson.md:200 — "Mitä suurempi laturin jännite on akun lähdejännitteeseen verrattuna, sitä suurempi on virta ja sitä nopeampi lataus. Silloin myös suurempi osa energiasta muuttuu sisäenergiaksi." Two ideas run together at easy reading level. Fix: split into "Lataus on silloin nopeampi." and "Mutta suurempi osa energiasta muuttuu sisäenergiaksi."
- sim-spec.md — it says U_lat − E decreases "eksponentiaalisesti", but the FY6 scope bans exponentials and the lesson never uses the word. Keep it out of anything the student sees (it is in the spec only, so this is a note).
- siirto solution — the answer is 1,68 with tolerance 0,02, but the solution rounds to "1,7". A student who types 1,7 is accepted only by luck of tolerance. Fix: state "$1{,}68 \approx 1{,}7$" or keep the answer as 1,7 with tolerance 0,05.

## Checked
- Path: the prerequisite fy6-8 (E, R_s, U = E − R_s I) and the Kirchhoff loop lead naturally to I = (U_lat − E):(R + R_s). The opening question (why the last percents are slow) is answered in "Miksi lataus hidastuu lopussa" and again in the reflection.
- The slot's goals (akku, Ah and Wh, latauspiiri) are all covered with nothing extra. Capacitor content is not touched.
- Predictions: ennuste-1 and ennuste-2 each have a misconception-based distractor (constant current, current grows, R_s grows; slower charging, no current, always charging). Feedback names the evidence and repairs the idea. Koe 1 and koe 2 can refute both.
- Variable control: koe-1 varies only t, koe-2 only U_lat, and the locks and "Vakiona" lists match. In koe-2 the student must find the sign change near 4,04 V. Koe-3 is optional and keeps the workload to one lesson.
- Model numbers: I = 0,66 A with E = 4,17 V at 1,5 h; the 7,6, 1,1 and 0,3 Wh split; 16,8 A without E; 1,68 and 6,0 A. All are consistent.
- Captures: sim at 390 and 1280 px legible, readout and controls readable, no clipping. The potential figure is clear, and its colour is paired with labels and signs.
- The worked example is staged one step per stage, with unit and significant-figure steps and a plausibility check by a second route. It does not repeat the exercises.
- Etsi virhe, siirto (three hints and real mistake values) and the three checks test concepts; the explain criteria are observable. The exit ticket covers capacity (Ah to C) and the battery/cell difference.
- Finnish at fi-easy level is plain, with short sentences and correct cases ("$12\,\text{V}$:n akkuun").
