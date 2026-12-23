VERDICT: PASS
CONTENT-HASH: 806deebb68917c7b

## Blocking
None.

## Polish
1. Barrier figure, lessons/units/fy14-fusion-reactions/figures.py:111: "strong force" is written under the tunnelling line at about r = 3 to 10 fm, outside the well, so it can be read as the range of the strong force. Move it to the well at r < 3 fm as two short lines (e.g. `f.tex(ax.X(0)+6, ax.Y(0.30), r"\text{strong}", ...)` and `r"\text{force}"` below it), or add a leader line into the well; then rerun `units.py figures`.
- lab-vs-sun (inquiry.json:250): the prompt asks for "three or four sentences of your own that answers", the model has seven and there are five criteria. Write "write five or six sentences of your own that answer the opening question".
- The Lab section read just before already answers that comparison, and it also answers check-explain (:387), so neither is real transfer.
- prior bullet 2 (tunnelling) states the idea of prediction 1 in the collapsed box above it.
- coal-equivalent solution (:288): "about 10^7 kg ... three significant figures". Write "about $1.04 \cdot 10^{7}\ \text{kg}$ (ten thousand tonnes)".
- French tips use a different respelling style from the other units (no italics or stressed capitals). "tritium ... *ti* sounds like *sy*" should be confirmed by a French speaker.
- Hero: the reactor reads as a wheel with pegs more than a cut-open machine.
- Theory sections are about 1040 words (guide: about 500), in a lesson that is already very full.

## Checked
This was a full review. Read in full: unit.json, unit.md, inquiry.json, teacher.md, figures.py, fx/reaction.js. Looked at the hero, barrier and pp-chain figures; stepped through all seven reaction steps (text) and the energy-scale chart text. Recomputed: E_n = 14.06, E_alpha = 3.54 MeV, ratio 3.97; coal ratio 1.04e7 and the mistake value; 0.48 MeV at 3 fm; nuclei ratios against air and the Sun's core.

Not checked: Component code of match.js, say.js and order.js (their data was read in each unit).  The 1934 letter and other sources on the web; French pronunciation (dictionary hosts blocked); order and match components' operation; 1280 px layout; feedback mechanics.
