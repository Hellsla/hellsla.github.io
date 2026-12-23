VERDICT: PASS
CONTENT-HASH: e551d4b230f0c407

## Blocking

## Polish
- lesson.md:159 and :197 — pascal and cubic metre are called "perusyksiköt", but they are SI derived units, and "vaatii" disagrees with the theory (kPa and litres also work together). The unit conversions themselves are right — write "SI-yksiköt" and "Sijoitetaan SI-yksiköissä", as in inquiry.json's laske-r.
- inquiry.json:268 (exp-2 solution, Periaate) — a doubling between two temperatures does not alone show p ∝ T — say "kuten laki p ∝ T ennustaa".
- lesson.md:59 — at low temperature the attraction matters also because the particles are slow, not only because they are close — add "Matalassa lämpötilassa hiukkaset liikkuvat myös hitaasti".
- lesson.md:53 — "keskimääräiseen liike-energiaan" means the motion from place to place (guardrail wording) — add "etenemisliikkeen".
- lesson.md, figure helium-ilma — some helium arrows end at another particle and can look like paths between particles — end them in empty space.

## Checked
- One script with my own formulas: m/M 0,2075 / 0,2064 / 0,2076 / 0,2068 mol, mean 0,2071; R 8,32 (mean) and 8,302 (helium); mistakes 121,7, 4,82 and 3,32. All agree.
- Worked example 0,2073 mol, 0,83 g, air 6,0 g, 24,1 l/mol. Siirto 91 200 mol, 2645 kg (mistake 9869). Virhe 1,22 and 0,083 mol. Check-c2 1,068. Check-2 3,0 (2,25; 1,69). Kertaus 150 kPa. Exit ticket 0,601 mol. All agree.
- Sim model: impulse 2m|v⊥| per perimeter gives NkT/A in 2D; speeds scale as √T; the volume change is isothermal, and the model box says so.
- Sim run in Node with a stubbed p5, 13 states, 40 averages of 2 s each: mean measured/predicted 0,998–1,000. Scatter at N = 20 is 6 % (SD), consistent with "noin ±10 %".
- The taulukko values (1,05; 2,00; 3,91; 0,98; 5,11) are reproduced exactly at 20 s; the last column is right.
- Exp-1 and exp-2: T and V locked, N varies, measured keys present once settled; at 600 K, N = 50 gives 1,01.
- Every choice item has exactly one correct option, and the feedback names the right mechanism.
- Figures viewed: mass bars 4 : 29 : 44, speed ratio √(29/4) = 2,7, and 2N, 2T and V/2 each give 2p.
- Conditions and scope: absolute pressure, kelvins, closed gas amount and the ideal gas limits are stated; no later-course physics.
- Weighing data is labelled invented and sim data as model values; significant figures follow the limiting datum.
