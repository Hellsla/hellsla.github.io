VERDICT: FAIL
CONTENT-HASH: f5c264c3f39a44f0

## Blocking
- **A (causality)** `inquiry.json`, `oikea-koe`, model answer, third bullet: "Paristo on heikko: sen jännite pienenee, kun virta kasvaa. Siksi napajännite on rinnankytkennässä pienempi." — the cause is wrong. The terminal voltage of every real battery drops when the current grows (internal resistance, taught in fy6-8), not only that of a weak one. The example data (4.47 V to 4.40 V for 33 mA more, about 2 ohm) show an ordinary battery. The lesson's theory calls its battery ideal, so the student would conclude that a good battery keeps its voltage and that this normal result is a fault. Suggested: "Pariston jännite pienenee hieman, kun virta kasvaa: oikea paristo ei ole ihanteellinen. Siksi napajännite on rinnankytkennässä pienempi. Heikossa paristossa jännite pienenee enemmän."

## Polish
None.

## Checked
batch delta review: new optional experiment `oikea-koe` only. Recomputed: nominal series 9.4 mA (1.41 V and 3.09 V), nominal parallel 30.0 + 13.6 = 43.6 mA; example data give 150.5 and 330 ohm in series, 151 and 333 ohm in parallel (within a few per cent); 1.40 + 3.07 = 4.47 V, 29.1 + 13.2 = 42.3 mA; largest power 0.135 W < 0.25 W; meter ranges, ammeter short circuit and criteria right.
