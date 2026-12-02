VERDICT: PASS
CONTENT-HASH: d11e7f6ed13cfbb1

## Blocking
None.

## Polish
- inquiry.json `koe-3`, hint 1: "Jos se on yli $1\,\text{cm}$, käyrä ei vielä kulje pisteiden keskeltä." One slider step from the best fit (A = 8,5 cm, T = 2,15 s or 2,25 s) gives d = 0,89 cm or 0,84 cm. That is under 1 cm but clearly not the best fit (the best is 0,13 cm). A student could stop one step off and answer 2,15 s, which is outside the ±0,03 tolerance. Suggest a threshold of about 0,5 cm, or "selvästi yli pisteiden virheen 0,25 cm".
- inquiry.json `tarkistus-2` solution, Järkevyys: "Noin 0,8 m:n mittainen heiluri heilahtaa tällä tahdilla" is right (L = g(T/2π)² = 0,805 m). But the pendulum law comes later in the course, so the student cannot check this here. It is a C-level remark, not an error.
- Not a science matter, noted only: sim.js has literal interface strings ('Käynnistä', 'Tauko', 'Aineisto', 'Nopeus', the speed options and the readout words). The house rule puts these in lang/fi.json.

## Checked
- Definitions (jaksollinen liike, värähtelyliike, tasapainoasema, poikkeama with sign, A as equilibrium to extreme, T as same place and same direction, f = 1/T, Hz). They agree with the glossary and are the same in the theory, Tiivistelmä, Yleinen virhekäsitys, options and exit ticket.
- The model x = A sin(2πt/T) and its stated conditions (timing starts at the upward equilibrium crossing, no damping, small swings for a pendulum, radians). The circle-projection derivation and its figure. The GA Pro A sin(Bt + C) + D reading (B = 2π/T, C as phase, D as equilibrium reading).
- One script recomputed every number from the task data:
  - worked example: T = 0,60 s, argument 2,618 rad, x = 2,0 cm, 0,183 cm in degree mode;
  - siirto: 3,804 cm, with the mistakes 0,0877 cm and −3,804 cm;
  - virhe: 0,90 s and 1,11 Hz;
  - tarkistus-1: 0,80 m and 3,0 s;
  - tarkistus-2: 0,556 Hz, with the mistakes 1,8, 1,11 and 0,185;
  - tarkistus-3: T = 0,800 s, f = 1,25 Hz, range 0,378–0,482 m;
  - exit ticket: 2,0 Hz;
  - kertaus: 2,0 1/s.
  All of them agree.
- Simulation: I regenerated the Park–Miller data independently.
  - Load d = 3,92 cm, matching the 1280 px capture.
  - koe-1: d = 1,85 / 0,13 / 3,70 cm (A = 3 / 6 / 12 cm).
  - koe-2: N = 6 / 3, f = 1,25 / 0,625 Hz.
  - koe-3: the grid best is A = 8,5 cm, T = 2,20 s, d = 0,127 cm. The largest noise is 0,2499 cm, so the stated limit of 0,25 cm holds.
  - Prediction feedback and the conclusion's model answer quote these values, and call them model values.
- Experiments: the initial conditions and locks isolate the varied parameter. simState gives d, N, f and A.
- Every prediction and check has exactly one correct option, and each distractor's feedback is right.
- Figures (time graph T = 0,8 s, A = 4 cm; fitting figure 3T = 3,6 s, A ≈ 3 cm; tarkistus graph T = 1,8 s; reference circle) agree with the text.
- No content beyond FY5 scope (no ω).
