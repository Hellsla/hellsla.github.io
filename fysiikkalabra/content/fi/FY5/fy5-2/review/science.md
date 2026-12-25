VERDICT: PASS
CONTENT-HASH: e7d8a0d608f7edfc

## Blocking

None.

## Polish
- inquiry.json:349 (siirto, Järkevyys) — "lähes kaksi kertaa hyppääjän paino, koska hyppääjän varsi on yli puolitoistakertainen" explains only a factor 1,67; the actual 1,83 also needs the board's weight moment (147 Nm) — add "ja lisäksi laudan oma paino kiertää lautaa samaan suuntaan".
- lesson.md:12 — "viivaimeen vaikuttaa … kaksi … voimaa": weight and the table's support force also act and cancel; only the aria-label says that the ruler lies on a table seen from above — add "pöydän pinnan suunnassa".
- figures.py:459 (opt-equal, opt-moved, opt-far, opt-both) — the arrow of G starts at the plank's lower face, not at the marked centre of mass, although the lesson teaches that weight starts from the centre of mass — start it at y = 115.

## Checked
- Recomputed separately: worked example 588,6 / 392,4 / 196,2 N; diving board 1079,1 N and N = 1962 N; seesaw 294,3 N; all agree.
- Mistake values: 1962, 981, 883; 188, 235; each matches its described error. Kertaus 40 Nm and 62,5 Nm.
- Koe 1: 98,1/98,1, 78,5/117,7 and 49,1/147,2 N. Koe 2: N1 = 47,1 N at 3,2 m, 0 at 3,5 m (x_pp 3,00 m), negative at 3,6 m; feedback and model answer agree.
- Simulation formula swept over every slider setting and box mass: tipping agrees with x_pp outside the supports, the dot's colour agrees, rounded moments differ from zero by at most 1 Nm as stated.
- Simulation run in the browser at five settings: simState, readout, force diagram, limit and tipping over both supports correct.
- Experiments lock every parameter except the varied one; the measured keys exist in simState.
- Choice items: exactly one correct option each, wrong options really wrong, feedback right.
- Force diagrams (lankku, hirsi, virhe, lauta-voimat, keinu-voimat): object, forces, directions and lengths right; virhe holds only its intended error; components dashed and not double-counted.
- Tipping figure to scale: b/h = 1,0 and 0,375 against tan 30° = 0,577; sliding excluded by stated friction.
- Definitions, conditions (rest, other forces, any moment point), summary, exit ticket and scope consistent; no rotational dynamics.
