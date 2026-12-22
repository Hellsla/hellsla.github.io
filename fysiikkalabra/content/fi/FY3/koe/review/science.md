VERDICT: PASS
CONTENT-HASH: 75ce231c53960aec

## Blocking
- none

## Polish
1. k3 a) Kaava: $n = \dfrac{pV}{RT}$ should carry the state index ($T_1$), as $V = Ah_1$ does. Stopping at $n = pV/(RT_1)$ and not substituting $p$ and $V$ back in is fine, because $p$ is asked on its own.
2. k7 d) The new Kaava now defines $\Delta U = U_\text{vanha} - U_\text{uusi}$. That is correct, but in this exam $\Delta U$ also stands for the change in internal energy (k1 e, k3 d). Writing $(U_\text{vanha} - U_\text{uusi})$ throughout, or $U_1 - U_2$, would avoid the clash.
3. k7 e) Kaava: $Q_1$ and $W$ mean the annual quantities in b) but the per-MWh quantities here. That is acceptable because Periaate says "$1{,}0\,\text{MWh}$". The heat could be named for this part, e.g. $Q_1 = 1{,}0\,\text{MWh}$ under Annettu.
4. Carried over: k2 d) the rubric says "noin $10\,{}^\circ\text{C}$" and the solution "noin $9\,{}^\circ\text{C}$" (the exact shift is $9{,}4\,{}^\circ\text{C}$). k6 d) "Hyväksytään myös" accepts 7–8 min, about 290–330 kJ/kg, but the 6 % tolerance starts at about 297 kJ/kg. k4 a) Järkevyys says "lähes yhtä suuri" for 333 vs 419.
5. k5 d) Vastaus gives $51\,\text{m}$ after a Sijoitus of $51{,}8\,\text{m}$ without saying why. A short reason would stop it looking like a rounding error: an upper limit is rounded down, because at $52\,\text{m}$ the pressure is already about $167\,\text{kPa} < 169\,\text{kPa}$.

## Checked
Delta review (task 88.4b, correction B 535). The hash was 75ce231c53960aec at the start and the end. The committed version before the change hashes to 09aa7395019efc50, which is the version of my previous PASS, so this diff is the only difference.

- The diff has three changed lines, all in k5 d: Sijoitus ($51{,}8\,\text{m}$), Vastaus (enintään noin $51\,\text{m}$) and the rubric's units_precision detail (both values). Nothing else changed in tasks.json or solutions.md; the code in `lessons/FY3/koe/` is unchanged. The LaTeX, decimal commas and units are correct.
- Recomputed: $h_\text{max} = 481\,000/(947 \cdot 9{,}81) = 51{,}78\,\text{m}$. The pressure is 176,2 kPa at 51 m (no boiling) and 166,9 kPa at 52 m (below 169 kPa, boiling). Rounding the limit down is right.
- answers.py gives 51,8. The 2 % tolerance accepts 50,8–52,8 m, so both 51 and 52 pass.
- Järkevyys still holds: $156\,\text{kPa}/(\rho g) = 16{,}8\,\text{m}$, and 35 m + about 17 m agrees with 51,8 m.
- Part c (325 kPa at 35 m), Yleisiä virheitä, Hyväksytään myös and the rubric's assumptions criterion agree with the new values. No other mention of 52 m remains in the exam.
- `practice.py check FY3/koe`: OK (7 tasks, 120 points).

The other tasks were not recomputed in this round; their findings stand from the previous review (09aa7395019efc50), where every number was recomputed.
