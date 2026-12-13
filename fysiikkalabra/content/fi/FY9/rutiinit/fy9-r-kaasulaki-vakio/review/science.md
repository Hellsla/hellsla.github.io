VERDICT: FAIL
CONTENT-HASH: 5700e44c4753f361

## Blocking
1. **kl-isoterminen-p step 4 is wrong (A).** "Ei tarvita: lämpötilat ovat jo kelvineinä …" (fi, en, fi-easy), but this variant gives no temperatures. Write: the pressures are in the same unit and so are the volumes, so the units cancel in the ratio.
2. **ruisku in litres (A).** kl-isobaari-v uses $V_1=5{,}00\ldots20{,}0\,\text{L}$ and kl-isoterminen-p uses $V_1=10{,}0\ldots20{,}0\,\text{L}$ for a syringe. Use mL (for example 5,00–20,0 mL, if the unit table parses `mL`) or another container.
3. **kl-isobaari-t / ilmapallo: unrealistic temperature (A).** $V_2/V_1$ up to 2,25 gives $T_2=317\ldots648\,\text{K}$ (median 444 K, about 170 °C) for a rubber balloon. Narrow it to $V_2/V_1\lesssim1{,}15$ (for example $V_1=2{,}50\ldots3{,}00$, $V_2=2{,}70\ldots3{,}30\,\text{L}$).
4. **kl-isokoori-p / rengas: absolute pressure not said (B).** $p/T$ = constant holds only for the total pressure. 200–250 kPa reads as the familiar tyre gauge reading, and scaling a gauge value gives a wrong $p_2$. Say "kokonaispaine" and use about 300–350 kPa.

## Polish
- kl-isoterminen-p / pumppu: a bicycle pump cylinder of 1–2 L is large (a floor pump is about 0,3–0,5 L).
- kl-isobaari-t / manta and sylinteri reach 900–1000 K. Possible in a lab, but 400–600 K would feel more everyday.

## Checked
- `rutiini-hash` was the same at the start and the end: 5700e44c4753f361.
- All 19 tests recomputed ($V_1T_2/T_1$, $T_1V_2/V_1$, $p_1T_2/T_1$, $p_1V_1/V_2$): all agree.
- All 1 200 rows and all error values recomputed: 0 mismatches. kaanteinen, erotus ($V_1+T_2-T_1$ and $T_1+V_2-V_1$) and suora are produced exactly as their feedback describes, and every ratio is clearly away from 1.
- Physics: the conditions (constant p, V or T, closed amount of gas) are stated in every context. The isothermal contexts say "hitaasti", which is good. Directions in step 7 are correct (the expansion case of manta is covered).
- 7 steps, three languages, all error texts. `physics_phrases.py`: 0 hits.
