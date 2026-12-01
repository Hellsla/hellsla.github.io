VERDICT: PASS
CONTENT-HASH: 9f4f47390e92288f

Audit (full) of fy6-8 Lähdejännite ja sisäinen resistanssi. Counts: Critical 0, Major 0, Minor 7. Captures were not opened (packet had none); phone usability rests on the passing layout checks.

## Blocking
(none)

## Polish
1. **Minor** — lesson.md "Esimerkki" vs "Oikosulku" and sim-spec. Evidence: "Uuden AA-pariston napoihin ... 1,58 V ... 1,45 V" gives $R_\text{s} \approx 0{,}36\,\Omega$, but the theory and the simulation give a new AA cell $0{,}20\,\Omega$ ($8{,}0\,\text{A}$). Two "new AA" values in one chapter confuse. Fix: choose example data consistent with $0{,}20\,\Omega$ (e.g. $U = 1{,}52\,\text{V}$ at $4{,}0\,\Omega$ with $E = 1{,}60\,\text{V}$) or call it "eräs AA-paristo".
2. **Minor** — lesson.md example stage "Kaava ratkaistuna". Evidence: `&R_\text{s} = \frac{E - U}{I}` appears with no rearrangement step. Fix: show $U = E - R_\text{s} I \Rightarrow R_\text{s} I = E - U$.
3. **Minor** — lesson.md "Sisäinen resistanssi määritetään kokeellisesti näin..." Evidence: one paragraph of about 135 words (method, scatter, fit, short circuit, extrapolation). Fix: split into method / evaluation / extrapolation limits. The "Kokeellisesti" goal is met only on the simulation; the model figure shows a voltmeter but no ammeter, so no real setup is drawn. Fix: add the ammeter to the figure or one line on a real measurement.
4. **Minor** — inquiry.json `ennuste-2`. Evidence: the correct option says "kasvaa hieman ... sisäiset resistanssit ovat rinnan" and its distractor says "pysyy täsmälleen samana": the cue words and the stated mechanism decide it. Parallel resistances (chapter on connections) are not in `prior`. Fix: even out the options; add that chapter to `prior`.
5. **Minor** — inquiry.json `ennuste-1`. Evidence: the correct option alone says "$(I, U)$-pisteet asettuvat laskevalle suoralle", the distractor says "kaartuvalle". Fix: give every option a shape claim.
6. **Minor** — inquiry.json `virhe`. Evidence: the correct option is the longest and holds the numbers "$0{,}67\,\text{A}$ ja $8{,}0\,\text{V}$". Fix: even out lengths.
7. **Minor** — inquiry.json `siirto`. Evidence: the "new situation" is the hook's car battery again; hook, the lesson text and `siirto` agree. Fix: a different source (a power bank under load, a solar lamp) for transfer; keep the car in the hook.

## Checked
- Hook answered in "Auton akku käynnistettäessä", in `siirto` and optionally `pohdi`; no disclosure before the predictions.
- Model values recomputed: $1{,}561\,\text{V}$, $1{,}333\,\text{V}$, $1{,}524\,\text{V}$, $2{,}286\,\text{V}$, $1{,}455\,\text{V}$, $R_\text{s} = 0{,}20\,\Omega$: consistent.
- Both predictions can be refuted by a locked, one-variable experiment; wrong-option feedback repairs the idea.
- Numeric mistakes (1,0 and 1,2) name the confusion of $R$ and $R + R_\text{s}$.
- `tarkistus-1` distractors are real misconceptions ("varaus loppuu", faulty voltmeter).
- Solutions follow the seven steps; the graph reading is shown.
- Short circuit and lithium safety stated correctly; real short circuits are not requested.
- Workload fits an hour (koe-3 optional).

## Scores
- 2 Activities: 4: predictions, graph fitting and connection comparison are acted on; the simulation computes its own model, which is stated.
- 3 Lesson form: 4: figures beside paragraphs, staged example; one over-long paragraph.
- 4 Exercises and checks: 4: precise feedback; some option-form cues.
- 5 Finnish: 5: correct, consistent terms and case endings.
- 6 Phone: 4: layout checks pass at 360–1280 px; no captures judged.
