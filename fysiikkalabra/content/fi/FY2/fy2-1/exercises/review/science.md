VERDICT: PASS
CONTENT-HASH: 60c7a58f80cc818c

## Blocking

## Polish
- content/fi/FY2/fy2-1/exercises/solutions.md:200 (L3-01 Periaate) — "Systeemi on eristetty" does not name the system, and the task does not state the condition. — Name it as L3-02 and L2-08 do, e.g. "Pulkka, lapsi, mäki ja ilma muodostavat eristetyn systeemin" (C, not wrong).

## Checked
- Hash 60c7a58f80cc818c at the start and at the end.
- Round-1 Blocking fixed: solutions.md:226 L3-02 Periaate now says "muuttuu $0{,}80$-kertaiseksi (pienenee viidesosalla)". This agrees with the Kaava $E_n = 0{,}80\,E_{n-1}$, the Sijoitus and the task. No "kasvaa tekijällä" is left in the fi, en or fi-easy solutions.
- Round-1 Polish: the L3-01 Vastaus is now $9{,}0 \cdot 10^{2}\,\text{J}$ (two significant figures shown). In the L3-04 c) last paragraph, "yli $70\,\text{PJ}$ … yli $190\,\text{PJ}$" now agrees with part c).
- L3-01, my own model: $E_\text{k,B} = 2400 - 1200 - (2400-1800)/2 = 900\,\text{J}$. This matches answers.py and json (900, J, 0,02).
- L3-02: $5{,}00 \cdot 0{,}8^n$ falls below $2{,}00\,\text{J}$ first at $n = 5$ ($1{,}638\,\text{J}$), so $E_\text{lämpö} = 3{,}36\,\text{J}$. This matches answers.py (3,3616) and json.
- L3-04: 470/1200 = 39,17 % (json 39,2); 218 GJ per inhabitant; replace > 70 PJ, so hydro and wind produce > 190 PJ. The task text now states the constant total as an assumption. The Periaate and answer c) use conservation only for "the energy must come from another source".
- One script checked all 17 answers.py values against json within tolerance: no mismatch.
- Scope: conservation with friction and bounce losses only. No work, force or $Q = cm\Delta T$.
