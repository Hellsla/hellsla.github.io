VERDICT: FAIL
CONTENT-HASH: 8a4e6da4539fdb91

Audit (full), round 1, unit fy9-ympyraliike (fi): unit.md, inquiry.json, exit-ticket.json, teacher.md, Sovella tasks.json, solutions.md, answers.py and figures.py. The hash was the same at the start and the end.

## Blocking

- **Major (A): s3 d, a lower limit rounded down.** Target: tasks.json s3 d `units_precision`, and solutions.md s3 d Vastaus. Evidence: "$T_\text{min} \approx 0{,}49\,\text{s}$". The exact value is 0,4937 s. A period of 0,49 s gives $F = 1{,}95/0{,}49^2 \approx 8{,}1\,\text{N} > 8{,}0\,\text{N}$, so the "lyhin sallittu" period breaks the thread. P7 says an "at least" value is rounded up. Fix: write $T_\text{min} \approx 0{,}50\,\text{s}$ ("vähintään"-arvo pyöristetään ylöspäin) in the criterion and the solution. The tolerance of 0,04 already accepts it.
- **Major (A): Puhelin liikenneympyrässä, an upper limit rounded up.** Target: inquiry.json `puhelin` solution Vastaus. Evidence: "$v \approx 28\,\text{km/h}$". The exact value is 27,6 km/h. At 28 km/h the needed coefficient is $v^2/(gr) = 0{,}41 > 0{,}40$, so the phone slides. Fix: "$v \approx 27\,\text{km/h}$ (enintään-arvo pyöristetään alaspäin)". Also change the Järkevyys sentence "ajetaan tavallisesti 20–30 km/h, joten puhelin pysyy matolla juuri ja juuri", because at 30 km/h the phone slides.

## Polish

- **Minor (B):** unit.md, Tasainen ympyräliike, says "$a_\text{n} = v^2/r$ pätee myös hetkellisesti, kun vauhti muuttuu: radan ylimmässä ja alimmassa kohdassa tangentin suuntaista voimaa ei ole". This reads as if the formula held only at the top and bottom. Fix: "pätee joka hetki myös silloin, kun vauhti muuttuu; pystysuoran ympyräradan ylimmässä ja alimmassa kohdassa tangentin suuntaista voimaa ei ole, joten kokonaisvoima osoittaa keskipisteeseen."
- **Minor:** unit.md, Gravitaatio, gives $g$ as "($\text{N/kg}$ eli $\text{m/s}^2$)". The house rule is that $g$ is always given in m/s². Fix: drop "N/kg eli".
- **Minor:** solutions.md s3 Hyväksytään myös accepts a fitted mass of "0,197–0,198 kg". A fit through the origin, which the model justifies, gives $k = 1{,}969\,\text{N·s}^2$ and $m = 0{,}1995\,\text{kg}$. Fix: widen the range to 0,197–0,200 kg, or add "myös origon kautta pakotettu sovitus".
- **Minor (consistency):** teacher.md says the mistake in question 5 ("puolet pienempi") is revisited in *Tiedesatelliitin kiertoaika*. That task's mistakes are about $r = R+h$ and units, not $1/r^2$. Fix: point to s2 b or the exit ticket's second question instead.

## Checked

- One script (scratchpad `recompute_yl.py`) recomputed every number from the task text with my own model and printed it beside answers.py. Everything agrees: geo $r = 42\,158\,\text{km}$, 3,07 km/s, 6,6 R; lt-2 75 %; lt-6 88,5 %; virhe 9,64/11,5 Nm; GPS 11,97 h (12,0 h from the read values, 7 % relative tolerance); poljin 72,4/50,7; lapio 142,8/113,4/88,8; puhelin 27,6/39,1; tiedesatelliitti 98,43/3,007 min; kottikärry 235,4/2299; exit ticket 2,5 m/s and 1/9. In the tasks: s1 444,6 N, 45,3 kg, 5,39 kN, 11,1 cm, 32,4 kg; s2 7,438 km/s, 101,4 min, 31,5 kN, 78,3 %, 25,4°, 2826 km, slant distance 39 600 km; s3 fit $k = 1{,}950$, $b = 0{,}034$, 0,1976 kg, 0,4937 s; s4 8,69 m/s², 21,0 s; s5 114,3 g, 26 %; s6 22,76 m/s, 3696 N (6,28), 11,21 m/s, 164,8 N, difference 6,0 mg; s7 7707 m/s, 8,773 m/s², 83,9 kW, θ 70,2°, shadow 39 %; s8 75 m, 3,6 kN, 19,18 m/s, 61 %; s9 382,6 N, 331,7 N at 2,54°, 29,08 kg, 270,5 N (−29 %). The points add up to 142.
- I checked the NASA source live. It says "370–460 km" and "735,000 kW-hours … per year", so s7 invents no data. Every other data set is labelled as invented.
- Force diagrams: in kaarre, tilanteet (lengths in proportion, N₂ ≈ 2N₁, N₁+N₂ ≈ G), geo (to scale within 3 %, rotation consistent) and every FBD criterion, no centrifugal force appears and no velocity is drawn as a force. Every choice question has exactly one correct option, and every feedback is right. s4 c handles the Coriolis offset correctly.
- The scope is FY5 plus FY4 energy in s6 and FY6 power in s7.

## Scores

| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 3 | All physics and every number reproduce exactly. Two limit values are rounded the unsafe way, and there is one unstated condition. |
| 6 Experimental reasoning (physics: models, uncertainty) | 4 | The s3 linearisation, extrapolation and uncertainty are sound, and the s5 systematic error is diagnosed correctly. The origin-fit alternative is missing. |
