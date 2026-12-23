VERDICT: PASS
CONTENT-HASH: de7737752f0c06d6

## Blocking

## Polish
- lesson.md:146–158 (calorimeter figure) — the "jälkeen" panel shows "sama T kaikkialla" together with a heat arrow Q, although no net heat flows at equilibrium. The line below (luovutettu = vastaanotettu) makes it readable as the heat already transferred, so C, not an error — best shown without the arrow, or labelled as heat that has transferred.
- lesson.md:172 — "lämpenee ja jäähtyy hitaasti" holds for the same heating power; "samalla lämpöteholla" would state it (C).
- inquiry.json johtopaatos model — "oikeassa kalorimetrissä loppulämpötila jää hieman pienemmäksi" holds when the hot body warms water that starts near room temperature, as here; "kun kuuma kappale upotetaan" would state it (C).
- sim.js:826–829 — during the animation the readout gives the total Q ("luovuttaa") beside the current thermometer values; "yhteensä" would separate the total from the present moment.

## Checked
- One script recomputed all lesson, inquiry and exit-ticket numbers from the task data; all agree.
- Worked example 374,6 (24,6 °C → 383) J/(kg·K), copper 24,62 °C; symbolic first, two figures justified by 4,5 K.
- Predictions: 26,8 °C/8,5 kJ and 44,0 °C/30,2 kJ; 40,0, 55,0 and 63,1 °C.
- Etsi virhe 6,6 °C (same via kelvins), correct 30,0 °C; siirto 29,09 kg, mistakes 220 and 21,3; tarkistus-2 890,6, mistakes 768 and 501.
- Conditions stated: no change of state, insulated vessel, vessel's heat capacity and losses neglected.
- Every choice item has exactly one correct option; the distractors' feedback is physically right.
- Simulation run in the browser at eight settings (both experiments, a cold body, equal temperatures): Teq, Q and CB match my formulas; heat arrows reverse for a cold body; both curves end at T.
- The sim.js change since the last pass is only the Upota button's event listener; it starts the run and the model is unchanged.
- koe-1 isolates the material, koe-2 the hot-water mass; the measured keys exist in simState.
- Figures: water–sand rise ratio about 5,3 (4190/800 = 5,2); c-bars to scale within a few pixels.
