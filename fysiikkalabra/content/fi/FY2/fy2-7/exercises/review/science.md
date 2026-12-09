VERDICT: PASS
CONTENT-HASH: 0ec402d6d106dd02

## Blocking

## Polish

## Checked
- Hash 0ec402d6d106dd02 at the start and at the end.
- Delta only: in fy2-7-L2-11, the task text ("esimerkiksi noin 0,5 kW"), the correct reason and its feedback, and the wording of the Oletukset, Tarkempi lasku and Järkevyys rows in solutions.md.
- The task text now marks 0,5 kW as an example value, so it no longer suggests a statistic (previous Polish done; C).
- The correct reason now uses 0,5 kW · 8760 h, which gives kilowatt-hours as it says (previous Polish done). Its feedback defines 1 kWh as an energy: 1 kW · 3600 s = 3,6·10^6 J, which is right.
- Tarkempi lasku: 0,5 · 8760 = 4380 kWh; 4380 · 3,6·10^6 = 1,58·10^10 J → 10^10 J. Unchanged and right.
- Järkevyys: the extremes 0,25…0,9 kW give 7,9·10^9…2,8·10^10 J, the same decade. "Joule on pieni yksikkö" and 1 kWh = 3,6 MJ are right. 15,8 GJ is "kymmeniä gigajouleja" only loosely, but the decade is right (C).
- The other options and their feedback, and answers.py (1,58·10^10 J, decade 10), are not in the diff and still hold.
