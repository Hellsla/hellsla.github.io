AUDIT (pedagogy, full) fy1-5 lesson. Hash at start and end: 1814c2be4d581b22. No screenshots in the packet, so figure legibility and the 360 px look were not judged.

## Critical
none

## Major
1. **The inquiry has no measured or noisy data, and prediction 1 cannot be refuted.**
   Evidence: ennuste-1 ("Millainen on (t, s)-kuvaaja?") has the options "vaakasuora", "kaareutuva" and "nouseva suora"; nobody who has done fy1-4 picks the first two. Both experiments run a sim whose only physics is `s = s_0 + vt` ("Kärry liikkuu ... vakionopeudella"). The student computes s : t from formula output. The goal "graafinen malli ja lineaarinen malli ... luotettavuuden arviointi" has no measured series in Tutki; the only data tasks are exercises L2-05 and L3-04.
   Fix: add one koe in which the student fits a line to a noisy series, like exercise L2-05's walker data, and reads v and s_0 with their uncertainty. Make ennuste-1 about whether the points lie exactly on the line, or what the intercept means.
2. **The worked example's unit step is the hardest step and is not explained.**
   Evidence: stage 4 has the single chain `15,341 km/s = 15,341 · 1/149 597 870,7 AU : (1/86 400 vrk) = 0,0088602 AU/vrk`. It divides by a fraction-unit and moves to AU/vrk, although the lesson says "yleensä SI-yksiköihin" and the "Yksiköt" subsection only shows km/h to m/s.
   Fix: convert t to seconds (2922 · 86 400 s) and s to km, then to AU. Or add one sentence on why a fraction in the denominator turns into multiplication.

## Minor
- The glossary defines "paikka: x", but the lesson uses `s` for position and `Δs` for distance ("paikka $s$ on sama kuin kuljettu matka"). State the notation choice once.
- The sig-fig step "Alkuetäisyys on annettu kymmenesosan tarkkuudella, joten tulos pyöristetään kymmenesosiin" uses the addition rule, which fy1-2 does not teach. Add it there.
- The retrieval task `kertaus` uses an (s, t) plane (time vertical), but the lesson uses (t, s). Use (t, s) for the same slope idea.
- `tarkistus-2` is titled "Kuvaajan lukeminen" but gives two points in text and no graph. Add a figure by id.
- The stage "Järkevyys" holds the sanity check and then four paragraphs of model vs JPL. Make the comparison its own stage or a closed box.
- The motorway light-trail photo and its caption ("Kuva tallentaa liikkeen radan, mutta siitä ei näe, oliko liike tasaista") teach nothing the `motion` figure does not. Use a stroboscopic photo or cut it.

## Scores
- 2 Conceptual clarity: 4. The s vs Δs distinction is met head-on with figure and example; the unit step in the example is rough.
- 3 Pedagogical effectiveness: 3. The stages are present and the feedback is good, but the evidence is model arithmetic and prediction 1 is trivially safe.
- 4 Exercise quality (lesson-embedded tasks): 4. The distractors target s vs Δs and (t,v) vs (t,s); siirto and its mistakes are well made.
- 5 YO readiness: 4. Graph reading, model use and an explain task are present; the explain criterion needs the Earth-Sun 1 AU fact.
- 6 Experimental reasoning: 3. The data are labelled as model values, but there is no real or noisy data and no uncertainty in the investigation.
