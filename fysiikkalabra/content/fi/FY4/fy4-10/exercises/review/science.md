VERDICT: PASS
CONTENT-HASH: b7bb8f56a79b48eb

## Blocking

## Polish
- solutions.md:238 (L3-05) — part b uses 1.958 m/s², while the graph step just above gives 1.96 m/s² — show the unrounded value there too (−1.958 ≈ −1.96 m/s²).

## Checked
- Mode: delta. Only the diff and the tasks it touches were judged; captures not opened (text change).
- L3-01: with the shown 1.990 m/s, h = 0.20184 m, so 0.2018 m = 20.18 cm is right for the written chain; unrounded 20.185 cm is the key. The answer 20 cm is unchanged; answers.py changed only in its comment.
- L3-03: 3.0 · 4.0 / 120 = 0.10 m/s and 12.0 m / 0.10 m/s = 120 s. The new sentences keep the right mechanism: gravity acts, but the astronaut, the tool and the station share the same free fall, so the velocity relative to the station is constant.
- L3-05: a = −0.47 / 0.24 = −1.958 m/s², F = 0.60 kg · 1.958 m/s² = 1.175 N (key), v₀ = 0.9975 ≈ 1.00 m/s, momentum 0.600 kg·m/s on both sides. "Continuing the steady change of velocity back to t = 0" is a right description of the extrapolation.
- L3-04: only the label changed to "Mallivastaus"; 79.4 km/h, and 72.5 and 85.8 km/h at μ = 0.50 and 0.70, hold.
- Hash the same at the start and the end.
