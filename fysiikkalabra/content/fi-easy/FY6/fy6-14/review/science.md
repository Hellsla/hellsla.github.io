VERDICT: PASS
CONTENT-HASH: c641fe89404db8e9

## Blocking

## Polish
- lesson.md:17 and lesson.md:107 — "Resistanssi kasvaa, kun lanka kuumenee. Siksi lamppu rajoittaa itse virtaansa" names the warming as the cause. The filament limits the current because it has a resistance at all, and the warming adds to that — use the tarkistus-3 wording ("noudattaa likimain Ohmin lakia, ja sen resistanssi kasvaa …").
- lesson.md:107 — "Piirissä ei olisi vastusta, jonka yli ylimääräinen jännite jäisi" followed by "vain pariston sisäinen resistanssi ja johdot" is physically right (it means no resistor component) and no longer contradicts the 2,5 A estimate. The model answer's wording is clearer. Optional.
- inquiry.json:117 (koe-1) — ennuste-1's feedback quotes the 6,0 V model values (1,91 V, 12,4 mA), but the suggested voltages leave out 6,0 V — add 6,0 V to the list.
- inquiry.json:183 (koe-2) — a 5,0 V reverse bias sits right at the "noin 5 V" breakdown limit that the sim's model box gives for a real LED — say that the model ignores it, or use 4,0 V.

## Checked
- Round-1 finding resolved. Both lesson.md:107 and inquiry.json:601 (tarkistus-3) now put the excess voltage across the internal resistance and the wires, which is consistent with (4,5 V − 2,0 V) : 1 Ω ≈ 2,5 A. The model gives U_D ≈ 2,18 V at 2,5 A, so "suuruusluokkaa" is fair (C).
- sim.js diff 88e300b0a8..HEAD: only `head()` changed (notch and white underlay); tips, bases and directions are unchanged. The models, `state()`, the simState keys, the adapter and `reset` are untouched.
- Recomputed with my own bisection solver. Koe-1: U_D 1,77–1,94 V, I 0,70–21,4 mA, U_R ×3,55 from 3 V to 6 V. Koe-4: 0,710/1,897/2,874 V. Koe-3 table. MPP at 27 Ω, 4,98 V, 184 mA, 0,918 W. η = 15 %. U_t = 6,00/5,72/5,36 V. All match.
- The worked example (200 Ω, 0,080 W, 18 mA check), the pysähdy (150 Ω), kertaus (200 Ω), virhe (350 Ω, 16 mA), siirto (24,76 W, its mistakes, 75 %) and the exit ticket are all correct.
- Each choice item has exactly one correct option, and every distractor's feedback is right.
- Every experiment isolates its varied parameter, and all the measured keys exist in simState.
- The scaled figures match the model.
- The model's limits (no leakage, no breakdown, ideal source, constant cell temperature) are stated. Scope fits the FY6 täsmennys.
- Hash at start and end: c641fe89404db8e9.
