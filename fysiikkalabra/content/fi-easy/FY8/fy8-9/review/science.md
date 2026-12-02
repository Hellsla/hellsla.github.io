VERDICT: PASS
CONTENT-HASH: b40e06676a7685e1

## Blocking

## Polish
- content/fi-easy/FY8/fy8-9/lesson.md:61 — "Pulssimäärä on verrannollinen aktiivisuuteen." Right after that, the text says the background is added to the count, so strictly only the net count (count minus background, with the meter in a fixed place) is proportional. The photo caption above already states this. — Write "Taustasäteilyn vähentämisen jälkeen pulssimäärä on verrannollinen aktiivisuuteen, kun mittari pysyy samassa paikassa", or move the background sentence before the proportionality sentence.
- content/fi-easy/FY8/fy8-9/inquiry.json:112 (sim `calc`) — "jokainen ydin hajoaa missä tahansa lyhyessä aikavälissä $\Delta t$ todennäköisyydellä $\lambda \Delta t$". This holds only for a nucleus that has not yet decayed when the interval starts, and that condition is the point of the chapter (memorylessness). — Add "jos se ei ole vielä hajonnut".
- content/fi-easy/FY8/fy8-9/inquiry.json, tarkistus-3 model — "aktiivisuus on pudonnut nollaan". After about 1460 half-lives, "käytännössä nollaan" is the exact claim. — Add "käytännössä".

## Checked
- The sim's RNG run in node (the same code as sim.js) gives koe 1: 1600/792/399/208; koe 2: 7, 12, 13, 7, 10; koe 3: 792, 800, 783, 815, 805. The Python port in lesson-answers.py gives the same, and so do every prediction feedback, the conclusion's model answer and sim-spec (fractions 0,35–0,65 and 0,489–0,509).
- sim.js: τ = −(T½/ln 2)·ln u is the exponential (memoryless) model. N counts τ > t; simState has N and frac; the experiments' initial and locked values (N0, T, t, sarja) map to adapter inputs, and each experiment isolates its varied parameter. The model box states its limits: an imaginary short-lived isotope, a stable daughter, no background or meter.
- Pa-234m fit, my own least squares on the 21 table points: C = 0,010127 1/s, T½ = 68,45 s → 68,4 s. The mistakes are confirmed: 1/C = 98,7 s, fit without B 71,8 s, C 0,0101, literature 69,5 s; difference −1,6 %. The tolerance excludes 69,5.
- Ba-137m fit: C = 0,004564 1/s, T½ = 151,9 s ≈ 152 s, B = 4,77. The figure's 16 points match the data (249 … 10); a window-integrated count does not change C.
- Worked example: (1/2)^(20,0/8,02) = 0,17754, A = 97,6 MBq; the 2 T½ / 3 T½ bounds are correct. All seven stages are present, solved in symbols first.
- Tc-99m λ = 3,20·10⁻⁵ 1/s (32 per million per second); hook 740 → 370 → 185 MBq. Etsi virhe: 4,33·10¹⁰ vs 6,24·10¹⁰ nuclei, 31 % too small; exactly one option is correct.
- tarkistus-3: T½ ratio ≈ 43 900, ≈ 1459 Tc half-lives in a year, Cs 97,7 % left. tarkistus-1: 32 d ≈ 3,99 T½; the 1/2 option is the only correct one.
- Figures: the kuvaaja figure is to scale (0,500 / 0,251 / 0,126 at 1–3 T½); in the aktiivisuus figure (720 kBq, T½ = 5,0 h, 1 h × 50 kBq grid) 360 kBq falls at 5 h. Mistake values 10 h and 360 are as stated.
- Half-life table against NuDat (the I-131 8,02 vs 8,03 d note is honest); all formulas are inside FY8 scope (the decay law, A = λN, λ = ln 2/T½, exponential fit).
- Exit ticket (1/8) and the B-term explanation agree with the theory and the sovitus mistake feedback.
