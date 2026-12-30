VERDICT: PASS
CONTENT-HASH: be4fdbf5d167bc4a

## Blocking

None.

## Polish

- `debroglie-v`, `kide`: electrons of 2–6·10⁶ m/s have only 11–100 eV and hardly pass through a crystal. "Kiteen pintaan" (surface diffraction) would be more realistic than "ohueen kiteeseen".
- `debroglie-u`, `putki`: diffraction tubes with a graphite film use some kilovolts, not 300–999 V.
- `debroglie-v`, Järkevyys: at 1.0·10⁶ m/s λ = 727 pm, several atomic diameters and longer than typical crystal plane spacings allow for diffraction; "voi näkyä" is loose there.
- fi-easy: "elektronit voivat taipua kiteessä" → the electrons' waves bend.

## Checked

- 8 hand tests and all 600 rows recomputed from h, m_e and e with my own code: answers and every error value match, and the shown substitutions give the stored answers.
- Each feedback names its slip (missing 10⁶, metres, inverted ratio, missing 2, missing root).
- Non-relativistic model: v at most 9.0·10⁶ m/s = 3.0 % of c, as the text says; at 999 V about 6 % of c, error in λ about 0.05 %.
- "Levosta" is stated wherever eU = p²/2m is used. Three figures are justified by v or U.
- fi, en and fi-easy agree in the physics. `rutiini.py check` ok.
