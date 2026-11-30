VERDICT: PASS
CONTENT-HASH: 9c23ec6ec989bf25

Science audit, fi-easy (selkeä suomi) `fy9-aallot`: unit.md, inquiry.json, exit-ticket.json, teacher.md, Sovella tasks.json and solutions.md. Judged on `main` at 8b46ee0c. Counts: Critical 0 · Major 0 · Minor 3.

## Blocking
None. Simplifying the language lost no physics. I compared each JSON string with the approved Finnish text (`content/fi/units/fy9-aallot/`). Every number, answer, tolerance, mistake value, point and `correct` flag is the same. The only differences are the list numerals 1–3 in two instructions.

## Polish
1. **Minor (new in fi-easy, B).** `unit.md` Ääni: "Pistemäisen lähteen ääni leviää pallon pinnalle. Etäisyydellä $r$ pallon pinta-ala on $A = 4\pi r^2$, kun ääni ei heijastu." Splitting the Finnish sentence attached the condition to the sphere's area, which is pure geometry. It belongs to $I = P/(4\pi r^2)$. Fix: "Kun ääni ei heijastu eikä vaimene, teho jakautuu tasaisesti pallon pinnalle, jonka ala on $A = 4\pi r^2$. Silloin $I = \tfrac{P}{4\pi r^2}$."
2. **Minor (inherited from Finnish).** `inquiry.json` `jousitus`, Järkevyys: "Kori liikkuu ylös ja alas vähän yli kerran sekunnissa", but $f = 1{,}47\,\text{Hz}$. Fix: "noin puolitoista kertaa sekunnissa".
3. **Minor (inherited; the Finnish has the same words, not flagged there).** `unit.md` Virheet: "Jakso on kahden huipun väli." A reader who takes this literally may pick any two peaks. Fix: "kahden peräkkäisen huipun väli".

## Checked
- One script recomputed all 29 numeric answers of the unit from the task data with my own formulas: inquiry aineisto, jousitus, poiju, juna, konsertti and tarkistus-2, and every calc part of s1–s8. It found 0 mismatches. It also checked the intermediate values the solutions quote: the pendulum fit (k 4,040 s²/m, b 0,055 s², x-intercept −1,35 cm), the read line (k 4,0375 s²/m, g 9,778 m/s², l 0,977 m), the s5 uncertainty (Δt 0,07 s, 15 %, 309–415 m/s), the s4 levels (100 dB and 80 dB, 15 min), the bungee root x 21,59 m and s8 f₁ 12,5 Hz. Every mistake value matches the error it names. The points add up to 120.
- Conditions survive the simplification: small swings, the spring within its limit, sources in phase, the Doppler formulas only when one party moves slower than sound relative to still air, a point source with no reflection or absorption, and no friction for the energy ½kA². The causal chains survive too: the source sets f and the medium sets v, the restoring force against the mass (tarkistus-3), double Doppler, and diffraction against size.
- The glosses added for S2 readers are physically right (solmu, kupu, tasapainoasema, matkaero, diffraktio "taipuminen", nyrkkisääntö). No energy wording breaks the guardrails ("lämmöksi", consumed energy).
- Every multiple-choice item has exactly one correct option. Each distractor is wrong and its feedback is right.

## Scores
- Dim 1, physics and mathematical correctness: 4
- Dim 4, exercise physics: 5
- Dim 6, models and uncertainty: 5
