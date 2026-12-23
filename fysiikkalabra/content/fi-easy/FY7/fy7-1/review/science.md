VERDICT: PASS
CONTENT-HASH: afd14e48ba4f073d

## Blocking

## Polish
- inquiry.json:354 — "Kulma pohjoisesta on itäkomponentin ja pohjoiskomponentin suhde": the ratio is the tangent of the angle — "Kulman tangentti on itäkomponentin ja pohjoiskomponentin suhde".
- inquiry.json:268 — "kokonaiskentän suuntaiseksi eli kenttäviivan suuntaiseksi": in exp-1 the needle does not follow the drawn lines, which are the magnet's own — "kokonaiskentän kenttäviivan suuntaiseksi".
- lesson.md:86 — "Kuumenna rautaa riittävän kuumaksi" reads as an instruction to heat iron to 770 °C — "Kun rauta kuumennetaan riittävän kuumaksi, noin …".
- lesson.md:113 — the caption does not say that each filing becomes magnetised, which is why it turns — "Jokainen pieni rautahippu magnetoituu ja kääntyy kentän suuntaan".

## Checked
- Option figures judged from the shared generator and the Finnish captures (this version has no captures of them): needle west, south, north, east, each as its option says.
- The figures differ only in the needle, use the same pole colours as the simulation and give no verdict.
- Prediction 2 has exactly one correct option: my two-pole model gives θ = −90° at φ = 90° without Earth's field; the three distractors are wrong for the reasons their feedback gives.
- Exp-1 recomputed: B_m 30.0 / 15.5 / 9.15 / 2.87 µT, θ 65.0 / 47.9 / 33.2 / 11.6° at 10/12/14/20 cm; ratio 10.45 (10.3 from the readouts, inside the tolerance).
- Exp-2 recomputed: θ = 90°, 13°, −90°, 167°, 90° at φ = 0°, 45°, 90°, 135°, 180°.
- virhe 22.8 µT, 52.1°; siirto 37.6° with mistakes 55.0°, 59.0°, 52.4°; B_h 14.3 and B_v 50.0 µT; total of 14 and 20 µT 24.4 µT at 55.0°.
- sim.js on disk (code read, not run this round) uses the same two-pole field and scale as my model.
- Shared drag helper with this sim (code read): r and φ are clamped and snapped to the sliders, φ wraps over 360°, and a slider locked by an experiment is not written, so both experiments still isolate their varied parameter; the howto text agrees.
