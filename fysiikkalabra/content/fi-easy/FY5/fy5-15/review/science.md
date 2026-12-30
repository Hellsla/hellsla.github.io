VERDICT: PASS
CONTENT-HASH: 216c63cac5f060cb

## Blocking
None.

## Polish
- content/fi-easy/FY5/fy5-15/lesson.md:29 — the photo caption says only "Ulkona painottamaton äänenpainetaso on … suunnilleen sama kuin intensiteettitaso"; the Finnish and English add the free field ("vapaassa äänikentässä"). Not blocking, because "Mitä mittari mittaa" and the summary both state the condition — "Kun ääni etenee ulkona vapaasti, …".
- content/fi-easy/FY5/fy5-15/inquiry.json:347 — a busy street is 70 dB here but 80 dB in the scale figure; both are plausible orders of magnitude, and the Finnish has the same pair — use one value in all three languages if the text is opened again.
- content/fi-easy/FY5/fy5-15/inquiry.json, siirto — a banquet hall without reflections is stated but unlike a real hall (same in Finnish) — an outdoor scene would fit the model better.

## Checked
- Compared with the Finnish lesson: every number in lesson.md, inquiry.json and exit-ticket.json is the same; texts read side by side, and the caption above is the only condition found weakened.
- Own script: experiments 96,0/90,0/84,0/77,9 dB and 90,0/93,0/96,0/100,0 dB; 3,98, 0,995, 0,249, 0,062 mW/m².
- Own script: worked example 3,98·10⁻³ W/m² and 5,00 W; 83,0 and 70,4 dB; siirto 0,969 dB (mistakes 3,0, 1,76); virhe 3,16·10⁻⁶ W/m² (wrong value 8,1 dB); check 2 100; exit 84,8 dB.
- Shortened sentences keep the causes: power over a larger sphere, partly cancelling energy flows in a reverberant room, logarithmic scale.
- Conditions kept: even spreading, no reflection or absorption, independent sources, the in-phase exception.
- Figures: graph points sit at 90,0/84,0/78,0/71,9 dB in pixel coordinates; the cone picture has 1, 4 and 9 cells; bars to scale.
- Simulation read as code: I = NP/(4πr²), L = 10 lg(I/I₀). The latest change adds a pause that stops only the arcs; readings are still computed. The latest test change adds one assertion and removes none.
- Simulation strings are the same as the Finnish ones.
- One right option per choice; distractors and feedback right; each experiment varies one parameter.
- Not done: the simulation was not run in a browser, and no fi-easy screenshots existed.
