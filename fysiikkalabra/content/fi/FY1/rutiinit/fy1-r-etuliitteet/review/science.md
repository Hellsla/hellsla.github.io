VERDICT: PASS
CONTENT-HASH: 9b67389777af0af5

## Blocking

None.

## Polish

- ms-s, context `salama` 100–999 ms ("gap between the lightning flash and the thunder"): a gap of 0.1–1 s means the strike was 34–340 m away. That is possible but unusual. A different context (e.g. a camera shutter time) would avoid the odd picture. Not an error.

## Checked

- Earlier Blocking 1 is fixed. mm-m `kyna` (pen) is now 100–199 mm in all 100 rows, which is a realistic pen length.
- mg-g `marja` (small dried berry) is now 100–500 mg (rows 100–500), which fits a raisin-sized berry.
- 'Sijoitus' is now written number first, with the right factor and target unit in every variant: s·10⁻³ m, s·10⁻³ km, l·10⁻³ µm (nm→µm), d·10⁻³ mm (µm→mm), t·10⁻³ s, m·10⁻³ g.
- All 24 tests recomputed with my own SI prefix factors: all match. All 1800 rows recomputed with Decimal and round-half-up: answer, sn, value within the context range, and every error value from its formula. No error value comes within 2 % of an answer. Every answer is an exact power-of-ten shift, so "tarkka" (exact value) is the right check.
- Every error feedback is still true for its trigger. fi, en and fi-easy agree.
- `rutiini.py check` ok (1800 instances); `scripts/test_rutiini.py`: all tests passed.
