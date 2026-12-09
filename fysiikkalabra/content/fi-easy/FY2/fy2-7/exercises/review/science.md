VERDICT: FAIL
CONTENT-HASH: 34bcc1e191783a0b

## Blocking
- exercises.json:408 (fy2-7-L2-11, the reason marked correct) — "Teho on $500\,\text{W}$ ja aika $8760\,\text{h}$, joten $E = Pt$ antaa kilowattitunteja" is a unit error (A): 500 W · 8760 h gives watt-hours (4,38·10^6 Wh), not kilowatt-hours. Every distractor in this task is about a unit mistake, and the option marked correct contains one. — Write "Teho on $0{,}5\,\text{kW}$ ja aika $8760\,\text{h}$, joten $E = Pt$ antaa kilowattitunteja."

## Polish
- exercises.json:409 — "Yksi $1\,\text{kWh}$ on teho $1\,\text{kW}$ yhden tunnin ajan" calls kWh a power. The lesson's misconception box says kWh is energy, not power. — Write "$1\,\text{kWh}$ on energia, jonka teho $1\,\text{kW}$ muuntaa tunnissa, eli $3{,}6\cdot10^{6}\,\text{J}$."
- solutions.md:388 — "gigajoulejaa" is a typo for "gigajouleja". Also, 1,6·10^10 J = 16 GJ, so "noin kymmenen tai kymmeniä gigajouleja" would be exact.

## Checked
- Hash 34bcc1e191783a0b at the start and the end (`--exercises --lang fi-easy`).
- Delta only: fy2-7-L2-11 (new).
- Recomputed in one script with E = Pt: 0,5 kW · 8760 h = 4380 kWh = 1,58·10^10 J, so the order of magnitude is 10^10 J. The 0,25 and 0,9 kW extremes give 7,9·10^9 and 2,8·10^10 J, also 10^10.
- Distractors: 3600 J/kWh gives 1,6·10^7 J → 10^7; one month (730 h) gives 365 kWh = 1,3·10^9 J → 10^9; 5 kW gives 1,6·10^11 J → 10^11. 8760/730 = 12 ("yli 10 kertaa"). Exactly one option is correct.
- Reasons 1, 3 and 4: 0,5 kW · 3,15·10^7 s = 1,6·10^7 kJ; 43 800 kWh; 4380 · 3600 J = 1,6·10^7 J. The feedback is right.
- A mean power of 0,5 kW without electric heating (4380 kWh a year) is realistic for a flat. Scope stays in FY2 (E = Pt and kWh).
