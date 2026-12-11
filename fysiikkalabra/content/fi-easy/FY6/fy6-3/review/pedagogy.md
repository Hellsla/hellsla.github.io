VERDICT: PASS
CONTENT-HASH: 3b15fbf4e9204ed0

## Blocking
(none)

## Polish
- lesson.md "Mistä resistanssi tulee" — one paragraph of about 130 words holds lattice, collisions, length, thickness and temperature — split after "Tämä on resistanssin syy." (CLAUDE.md: about 120 words at most).
- lesson.md "Ominaiskäyrä" — "Vastuksen pitää noudattaa Ohmin lakia" is circular (a resistor is defined as one that does) — write "Ohmin lakia noudattavan komponentin ominaiskäyrä on suora, joka kulkee origon kautta."
- inquiry.json `virhe` (optional) — "tangentti", "toimintapiste" and "kulmakerroin" are used without an explanation, which is hard for an S2 reader — add one short clause ("tangentti eli käyrää kyseisessä pisteessä sivuava suora").
- sim at koe-1 and koe-2 — the length and cross-section sliders stay visible although they affect only the wire — grey them out for the resistor and the lamp, or say "vain langalle" at the sliders, so a student does not try them there.
- Koe 4 (cross-section) is optional, so the 1/A dependence is only read from the theory and tested only in the exit ticket — acceptable for the hour's workload, but mention koe 4 in the Pohdi prompt.

## Checked
- Path: hook, optional retrieval (Q = It), two predictions, sim, three core experiments, theory, example, tasks, checks; slot goals met (R = U : I, Ohm's law, characteristic curve, resistivity); no extra topics.
- Predictions have four argued options. Each wrong one's feedback repairs the misconception (ratio treated as a law, current "consumed", more electrons means less resistance). Feedback quotes model values only after reveal (after the experiments, min 2).
- Prediction option figures (ennusta capture) show the shape of each option's U–I curve without giving the answer away. The correct curve is distinguished only by its shape.
- Experiments can refute their predictions: the lamp's U : I rises from 8,3 to 12,0 Ω, and wire length doubles R. Controls are locked correctly, one variable at a time.
- The conclusion explain has observable criteria that match the question, and it names model values versus measurements.
- The example has seven stages, one step each; the symbolic form comes before substitution; there is a reasonableness check.
- `siirto` task (36 m of conductor) has progressive hints and real mistake feedback (18 m only, mm² conversion). The exit ticket tests the core idea (R = U : I; l halved and A doubled gives R/4).
- Checks: the concept item has misconception distractors; the graph-fit item reads the slope through the origin; the explain item's criteria are observable.
- Phone captures: the figures and option graphs are legible at 390 px; the 1280 px lab has the sim beside the experiments, with its text behind Käyttöohje, Mallin oletukset and Laskennan selitys.
- Finnish: glossary terms and number+unit cases ($1{,}5\,\text{V}$:sta) correct. key_concepts has five entries. Exercises were not judged (they are reviewed apart).
