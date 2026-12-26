VERDICT: PASS
CONTENT-HASH: 5de17972a3019d08

## Blocking
None.

## Polish
- en, both situations — the unit is written `snt/kWh` (explained as cents), while the English exercises of fy6-16 use `c/kWh` — use one.

## Checked
- Change since the last PASS (vuosikulutus, Principle): the energy used is charged at the price per kilowatt-hour, fixed charges left out. Right, and the same in the three languages.
- All 600 rows recomputed with exact decimals from my own formulas (P·t·30·c/100 and W·c/100): answers, rounding and figures agree. All 8 hand tests agree.
- Error values recomputed in every row: one day only, cents instead of euros, division instead of multiplication. Each is the mistake its feedback names, and none lies within 5 % of the right answer.
- Ranges 0.2–2 kW, 1–8 h, 101–999 kWh, 5–25 snt/kWh; costs 0.30–120 € and 5.05–250 €: plausible.
- Hash the same at the start and at the end.
