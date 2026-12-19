VERDICT: PASS
CONTENT-HASH: d4cc560012583901

## Blocking

(none)

## Polish

1. inquiry.json ennuste-1 — the correct option already names the mechanism ("koska niiden fotonit vaativat enemmän energiaa"), so the student can pick it by the reason alone. Fix: keep the observation in the option text and leave the energy reasoning to the justification field and the feedback.
2. inquiry.json koe-2 intro — it lists the nine voltages and then asks at which voltage the current starts to grow, so a student can record blindly. Fix: say "valitse itse jännitteet niin, että löydät kohdan, jossa käyrä nousee", and give the list only as a minimum.
3. inquiry.json koe-2 `mistakes` has one entry (1,7 V). A common slip is also to read the voltage where the LED visibly lights (1,9 or 2,0 V). Fix: add that value with feedback about the read-off point.
4. lesson.md:164 — the one paragraph packs hc/e, the 630 nm example and the remark on the measured value. Fix: split it at "Mitattu kynnysjännite…".
5. lesson.md:200 — "elektronit saavat lisäksi hieman energiaa lämpöliikkeestä" is unsourced and beyond the slot. Fix: drop it, or add "mikä pienentää mitattua kynnysjännitettä".

## Checked

- Learning path: hook → prediction → sim → theory → example → transfer. The prerequisites (hc = 1240 eV nm, energy levels) are recalled in the text. The slot's three goals are all covered, no more.
- Predictions: ennuste-1 and ennuste-2 each have options that match misconceptions (Ohm's law, plateau, slowing growth). koe-1 and koe-2 can refute them, and each wrong option's feedback cites model values.
- Simulation (captures #2, #42): circuit, (U, I) graph with points left behind, readouts and "Mallin oletukset" are clear. Nothing is clipped at 390 px. At 1280 px it stands beside the experiments.
- The 6-LED data task with Graphical Analysis steps gives h ≈ 6,49·10⁻³⁴ J s. It is marked simulated and compared with the accepted value.
- The example is staged in 7 steps (principle, substitution, sanity check, rounding), and its numbers differ from the exercises' and the checks'.
- Figures: the band diagram (#43), spectra, I-U and fit graphs are legible. The theory figures come after the experiments and give nothing away. The descriptions carry the data without the answer.
- The misconception section ("higher voltage means bluer", "the line must pass through the origin") is repaired by Etsi virhe and tarkistus-1.
- Checks: tarkistus-1 has misconception-based distractors; tarkistus-2 needs its figure; tarkistus-3 has observable criteria. The exit ticket tests the core idea.
- Finnish is correct; the glossary terms are used consistently. The case after number+unit is right.
- Workload fits one lesson. The optional items (kertaus, pohdi, virhe, tarkistus-3) can be skipped.
