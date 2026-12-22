VERDICT: PASS
CONTENT-HASH: 9077b8a3fdc44e8a

## Blocking

## Polish
- assets/sims/fy6/fy6-2/sim.js:1013 — on the 10 A range `ImA` turns the display's 0,10 A into "100" (mA). That reads as 1 mA resolution, but the range resolves only 10 mA. No experiment unlocks this range, so nothing is wrong today — keep the range's own resolution in the table cell (e.g. "0,10 A") or show what the display shows.
- lesson.md:318 — "Pienempi alue ei voi olla epätarkempi, kun … alueiden prosenttiosa on sama" also needs the same digit count n (stated correctly at :230) — add "ja numeroiden määrä".
- lesson.md:192 (photo caption) — "mittaa sen jännitettä" is true only with the selector on a voltage range. On a current range the same probes make the short circuit the chapter warns about (carried over from round 1) — add "jännitealueella".
- inquiry.json koe-1 intro — "mitä mittarille tapahtuu?" with the ammeter across the lamp: in the model nothing happens to the meter (136,4 mA < 199,9 mA, so no fuse blows). Carried over — ask "mitä mittari näyttää verrattuna sarjakytkentään?" instead.

## Checked
- One script recomputed every number from the task text with my own formulas (a series solve with the meter's own resistance; Δx = p·x + n·r). Sim: 97,83 mA, 1,500 V, 3,000 V, 4,49998 V. Ammeter across the lamp: 136,4 mA, lamp 9,09 mA at 1,24 mW < 4 mW, so dark with no fuse. Across the resistor: 272,7 mA, so the fuse blows. Worked example 0,0275 / 0,0095 V; siirto 152 % (mistakes 2 %, 17 %); tark2 6,23 mV (mistakes 4,23 and 24,23); virhe 0,050 V; exit 0,035 V; 4,50 ± 0,04 V. All agree with lesson-answers.py and the text.
- The changed sim.js: solve() is right for series, parallel and battery-across. A blown fuse leaves the meter open (in series I = 0 and Um = U0; across the lamp the lamp lights again, as the theory says). Rounding and OL are right. The red probe is always on the upstream node, so readings are positive, matching the sign rule and the pysähdy.
- The model box states ideal cells, the constant lamp resistance (a real filament's resistance rises), the meter resistances, the fuse behaviour and the 4 mW threshold. The readings are called model values.
- koe-1 and koe-2 lock range and N and vary only the connection; simState gives ImA/UV/lamppu at those values (screenshot 97,8 mA). koe-3 varies the range with N locked.
- ennuste-1/-2, kertaus, virhe, tarkistus-1: exactly one correct option each; every distractor's feedback is right and its numbers match the model.
- error-bands is to scale (6000 px/V; ±0,03 V and ±0,010 V bands, ratio 1:3). The connections, wrong-connection and multimeter figures match the text.
- Rounding: one significant figure, two when the first is 1, the same everywhere. "Noin 150 %" is justified by the reading having one significant figure.
- Definitions follow the guardrails: virheraja is kept apart from total uncertainty; "sisäenergiaksi" is used, never "lämmöksi"; the current is the same everywhere in an unbranched circuit, explained by charge conservation.
- Scope is inside FY6. Resistance is only introduced ahead of fy6-3. The low-voltage safety sentence is there.
- The model answers (johtopäätös; tarkistus-3 about 2 %) and the exit ticket agree with the theory.
