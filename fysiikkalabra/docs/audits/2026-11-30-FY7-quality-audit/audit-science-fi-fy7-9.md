VERDICT: PASS
CONTENT-HASH: 4612c17ebdb6e5fc

## Blocking

## Polish
- lesson.md:280 (basalt lava caption) — Minor, A (causality). "Jäähtynyt pinta näyttää harmaalta, koska se säteilee lähes pelkästään infrapunaa." The grey colour is daylight reflected from the crust. Its infrared emission only explains why the crust does not *glow*. Fix: "Jäähtynyt pinta ei hehku, koska se säteilee lähes pelkästään infrapunaa; harmaana se näkyy heijastamansa päivänvalon vuoksi."
- lesson.md:124 (Muuttuvat kentät) — Minor, B. "muuttuva magneettivuo indusoi … Jännite syntyy, koska muuttuva magneettikenttä synnyttää ympärilleen sähkökentän". This holds when the field itself changes. When the flux changes because a wire moves in a static field (e = vBl in the induction chapter), the cause is the magnetic force on the moving charges. Fix: "Kun magneettikenttä itse muuttuu, se synnyttää ympärilleen sähkökentän …".
- inquiry.json siirto solution — Minor. "kolme merkitsevää numeroa kuten lämpötilassa 2430 °C". Under the house rule a trailing zero counts as significant, which would give four. The task's "noin" is what actually justifies three. Fix: "kolme, koska lämpötila on annettu likiarvona noin 2430 °C". The answer itself does not change.

## Checked
- I recomputed with Planck's law in one script; agreement is the exact peak wavelength and an independent radiance value. The peaks are 966/644/483 nm (3000/4500/6000 K), 580/724 nm (5000/4000 K) and 9659 nm (300 K). λ_max·T = 2,898·10⁻³ m·K throughout. The curve figure's heights are 100,0/40,2/13,2 MW/(m²·µm). Its plotted peak pixels (189,8; 82,5), (207,9; 206,6) and (234,7; 262,6) agree with the drawn points. The visible band sits at 380–750 nm.
- The spectrum figure's log scale is right: 750 nm at x = 336,6, 380 nm at 346,2, 10 nm at 397,5 and 0,01 nm at 495. The band limits agree with the table.
- Text numbers: FM 3,0 m; microwave oven 12 cm; 300 K 9,66 µm, skin 9,44 µm, 800 K 3,6 µm, Sun 502 nm. Worked example 5773 K, given as 5,77·10³ K and checked against IAU 5772 K.
- inquiry numbers: kertaus 4,3/7,5·10¹⁴ Hz; virhe 3,22 µm vs 2,47 µm, and the b·T distractor gives 2,61 m with unit m·K²; siirto 1072 nm, mistakes 1193 nm and 1,07; tarkistus-2 1380 K → 1107 °C, mistakes 1380 and 1653; tarkistus-3 ratio 18,9; exit ticket ⅓.
- The visible share at 300 K is about 7·10⁻²² %, so "alle 0,01 %" is true. 2700 K gives 7,0 %.
- The sim computes λ_max from the Planck curve, not from Wien's law, so the constant product is a real finding. It uses exact SI constants. The search range 50 nm–50 µm covers the slider's 200–10 000 K. koe-1 and koe-2 each lock the range and vary only T, and lmax is in simState.
- Every choice item has exactly one correct option, and each distractor's feedback says correctly why it is wrong.
- The classical-radiation claim carries its quantum caveat. Wien's law is limited to black bodies and is stated as approximate for real ones. Kelvin use is stressed throughout. Nothing goes beyond the course: Stefan–Boltzmann appears only qualitatively, and Planck is left to FY8.

## Scores
- Dimension 1 (physics accuracy): 5/5. Every number checks against Planck's law, and the model's limits are stated.
- Dimension 6, physics consistency: 4/5. The theory, the inquiry, the sim, the summary and the exit ticket agree. One photo caption gives the wrong cause.
- Findings: Critical 0, Major 0, Minor 3 (caption causality A; induction mechanism B; sig-fig reason).
