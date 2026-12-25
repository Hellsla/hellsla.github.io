VERDICT: FAIL
CONTENT-HASH: 002dbcc1c4198526

## Blocking
- inquiry.json:99 (ennuste-2, feedback of the correct option) — A: "Siitä eteenpäin painojen momentit tuen 2 suhteen kiertävät lankkua yhteen suuntaan" says that both weights turn the plank the same way. They stay opposed: at x_k = 3,6 m the plank's weight gives 196 Nm anticlockwise and the box 235 Nm clockwise. It contradicts the feedback of the first option ("Lankun oma paino … kiertää lankkua toiseen suuntaan") and lesson.md (Yleinen virhekäsitys) — e.g. "Siitä eteenpäin laatikon momentti tuen 2 suhteen on suurempi kuin lankun oman painon momentti. Silloin lankku kaatuu." The Finnish and English versions have the same sentence.

## Polish
- inquiry.json:349 (siirto, Järkevyys) — the arm ratio explains only a factor 1,67, the result is 1,83 times the diver's weight — add that the board's own weight turns it the same way.
- lesson.md:12 — "viivaimeen vaikuttaa … kaksi … voimaa": weight and the table's support also act and cancel — add "pöydän pinnan suunnassa".

## Checked
- Hash the same at start and end; whole lesson, inquiry, exit ticket and simulation code read.
- Script comparison with the Finnish version: no number, unit or figure label differs.
- Recomputed, moments taken about other points: log 196,2 and 392,4 N; board 1079,1 N, N = 1962 N; seesaw 294,3 N; mistakes 1962, 981, 883; 188, 235 N.
- Koe 1: 98,1/98,1, 78,5/117,7, 49,1/147,2 N. Koe 2: N1 = 47,1 N at 3,2 m, 0 at 3,5 m (x_pp = 3,0 m), −15,7 N at 3,6 m.
- Simulation run on the preview page at six settings: simState agrees with these; tipping starts beyond 3,5 m.
- Changed simulation code only keeps the x_pp line when the plank tips; correct place and red dot seen.
- Experiments lock every parameter except the varied one; model limits stated.
- Force diagrams opened (options, lankku, hirsi, virhe): object, forces, directions and proportions right; virhe holds only its intended error; components dashed.
- Tipping figure: b/h = 1,0 and 0,375 against tan 30° = 0,577; conditions stated.
- Exactly one correct option in every choice; other feedback, hints, model answers and exit ticket right.
