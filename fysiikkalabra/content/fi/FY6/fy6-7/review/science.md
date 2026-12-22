VERDICT: FAIL
CONTENT-HASH: 4d845bbbb27d32c2

## Blocking
- content/fi/FY6/fy6-7/lesson.md:79 — B (unstated condition). The sentence on heating devices is correct. But the text now says that electronics are not treated in this course, while the lesson applies P = UI to a television (inquiry.json:27, 230 V · 0,43 A ≈ 99 W) and gives I = P : U for any "laite". The old text covered these with an assumption (power factor about one); that assumption is gone — replace "Moottoreissa ja elektroniikassa lasku on mutkikkaampi, eikä sitä käsitellä tässä kurssissa." with "Moottoreissa ja elektroniikassa lasku on mutkikkaampi, ja todellinen virta voi olla suurempi kuin $P : U$. Tässä kurssissa niidenkin teho ja virta arvioidaan kaavalla $P = UI$." No AC term is needed.

## Polish

## Checked
- Delta only: the mains-voltage paragraph and the replaced pictures.
- 230 V is the value with which P = UI gives the average power of a resistive load; "tällä arvolla samoin kuin tasajännitteellä" is right without the word "tehollinen".
- For a given power a motor or electronic device draws at least P : U, so the proposed "voi olla suurempi" has the right direction.
- Recomputed: 2000 W : 230 V = 8,70 A; 230 V · 0,43 A = 98,9 W; 230 V · 0,50 A = 115 W.
- Summary (lesson.md:178) limits I = P : U to heating devices: right.
- kWh picture: 1 kW · 1 h = 1 kWh = 3,6 MJ, right.
- Hash the same at the start and at the end.
