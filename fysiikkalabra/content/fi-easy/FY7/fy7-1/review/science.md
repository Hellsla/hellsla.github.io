VERDICT: PASS
CONTENT-HASH: 563f23020ab31b49

## Blocking

## Polish
- inquiry.json:349 — "Kulma pohjoisesta on itäkomponentin ja pohjoiskomponentin suhde": the ratio is the tangent of the angle — "Kulman tangentti on itäkomponentin ja pohjoiskomponentin suhde".
- inquiry.json:263 — "kokonaiskentän suuntaiseksi eli kenttäviivan suuntaiseksi": in exp-1 (Earth's field on) the needle does not follow the drawn lines, which are the magnet's own — "kokonaiskentän kenttäviivan suuntaiseksi".
- lesson.md:86 — "Kuumenna rautaa riittävän kuumaksi" reads as an instruction to heat iron to 770 °C — "Kun rauta kuumennetaan riittävän kuumaksi, noin …".
- lesson.md:113 — the caption says each filing turns along the field but not that it becomes magnetised, which is why it turns — "Jokainen pieni rautahippu magnetoituu ja kääntyy kentän suuntaan".

## Checked
- My own two-pole model, one script: exp-1 B_m 30.0 / 15.5 / 9.15 / 2.87 µT and θ 65.0 / 47.9 / 33.2 / 11.6° at 10/12/14/20 cm; ratio 10.449 (stated 10.4; readouts 10.3, inside the tolerance).
- Exp-2: θ = 90°, 13°, −90°, 167°, 90° at φ = 0°, 45°, 90°, 135°, 180°. Each experiment locks everything except the varied parameter, and simState gives `theta` and `Bm`.
- Worked example 17.9 → 18 µT, total 22.7 µT; components 14.3 and 50.0 µT; formula figure 24.4 µT at 55.0°; pysähdy 50 µT.
- virhe 22.8 µT, 52.1°; siirto 37.6°, mistakes 55.0°, 59.0°, 52.4° each matched to its error; exit ticket 5000 µT, 96 times; kertaus 500 m.
- Simulation run in the fi-easy preview: 128 states (r, φ, magnet direction, Earth on/off) match my model in B_m and θ; the needle settles at θ; no page errors.
- The changed howto sentence is true: dragging sets r and φ (16 cm, 90°), ↑ ↓ change r by 1 cm, ← → turn φ by 15°.
- Figures: domains, bar field (S to N inside), Earth (S near geographic north), vector sum, inclination, like poles with a zero in the gap; all agree with their texts.
- Every choice item has exactly one correct option, and each distractor's feedback gives the right reason.
- Pole naming agrees in theory, misconceptions, summary and check-1; every formula and number equals the standard Finnish lesson; no para- or diamagnetism.
