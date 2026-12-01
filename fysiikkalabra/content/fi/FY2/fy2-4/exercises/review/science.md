VERDICT: PASS
CONTENT-HASH: c35f7b513e5b4e32

## Blocking

## Polish
- exercises.json fy2-4-L3-01 — the table compares absolute kJ of two pumps but does not say both columns cover the same running time; "samassa ajassa (esimerkiksi tunnin käytössä)" in the caption makes the cross-pump comparison exact (C: the question is answerable from the table as given).
- solutions.md L3-03 Vastaus — "kaksi merkitsevää numeroa kuten tulevassa energiassa 240 J": 240 J has three by the house rule; the limiting data are the new η = 90 % and the square readings (2 and 8); name those.

## Checked
- Hash c35f7b513e5b4e32 at the start and the end.
- Recomputed in one script with my own formulas: L3-01 losses 300, 80, 20 (A) and 40, 200 (B) halved → 150, 40, 10, 20, 100 kJ, greatest 150 kJ; η_A 50 % → 68,75 %, η_B proposal 40 % → 65 %; table sums 400+300+80+20 = 800 and 160+40+200 = 400 kJ check out. L3-03 E_a = 2/8 · 240 J = 60 J, E_o' = 66,7 J, saving 72,2 % (tolerance 3 % accepts 72 %). L3-04 6,0 l · 32 MJ/l = 53,3 kWh, ratio 3,14, useful 15,3 and 13,3 kWh, loss 40 kWh. L3-02 2083 s → 2,1·10³ s. L2-03 0,228 kWh; L2-04 45 kW. All agree with answers.py and exercises.json.
- L3-01: the two stated assumptions (input energy unchanged, the halved loss becomes useful energy) make ΔE_a = E_h/2 follow from energy conservation; the solution's point that efficiency gives the share, not the size, of a loss is right.
- L3-03: the assumptions (same useful energy, η = 90 % at this load) are in the task and the solution; E_o' = E_a/η' and s = 1 − E_o'/E_o are derived symbolically before substitution; the check by sums and by the 10 % loss is real. The grid reading (8, 2, 6 squares) is unchanged.
- L3-04: the added "same size, driven the same way" is the condition the solution's equal-useful-energy argument needs.
- No answer moved outside its stated precision; units and tolerances fit; scope stays at one device's efficiency (no chain product, no internal energy).
