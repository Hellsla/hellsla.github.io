VERDICT: PASS
CONTENT-HASH: df73c75bc2bebbf9

## Blocking

## Polish
- content/fi-easy/FY2/fy2-1/exercises/solutions.md:200 (L3-01 Periaate) — "Systeemi on eristetty" does not name the system. — Name it, e.g. "Pulkka, lapsi, mäki ja ilma muodostavat eristetyn systeemin" (C, not wrong).

## Checked
- Hash df73c75bc2bebbf9 at the start and at the end.
- Round-1 Blocking fixed: solutions.md:226 L3-02 Periaate now says "muuttuu $0{,}80$-kertaiseksi (pienenee viidesosalla)". This matches the Kaava, the Sijoitus and the task. No "kasvaa tekijällä" is left.
- Round-1 Polish: in L3-04 c), "yli $70\,\text{PJ}$ … yli $190\,\text{PJ}$" is now consistent. The L3-01 Vastaus is $9{,}0 \cdot 10^{2}\,\text{J}$.
- L3-01, my own model: $E_\text{k,B} = 2400 - 1200 - 300 = 900\,\text{J}$. The task states the equal-loss assumption and B at half height.
- L3-02: $5{,}00 \cdot 0{,}8^5 = 1{,}638\,\text{J}$, so $n = 5$ and $E_\text{lämpö} = 3{,}36\,\text{J}$. The Perustelu is correct.
- L3-04: 39,2 %, 218 GJ, > 70 PJ and > 190 PJ. The task text and the Periaate present the constant total as an assumption, and conservation only as "the replaced energy must come from another source".
- One script checked all 17 answers.py values against the fi-easy json: no mismatch. The L3 answers, units and tolerances are identical to fi.
- Scope stays in FY2.
