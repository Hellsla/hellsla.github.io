VERDICT: PASS
CONTENT-HASH: 9731f3837d290bba

Full review (round 2): only `unit.json` `key_concepts` "potentiaali" changed after round 1 (my Blocking item 1). I re-checked what that change touches and re-read all five key concepts. The round-1 numeric recomputation still holds because nothing else changed.

## Blocking
None.

## Polish
1. (carried from round 1) The kartta figure, row "kondensaattorin energia", writes $E = \tfrac12 CU^2$. The formula section uses $W$, and $E$ is the field strength. Use $W$.
2. (carried) s4 b: $12\,\text{kV}$ is an RMS value. The peak is about $16\,\text{kV}$, which gives about $5\,\text{mm}$ in the uniform-field model. One clause naming the RMS value would do.
3. (carried) Ydinajatus, "Siksi varausta on vain noin $0{,}9\,\mu\text{C}$": the definition sentence now sits between the cause and "Siksi". This is optional.
4. The potentiaali card writes $E_\text{p} = qV$, but the formula section uses $V = E_\text{p}/Q$ with $Q$. The physics is the same, so this is only a symbol choice.

## Checked
- The potentiaali card now reads "Kertoo, kuinka paljon sähköistä potentiaalienergiaa varauksella on yhtä varausyksikköä kohti: $E_\text{p} = qV$." This is correct (potential energy per unit charge). It agrees with unit.md's "sähköinen potentiaalienergia", with the description and contribution ("sähköinen potentiaalienergia ja potentiaali"), with Ydinajatus's "potentiaalienergiaksi" and with the inquiry solutions. "Kahden kohdan potentiaalien erotus on niiden välinen jännite" agrees with $U_{AB} = V_A - V_B$.
- Re-read of the other key concepts:
  - sähkökenttä: $\overline{F} = q\overline{E}$, and the force on a positive charge points along the field.
  - kapasitanssi: $C = Q/U$, unit farad.
  - kondensaattori: energy stored in the field between the plates, $W = \tfrac12 CU^2$.
  - läpilyöntilujuus: about $3\,\text{MV/m}$ for air.
  
  All five are correct and consistent with the theory and the tasks. No guardrail is broken.
- Round 1 (unchanged text):
  - All 80 values were recomputed in one script and agree.
  - Every choice item has exactly one correct option, and the distractor feedback is right.
  - The rubric points add up (8 tasks, 125 points).
  - The s1 force diagram is right.
  - Significant figures and safe-side rounding are right.
  - The scope is FY4/FY6.
- `units.py hash` gave 9731f3837d290bba at the start and at the end.
