VERDICT: PASS
CONTENT-HASH: a8031a30849ae43f

## Blocking

## Polish
- inquiry.json koe-1 intro — "*Nopeus: nopea* nopeuttaa katselua". The sim now has two controls named with "nopeus" (*Männän nopeus* and *Nopeus*), and both have an option "nopea". The sentence does say that this one changes only the viewing, so the physics is not wrong. Still, the control's option reads "nopea (3×)", and a student could set the piston speed by mistake. If the label is ever reworded, something like "animaation nopeus" would keep the two apart. This is a lang/ interface matter, not the lesson's.
- My earlier Polish items (kokeile `model` 11–15 J → about 12–16 J and the finite piston speed; check-c2 "keskimääräistä liike-energiaa" for a stone and water; lesson.md:153 "(vakio- tai keskimääräisen)"; lesson.md:124 "nettomääräisesti"; lesson-answers.py does not compute the lesson's other numbers) are unchanged. None is blocking.

## Checked
- Diff: only koe-1's intro changes, "*Animaatio: nopea*" → "*Nopeus: nopea*". It has no numbers or symbols.
- lang/fi.json `sims.fy3-5`: `animaatio` is now "Nopeus" and its options are "hidas (0,5×)", "normaali (1×)", "nopea (3×)". The text names the control and its option as the sim shows them.
- sim.js:105, 152: `advance` runs whole fixed `DT` steps, and the speed factor sets only how many steps run per frame. So "muuttamatta lukemia" is still true: W, Q, ΔU and ΔT do not depend on the animation speed.
- koe-1's setup (walls locked as insulated, only the piston speed varied) and the simState keys are as I passed them.
- Content hash a8031a30849ae43f at the start and at the end.
