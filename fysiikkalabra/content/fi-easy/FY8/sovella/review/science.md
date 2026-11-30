VERDICT: FAIL
CONTENT-HASH: a6991f9a6daed916

## Blocking
- **A, solutions.md fy8-s3 Yleisiä virheitä (new line):** "pisteistä $r = 2{,}0\,\text{cm}$ ja $3{,}0\,\text{cm}$ tulee $d \approx 2{,}4\,\text{cm}$" is wrong. From the task data these two points give $d = 1{,}31\,\text{cm}$, the right value by chance. The neighbouring pairs give 1,31, 1,07, 0,47, 2,34 (5–6 cm), 2,11, −0,85 (8–10 cm), 1,68 and 3,37 cm. Use the same corrected pair as the fi version, e.g. $8{,}0$ and $10{,}0\,\text{cm}$ ($d \approx -0{,}9\,\text{cm}$) or $5{,}0$ and $6{,}0\,\text{cm}$ ($d \approx 2{,}3\,\text{cm}$).

## Polish
- s2 d Periaate: "Hyötysuhde kertoo, kuinka suuri osa lämmöstä muuttuu sähköksi". The fi task text says "lämpönä siirtyvästä energiasta". Write "kuinka suuri osa lämpönä siirtyvästä energiasta muuttuu sähköksi" so the versions agree.
- s3 b: `graph_read` (fitted line) and Hyväksytään myös (two distant data points) should say the same.
- s2 e: the explanation of $w_\text{R}$ ("kuinka monta kertaa enemmän … kuin gammasäteily") is a fair simplification (C).

## Checked
- The hash was a6991f9a6daed916 at the start and at the end. Full review. The change since the last PASS is the same as in fi: the `graph_read` detail (correct) and the Yleisiä virheitä line above.
- A script compared every number of tasks.json and solutions.md, part by part, with the Finnish version. The only difference is an extra "4" in "helium-4-ytimessä" (s4 b), so no number differs. The Finnish numbers I recomputed from the task data with my own formulas, all of s1–s5, and all agree with answers.py.
- I read the whole fi-easy solutions.md. The added explanations are correct: fotoni, ionisoiminen, johtavuusvyö, isotooppi, fissio, nukleoni, verrannollisuus, $w_\text{T}$ and efektiivinen annos. The physics, the conditions (activity constant over a year, equal nucleon masses, $1:6$ at 1 s) and the rounding reasons match fi. No "lämmöksi".
