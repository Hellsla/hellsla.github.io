VERDICT: FAIL
CONTENT-HASH: 9b428834719a40de

## Blocking
- **A (causality)** `inquiry.json`, `oikea-koe`, model answer, third bullet: "The battery is weak: its voltage drops when the current grows. That is why the terminal voltage is smaller in the parallel connection." — the cause is wrong. The terminal voltage of every real battery drops when the current grows (internal resistance, taught in fy6-8), not only that of a weak one. The example data (4.47 V to 4.40 V for 33 mA more, about 2 ohm) show an ordinary battery. The lesson's theory calls its battery ideal, so the student would conclude that a good battery keeps its voltage and that this normal result is a fault. Suggested: "The voltage of the battery drops slightly when the current grows: a real battery is not ideal. That is why the terminal voltage is smaller in the parallel connection. In a weak battery the voltage drops more."

## Polish
None.

## Checked
batch delta review: new optional experiment `oikea-koe` only. Recomputed: nominal series 9.4 mA (1.41 V and 3.09 V), nominal parallel 30.0 + 13.6 = 43.6 mA; example data give 150.5 and 330 ohm in series, 151 and 333 ohm in parallel (within a few per cent); 1.40 + 3.07 = 4.47 V, 29.1 + 13.2 = 42.3 mA; largest power 0.135 W < 0.25 W; meter ranges, ammeter short circuit and criteria right.
