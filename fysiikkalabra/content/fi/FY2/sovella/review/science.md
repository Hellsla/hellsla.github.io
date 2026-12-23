VERDICT: PASS
CONTENT-HASH: ec54f6c52a983d00

## Blocking

## Polish
- solutions.md, fy2-s1 a) Annettu — after the repeated consumption was removed, the list reads "… ja kaupungin vuosikulutus … ja elinkaaren päästökertoimet". — Replace the first "ja" with a comma. Form only.
- fy2-s1 a) — carried: Kaava ends in N = E/(kP_n t), but Sijoitus computes E_1 first. Form only.
- fy2-s1 b) — carried: E is both the general energy in E = Pt and the city's annual consumption. Form only.

## Checked
- Full packet read; hash ec54f6c52a983d00 at the start and the end. The only new change is the Annettu line of s1 a): the consumption 380 GWh is now given once, and every datum the solution uses is still there.
- s1 a): 14,016 GWh; 27,1, so 28; 311 600, 186 200 and 4180 t; 40,2 and 98,7 %.
- s1 b): 58,1 and 54,5 MW; calm 7 MW, gap 73 MW; year averages 44,8 and 43,4 MW.
- s1 c): 9,636 GWh per park; 385 GWh, of which 15,4 GWh in winter, 7,1 MW.
- s1 d): 252,3 + 87,6 + 40,1 GWh; k = 0,114; 14 103 t; 95 %; 64,5 and 15,5 MW; 55,5 MW without biomass; share 10,6 %, fuel 0,16.
- Alternatives: 473 GWh, 4560 t; 0,54, 87 400 t, 72 %; the common mistake 43,8 GWh gives 9.
- s2 e): 33, 0 and 2460 kg; 1,3 %; 21–168 kg.
- All agree with answers.py and tasks.json; the tolerances accept the rounded answers.
- Points 4+4+3+5 = 16 and 3+2+4+4+3 = 16; the criteria add up and ask only what is given. Other methods accepted.
- Scope FY2; invented data and the invented source are marked; no method is called emission-free over its life cycle.
