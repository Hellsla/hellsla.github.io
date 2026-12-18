VERDICT: PASS
CONTENT-HASH: d2479cdbe674ad19

## Blocking

## Polish
- inquiry.json `data` text — "Pallo ja lattia muodostavat eristetyn systeemin", while check-3's model answer (rightly) uses ball, floor and air; the air also takes energy (drag, sound). Fix: "Pallo, lattia ja ilma muodostavat eristetyn systeemin" so the two say the same (C-level, not blocking).
- inquiry.json `virhe`, correct option's feedback — "Lämpöenergia on yhtä suuri kuin auton alkuperäinen liike-energia". Fix: "Lämpöenergian kasvu on yhtä suuri kuin …" (the system had thermal energy before the braking too).
- lesson.md:118 (hydropower caption) — "potentiaalienergia muuttuu turbiinissa liike-energiaksi": the water's potential energy becomes kinetic energy on its way down, and the turbine turns the water's energy into its own rotation. Fix: "veden potentiaalienergia muuttuu liike-energiaksi, turbiini pyörii ja generaattori tuottaa sähköenergiaa".
- glossary `lämpöenergia` ("hiukkasten satunnaiseen liikkeeseen") vs lesson.md:125 ("liikkeeseen ja niiden välisiin vuorovaikutuksiin"): the lesson's wording is the better one. Align the glossary when it is next edited.

## Checked
- I recomputed the simulation with my own midpoint integrator (tangential equation dv/dt = −g sin θ − μg·sgn v, step 0,1 ms), independent of sim.js and lesson-answers.py. Exp-1 at t = 1, 2, 3 s: E_p/E_k = 63/918, 862/119, 424/557 J. Exp-2 at t = 8 and 16 s: mechanical 469 and 143 J, thermal 512 and 838 J. The total is 981 J = m·g·h₀ throughout. This matches the model answer, the feedback and lesson-answers.py to the joule.
- sim.js equation of motion for a bead on y = (A/2)x² with constant friction μmg: I derived it from energy and it is correct. The thermal energy is the friction work along the path, and the stuck/turning rule is sound. The largest-remainder rounding makes the parts add up to the total. simState gives Ep, Ek, Eth, Ekok. The experiments lock kitka and h₀ and vary only t.
- The model's limits are stated in the model box: constant friction per metre, no air resistance, values are model values.
- Inquiry numbers: data 0,29 J; siirto 335 kJ; check-2 2380 J (2,4·10³ J lies inside the 2 % tolerance); example 120 J; exit ticket 3,8 kJ. Every mistake value and hint is consistent.
- Every choice item has exactly one correct option, and every distractor's feedback is physically right (pred-1, pred-2, exp-1, exp-2, kertaus, virhe, check-1, check-kitka).
- Figure *sailyminen* is to scale, as it claims: 0,16 px/J. The bars are 800, 300+450+50 and 700+100 J, and the middle skater sits at about 0,39 of the rim height, which matches 300 J.
- The worked example is solved symbolically first. The kJ→J conversion is right, the rounding reason holds and the reasonableness check works (120/840 is about 1/7).
- Heat and thermal energy follow the guardrails: net transfer from warmer to colder; friction creates no energy; FY2 keeps "lämpöenergia".
- Scope: no E_k or E_p expressions and no W = Fs, Q = cmΔT or first law. The formula section is named after its law.
- Hash was d2479cdbe674ad19 at the start and at the end.
