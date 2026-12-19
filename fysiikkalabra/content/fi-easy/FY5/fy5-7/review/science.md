VERDICT: FAIL
CONTENT-HASH: 8245d9f2e05222ce
## Blocking
- inquiry.json:201–214 (koe-3) — **A**, the student cannot set A. koe-3 locks only `aineisto` and varies `T`, but its intro (205), hint 1 (251), solution and the conclusion's model answer need A set too (A = 8,5 cm, T = 2,20 s, d = 0,13 cm). `templates/inquiry.js:405` never unlocks a key an earlier experiment locked. After koe-2, A stays locked at 2,0 cm; the shot koe-3-390-1 shows "(vakio)". The best d is then 4,12 cm, so hint 1's d < 1 cm and the model values are out of reach. — Fix: make the start unlock every parameter not in `locked` (a shared change to inquiry.js), or give the lesson a working way to free A. Confirm with a koe-3 shot taken after koe-2.
## Polish
- inquiry.json tarkistus-2 Järkevyys — the "0,8 m pendulum" uses a later chapter's formula (the number is right: 0,805 m). Say so or drop it.
- inquiry.json koe-3 — the panel says "Muutetaan: T" only, but the intro tells the student to adjust both.
## Checked
- Koe 1–2 d, N and f; koe-3 optimum 8,5 cm, 2,20 s, unique at tolerance 0,03 s.
- Worked example: 0,60 s, 2,0 cm; degree-mode value 0,18 cm; the reasonableness check is right.
- Siirto 3,80 cm; mistakes 0,0877, −3,80, 8,0 right.
- Tarkistus 2 0,556 Hz and its figure; tarkistus 3: 0,800 s, 1,25 Hz, range 0,378–0,482 m, C ≈ 0.
- Vaihe, Etsi virhe, kertaus, tarkistus 1: exactly one correct option, feedback right.
- Ennuste 2 option figures (T 1,6 / 0,4 s; A 8 / 2 cm against reference 0,8 s, 4 cm).
- kuvaaja, sovitus and ympyrä figures to scale and consistent.
- sim.js: model, d, N = ⌊5/T⌋, f; simState keys; limits stated.
- Definitions match the glossary; fits say "yleensä"; scope inside FY5.
