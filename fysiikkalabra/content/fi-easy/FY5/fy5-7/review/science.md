VERDICT: PASS
CONTENT-HASH: 8245d9f2e05222ce
## Blocking
## Polish
- inquiry.json tarkistus-2 Järkevyys — the "0,8 m pendulum" uses a later chapter's formula (the number is right: 0,805 m). Say so or drop it.
- inquiry.json koe-3 — the panel says "Muutetaan: T" only, but the intro tells the student to adjust both A and T (both sliders are now free). Name both, or say A is fitted too.
- review/shots/fy5-7-exp-koe-3-390-1.png — taken before the inquiry.js fix, it still shows A "(vakio)"; recapture so the review evidence matches the page.
## Checked
- Round-1 blocker resolved: templates/inquiry.js:405 now sets every adapter parameter's lock from the koe's own `locked` list. Driven in Playwright on the rebuilt preview (390 px): after starting koe-1, koe-2, koe-3 in order, koe-3 has aineisto locked, A and T free.
- koe-3 at A = 8,5 cm, T = 2,20 s: simState d = 0,127 cm (hint and model answer 0,13 cm), N = 2, f = 0,455 Hz; dataA 8,5, dataT 2,2.
- koe-1 start locks aineisto and T, frees A; koe-2 locks aineisto and A, frees T: each isolates its varied parameter.
- Koe 1–2 d, N and f; koe-3 optimum 8,5 cm, 2,20 s, unique at tolerance 0,03 s.
- Worked example: 0,60 s, 2,0 cm; degree-mode value 0,18 cm; reasonableness check right.
- Siirto 3,80 cm; mistakes 0,0877, −3,80, 8,0 right.
- Tarkistus 2 0,556 Hz and its figure; tarkistus 3: 0,800 s, 1,25 Hz, range 0,378–0,482 m, C ≈ 0.
- Vaihe, Etsi virhe, kertaus, tarkistus 1, Ennuste 2 option figures: exactly one correct option, feedback right.
- kuvaaja, sovitus and ympyrä figures to scale; sim.js model, d, N = ⌊5/T⌋, f, simState keys and stated limits.
- Definitions match the glossary; fits say "yleensä"; scope inside FY5.
