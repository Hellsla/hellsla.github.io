VERDICT: FAIL
CONTENT-HASH: c08bc3c483d962f9

## Blocking
1. **A, definition** (tasks.json, fy1-k1 g, statement): "Epävarmuusväli on väli, jolle tulos todennäköisesti osuu." The measured result is the centre of the interval, so it is always inside it. What probably lies in the interval is the true value. The sentence mixes up the measured result and the true value, and it is the tool the student is given for this item: overlapping intervals agree because the same true value can lie in both. Fix: "Epävarmuusväli on väli, jolla todellinen arvo todennäköisesti on." The key (option 1) and the solution stay correct.

## Polish
- fy1-k4 a, criterion 1: the result is called a gross error "koska se poikkeaa selvästi muista". Deviation alone makes it only a probable gross error; "todennäköiseksi karkeaksi virheeksi" would match criterion 3 and the model answer.
- fy1-k7 d, Järkevyys: "Tulos on puun tiheyden luokkaa, mikä sopii, koska paperi tehdään puukuiduista" is a weak reason. The density depends on how much air is between the fibres, as the sentences before it say.

## Checked
- Whole packet read: lines 1–350, 351–750, 751–1150, 1151–1580 (last line). `docs/physics-guardrails.md` read in full.
- All numbers recomputed from the task data with my own script; all agree with solutions, rubrics and answers.py: k1 d–j; k2 0,118 cm/min (fit 0,117; 15,0), 110 min; k3 643 s, 2057 m, extremes 1,80 and 2,35 km, 6 % + 7 % against 14 %; k4 1,42 ± 0,03 s, ratio 11,8, pendulum 0,5 m; k5 7,68, range 7,11–8,35; k6 9,7 (fit 9,71), 1 %, 42 km/h, filter data; k7 102 ± 2 µm, largest deviation 0,6 mm, 784 kg/m³.
- Osa 1: exactly one correct option in each item, distractors wrong, reasons right.
- Points: k1 20; k2–k5 15 each; k6–k7 20 each; maximum 70. Rubrics ask only what the tasks give and ask.
- Scope: FY1 only; air resistance stays qualitative. Invented data are marked as examples.
- Figures: judged from the figures.py code (data, lines, read points, labels), not from rendered images.
- Hash the same at the start and the end.
