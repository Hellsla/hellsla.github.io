VERDICT: PASS
CONTENT-HASH: 5f903cc77d389b62

## Blocking
None.

## Polish
- kl-isobaari-t / manta still reaches 775 K (sylinteri 598 K). This is possible but not everyday.
- kl-isobaari-t / ilmapallo: the maximum is 342 K (69 °C). This is acceptable (a sauna).

## Checked
- `rutiini-hash` was the same at the start and the end: 5f903cc77d389b62.
- Blocking 1 is fixed. Step 4 of kl-isoterminen-p now says the pressures and the volumes are each in one unit and that the temperature stays constant. Changed in fi, en and fi-easy; the other variants keep their correct kelvin sentence.
- Blocking 2 is fixed: both ruisku contexts became an astia (one with a flexible lid, one with a piston). Their litre volumes of 5–20 L (5,43–24,7 L) and 10–20 L are realistic. The pumppu range is now 0,500–1,00 L.
- Blocking 3 is fixed: ilmapallo has $V_2/V_1\le1{,}20$ and gives 291–342 K (median 315 K).
- Blocking 4 is fixed: rengas now says "kokonaispaine (ilmanpaine mukaan lukien)", in all three languages. With 300–350 kPa the result is 316–423 kPa.
- Changed tests recomputed: 4,60 L; 316, 291, 342 and 319 K; 321 and 328 kPa; 404 and 480 kPa. All agree, and so do the unchanged tests.
- New packet: 1 200 rows and all error values recomputed: 0 mismatches. The closest distractor is the ilmapallo erotus, which is at most 0,93 of the answer. It is still distinct at 3 sf.
- Three-language check: clean. `physics_phrases.py`: 0 hits.
