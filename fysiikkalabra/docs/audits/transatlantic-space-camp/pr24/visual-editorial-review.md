# Visual and editorial review, round 2: TSC lesson 2 "Living Beyond Earth", first half

Opened (1280 px): s-fig-heat, s-activities, s-needs, s-certainty, s-further, s-compare, s-vocabulary, s-language, s-discuss, s-fig-pressure. Opened (360 px): s-fig-heat, s-needs. Not reopened: s-worlds, s-fig-weight (unchanged since round 1).

## Round 1 findings
- Major (heat figure, colour alone and double meaning of orange): RESOLVED. The figure has LaTeX labels hot/cold on conduction and radiation, rises/sinks on convection. The air arrows are now grey and orange is used only for heat flow. Titles are clearly larger, readable at 360 px.
- Minor 1 (× in powers of ten): resolved, `\cdot` everywhere.
- Minor 2 (unit chain): resolved, 101 000 Pa shown in the substitution.
- Minor 3 ([fraction / percentage]): resolved.
- Minor 4 (radiation wording): resolved.
- Minor 5 (temperature cell breaking before the unit): NOT resolved. At 1280 px the Moon cell still wraps as "equator: -178 °C to / 117 °C" and the unit splits from its number only by luck. See Minor 1 below. The button on/off cue is consciously left (shared site.css); the pressed and unpressed buttons look identical in the 1280 px capture, so a shared-CSS follow-up is still worth queuing.

## Major
None.

## Minor
1. compare, Moon temperature cell: "equator: $-178\,{}^\circ\text{C}$ to $117\,{}^\circ\text{C}$" wraps mid-range at 1280 px and on phones. Fix: write "to" inside a non-breaking pair or use a line break on purpose: "equator:" then "$-178\,{}^\circ\text{C}$ to $117\,{}^\circ\text{C}$".
2. activities, item 1: the line breaks after the opening bracket, leaving "(" at the line end and "8 min)." on the next line. Fix: put the time first or move the bracket into the math group, for example "... compare worlds, $8\,\text{min}$." (use one pattern for all four items).
3. activities, item 4: straight quotes around "Choose a question". Use the heading name without quotes or typographic quotes, and consider "the last box on this page".
4. fig-heat 360 px: the labels hot/cold/rises/sinks are small (about 11 px) next to the larger titles. Raise them one step if room allows; the meaning is carried, so this is polish only.
5. further, two aligned blocks: the Earth and Mars chains are centred separately, so the equals signs sit at different x positions in the two boxes. Acceptable; a single aligned block would be tidier.

## Checked and fine
- needs: six cards, units LaTeX, lead explains "most items"; 360 px single column fine; the 4+2 grid at 1280 px leaves empty space beside the last two cards but is not a defect.
- certainty and vocabulary: nine words, no overlap with the concepts list, hyphenation "atmosphe-re" is slightly early but at a syllable.
- Concepts, discuss and language: plain, consistent English, one writing task, instructions clear; "Choose a question" matches activity 4.
- Fig. 3 caption and figure agree.

VERDICT: PASS
