VERDICT: PASS
CONTENT-HASH: 85babed793e3

## Blocking
None. The six earlier items are fixed:
1. False "Oikosulku": 24 V over 1 Ω, and 1,5 V (Rs 1 Ω) in series with 24 V and 10 Ω, are no longer flagged. Real short circuits still are. Both circuits are in the tests.
2. `short_ideal` now also names unequal ideal batteries in parallel (fi, en, fi-easy).
3. Rs is drawn in 0,1 Ω steps: in 300 draws every hidden E and Rs equals the value shown after reveal.
4. The real lamp's label shows 1,5 V; 15,0 mA.
5. Dots at "nopea" with 6 A move a quarter of the gap per 60 Hz frame at 390 and 1280 px, so the direction reads correctly.
6. The dots' speed limits, the 0,1 mA limit and "pariston ulkopuolella" are stated in all three languages.

## Polish
- `model` item 5: the limits could be numbers. At normal speed the speed is constant below 50 mA, so parallel 500 Ω and 1 kΩ branches at 6 V look equal. The upper limit is about 4–5 A, or about 2–2,5 A at "nopea".
- `short_ideal`, fi-easy: "kaksi erilaista ideaalista paristoa" is loose. More exact: "kaksi ideaalista paristoa, joiden lähdejännitteet ovat erisuuret, on kytketty rinnan".

## Checked
- The diff since f7bf2ef10f: code, tests and texts in fi, en and fi-easy.
- `virtapiirilabra.test.js` passes (6974 checks). My 20 000 random real-lamp circuits all converged (at most 86 iterations).
- `p_load` with its new probe points: the voltmeter reads the terminal voltage E - Rs I in all 300 draws.
- Load curve with 6 V, 0,8 Ω: fit U = -0,800 V/A · I + 6,00 V, right.
- A preset empties the table, so rows of different circuits are not fitted together; undo brings the rows back. Two identical rows give no line and the hint to change the circuit.
- The added texts (R at the rated voltage, "lähes oikosulkee", a line only for points on a line, two meters for a graph) are right.
