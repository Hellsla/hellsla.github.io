VERDICT: PASS
CONTENT-HASH: 9c1066242f8d9ba9

Scope: delta review of tasks s10-s16 (previously PASSed at 02ea8484 and again for the first layout re-break at b57f894d). This round covers only the second small layout change: s16 b power block split over two rows, and the s14 "common mistakes" d inline formula without the dot before sin. The rest is unchanged.

## Blocking

None.

## Polish

None.

## Checked

- Diff b57f894d..HEAD touches only solutions.md; no number, unit or meaning changed.
- s16 b: 0.012 kg * 9.81 m/s^2 * 0.147 m/s split with "&\;\cdot" on the second row; the product is unchanged.
- s14: u = 325 V sin(0.63) = 3.6 V; multiplication by juxtaposition before a function is standard and acceptable.
- Formulas identical across fi, en and fi-easy apart from decimal comma/point.
- practice.py check units/fy9-magnetismi-valo: OK (16 tasks, 247 points) in all three languages.
