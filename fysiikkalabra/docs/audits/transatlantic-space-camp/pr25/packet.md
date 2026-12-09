# Review packet: Lesson 2, work half (PR 2.5a)
You review the SECOND HALF of the page `transatlantic-lesson-2.html` (blocks from `work-activities` to `answers-link`) and the model answers (drafted in this packet; they will sit behind closed boxes in the page later). The first half passed review in PR 2.4 (`docs/audits/transatlantic-space-camp/pr24/`); do not re-review it except where this half contradicts it.
Course: ENA/FY Transatlantic Space Camp, students 16-19, English only, 75-minute lesson: input 20 / work 40 / wrap-up 15 minutes. Blueprint: lesson 2 = three-material insulation test with temperature readings and a graph, a habitat concept with a one-line justification, a Mission Log wrap-up, warm (never boiling) water. Safety approved by the teacher as warm water and sensors under ordinary classroom rules. No student data is collected; nothing on the page saves or sends writing. Model answers are not on the public page yet (no closed-box block exists); they are reviewed here as a draft. Notation: numbers with units are LaTeX, decimal point in English text; vectors not used. The thermal-insulation simulation is NOT in this PR (it needs a shared block; spec in `sim-spec-thermal-insulation.md`).
What to check: science (the formula, the numbers of every exercise and model answer, safety statement, the claim about the experiment, the vacuum-flask answer); pedagogy (can a 16-19-year-old do the 40-minute work part, is the workload realistic, fair-test logic, prediction before data, model answers complete in the order given/principle/symbols/units/substitution/answer/check); visual and editorial (screenshots in this folder: `lesson-2-360.png`, `lesson-2-1280.png`, `answers-*.png`, `s-*.png`; Figure 5 `jaksot/transatlantic/kuvat/cooling-curves.svg`).
Report format: verdict PASS or FAIL, findings as Major / Minor with the block id, and one line of evidence each.


ROUND 2: the round-1 reports are in this folder (`*-round1.md`). Check that each finding was fixed and that no new problem was introduced.

---
# PAGE transatlantic-lesson-2.html (work half)

## [lista] work-activities: Today's activities, part 2: work
_Work · $40\,\text{min}$. Your task for this part: find out which of three materials keeps warm water warm for longest, and use the result in a habitat concept._

1. Predict which material keeps water warm best, and write down why. Time: $3\,\text{min}$.
2. Read the safety rules, set up four cups and take the first reading. Time: $7\,\text{min}$.
3. Take a reading every $2\,\text{min}$ for $20\,\text{min}$. Between readings, start your habitat sketch. Time: $20\,\text{min}$.
4. Draw the graph, answer the two reading questions and write your claim. Time: $10\,\text{min}$.

## [teksti] predict: Predict first
A habitat on the Moon has to keep heat in during a night that lasts about two weeks. Today you test three materials on a small scale: wool felt, bubble wrap and aluminium foil. You wrap each around a cup of warm water. A fourth cup stays bare, so that you can see what the wrapping changes.

Before you measure, write one sentence in your notebook: “I predict that [material] keeps the water warmest, because [reason].” Your prediction can be wrong. A wrong prediction that you can explain after the test is good science.


## [lista] fair: A fair test
_A fair test means that only one thing differs between the cups, so that any difference in the results is caused by it._

1. Change one thing only: the material around the cup.
2. Keep everything else the same in all four cups: the same kind of cup with a lid, the same amount of water ($200\,\text{mL}$), the same starting temperature (about $45\,{}^\circ\text{C}$), one layer of material, the same table in the same room.
3. Take every reading at the same times. The time is the same for all cups, so you can compare them directly.
4. One thing you cannot keep equal: the layers have different thicknesses, because foil is thinner than felt. Measure each layer in $\text{mm}$ and note it. So the test compares wrappings, material and thickness together.

## [lista] equipment: What you need
1. four identical cups with lids (paper or plastic, with a small hole in the lid for the probe);
2. one thermometer or temperature sensor with a display for each cup. If you have fewer, move them in the same order each time and put the lid back at once;
3. wool felt, bubble wrap and aluminium foil, enough to wrap one cup each;
4. tape, a measuring jug, a timer and a tray;
5. paper towels, to wipe up spills at once.

## [lista] safety: Safety first
_Read this before you pour anything._

1. Use warm water only. Fill from the hot tap or from the container your teacher gives you, and check the temperature with the thermometer. If it is above $50\,{}^\circ\text{C}$, add cold water. Never use boiling water, and no kettle comes to the table.
2. Keep the cups on a tray and keep the lids on. Wipe up spills at once so that nobody slips.
3. Keep cables and sensor boxes away from the water. Do not drink the water or put a probe near your mouth.
4. Wash your hands when you finish, and follow the safety rules of your school. If you are not sure, ask your teacher before you start.

## [lista] procedure: The experiment, step by step
_Copy the table below into your notebook before you start._

1. Wrap one cup in felt, one in bubble wrap and one in foil. Use one layer and tape it so that it covers the sides. Leave the fourth cup bare.
2. Pour water from the same jug, $200\,\text{mL}$ into each cup, so that the starting temperatures are as equal as possible. Put the lids on and the probes through the holes.
3. Start the timer. Read the temperature of each cup and write it in your table. This is $t=0\,\text{min}$, and these are your real starting temperatures.
4. Read every cup again every $2\,\text{min}$ until $t=20\,\text{min}$. Always read the cups in the same order and do not move the wrappings.
5. Write down the room temperature at the start and at the end.
6. Pour out the water, dry the cups and put the materials back.

## [taulukko] readings: Table of readings
_Write each temperature in $^\circ\text{C}$, with one decimal if your thermometer shows one._

Time (min) | Bare cup | Felt | Bubble wrap | Foil
$0\,\text{min}$ |  |  |  | 
$2\,\text{min}$ |  |  |  | 
$4\,\text{min}$ |  |  |  | 
$6\,\text{min}$ |  |  |  | 
$8\,\text{min}$ |  |  |  | 
$10\,\text{min}$ |  |  |  | 
$12\,\text{min}$ |  |  |  | 
$14\,\text{min}$ |  |  |  | 
$16\,\text{min}$ |  |  |  | 
$18\,\text{min}$ |  |  |  | 
$20\,\text{min}$ |  |  |  | 

## [teksti] graph: Make your graph
Draw one graph with all four cooling curves. Put time $t$ in minutes on the horizontal axis and temperature $T$ in ${}^\circ\text{C}$ on the vertical axis. Mark each point and join the points of one cup. Draw each cup with its own colour and its own dashes or marker, and write the name of the material at the end of its curve.

Figure 5 shows how a graph like this looks, with example values for two cups. The steeper a curve is, the faster the water cools. The curves bend because the water cools more slowly when it is closer to the temperature of the room.


## [kuva] fig-cooling: 
alt: Graph of temperature in degrees Celsius against time in minutes from 0 to 20. The bare cup, a solid line with round markers, falls from 45 to 31.5. The wrapped cup, a dashed line with square markers, falls from 45 to 37.2 and stays above the bare cup. Both curves bend and become flatter.
caption: Figure 5. Example cooling curves of a bare cup and a wrapped cup of warm water (practice values for every $5\,\text{min}$, not your results).

## [lista] read: Read your graph
_Use the numbers from your own readings._

1. Which cup is warmest at $t=20\,\text{min}$, and which is coolest?
2. Which wrapping changed the result most compared with the bare cup? Give the difference in $\text{K}$.

## [teksti] claim: Write your claim
Write two or three sentences. Start with the claim, then the evidence from your graph, then a possible reason. A frame: “[Wrapping] kept the water warmer than [other] because [reason]. After $20\,\text{min}$ it was [number and unit] warmer than the bare cup. This supports (or does not support) my prediction.”

Your result may differ from other groups, and from your prediction, and that is allowed. If something surprises you, say what else could explain it, for example the thickness of the layer. Report what you measured.


## [lista] errors: Go further (optional): sources of error
_If you have time, choose the two that you think affected your results most, and say in what direction. A repeat of the test would tell you how large the error is._

1. The probe was moved, or the lid was open for a moment, so that heat escaped.
2. The starting temperatures were not exactly the same.
3. The wrapping was thicker or looser on one cup.
4. The thermometer shows only whole degrees, or it was read at a slightly different time.

## [teksti] challenge: Engineering challenge: design a habitat concept
A team of four will live in a small base for one lunar night, about $14\,\text{days}$ of darkness, at the equator of the Moon. You design a concept for the base. You do not calculate anything yet: you sketch the idea and say why it works.

Draw a sketch in your notebook. It needs a shape, at least five labels and a short justification. You can start while the cups cool. Use the three needs from the first half of the lesson: air pressure, a safe temperature and protection from radiation.


## [taulukko] challenge-criteria: What a good concept shows
Your sketch shows | Why it matters | For example
How it keeps its pressure | The air inside pushes outwards on every wall (Figure 3). | A round or arched shape that carries the force evenly.
How it keeps its temperature | Heat must stay in during the night. | A thick layer of the best wrapping in your experiment.
How it protects from radiation | There is no air to stop it on the Moon. | A layer of regolith, the loose soil, over the roof, or sleeping rooms in the middle of the base.
One decision justified by data | The reason is evidence, not opinion. | “We used felt because after $20\,\text{min}$ it was $\ldots\,\text{K}$ warmer than the bare cup.”

## [lista] challenge-steps: How to do it
_The challenge is written for the Moon. On Mars the nights are much shorter, about half of a Mars day, so the insulation matters in a different way._

1. Choose the Moon or Mars. Write the value of gravity, air pressure and temperature that your base must handle (table at the start of the page).
2. Sketch the base from the side. Label the walls, the insulation, the entrance, the place where the crew sleeps and one more part of your choice.
3. Write one sentence that justifies your biggest design decision: “We chose [choice] because [reason]. This means [result].”

## [lista] wrapup: Wrap-up · $15\,\text{min}$: Mission Log entry
_Write your entry in your notebook. Keep your graph and sketch with it: they can be used in your Mission Project or your magazine article. Nothing on this page saves or sends what you write. If there is time, show your sketch to a partner and ask one question about their design._

1. What did we test, and what did the graph show? Two sentences, with numbers and units.
2. Which part of my habitat concept depends on the experiment, and why? One sentence with “because”.
3. What would I change in the test, or what question do I still have? One sentence.

## [lista] exit: Check yourself
_Answer in your notebook in one sentence each, then check your answers with your teacher ($5\,\text{min}$)._

1. A habitat wall keeps its material and its area, and its thickness is doubled. By what factor does the heat power through it change?
2. Name the way heat moves between the surface of the Moon and empty space. Give one way a habitat can reduce it.
3. Why does the experiment have a bare cup?

## [taulukko] ex-data: Example data for exercise 3
Time (min) | Bare cup ($^\circ\text{C}$) | Wrapped cup ($^\circ\text{C}$)
$0$ | $45.0$ | $45.0$
$5$ | $40.5$ | $42.5$
$10$ | $37.0$ | $40.5$
$15$ | $34.0$ | $38.7$
$20$ | $31.5$ | $37.2$
note: These are the values of Figure 5. Room temperature $21\,{}^\circ\text{C}$.

## [lista] exercises: Exercises
_Write your work in your notebook, symbols first and then numbers with units. Check your answers with your teacher._

1. Level 1. A wall of foam has area $A=2.0\,\text{m}^2$, thickness $d=0.10\,\text{m}$ and thermal conductivity $k=0.040\,\text{W}/(\text{m}\cdot\text{K})$. The inside is $40\,\text{K}$ warmer than the outside. How large is the heat power through the wall?
2. Level 2. The same wall must let through at most $10\,\text{W}$ with the same temperature difference. How thick must the foam be?
3. Level 2. Use the table of example data above. Find the average cooling rate of each cup over $20\,\text{min}$ in $\text{K/min}$. How many times larger is the rate of the bare cup than that of the wrapped cup?
4. Level 2. A thermos flask has two shiny walls with a vacuum between them. Which of the three ways of heat moving does the vacuum stop? Which one is left, and what do the shiny walls do about it?
5. Level 3. Mia tested a foil cup and Eli tested a felt cup. Mia’s cup had no lid and started at $41\,{}^\circ\text{C}$. Eli’s cup had a lid and started at $48\,{}^\circ\text{C}$. After $20\,\text{min}$ Mia’s cup was cooler, so she says foil is a worse insulator than felt. Give two reasons why the test does not prove this, and say how to fix each.
6. Level 2. The wall of a base has area $A=60\,\text{m}^2$ and thickness $d=0.30\,\text{m}$ of foam with $k=0.040\,\text{W}/(\text{m}\cdot\text{K})$. The inside surface is at $20\,{}^\circ\text{C}$ and the outside surface is at $-100\,{}^\circ\text{C}$. (a) How large is the heat power through the wall? (b) A heater replaces all this heat for one lunar night of $14\,\text{days}$. How much energy does it use? Give the answer in $\text{GJ}$ and in $\text{kWh}$.

## [teksti] question: Essential question
What would humans need to survive on the Moon or Mars?

Today you compare three places, find out what a human body needs, and learn how heat moves, so that you can design a habitat that keeps people alive. The lesson takes $75\,\text{min}$: $20\,\text{min}$ of input (this part of the page), then $40\,\text{min}$ of work and $15\,\text{min}$ of wrap-up. The experiment and the habitat challenge are in the second part of this lesson page, under “Today’s activities, part 2”.


## [teksti] next: Next steps
After this lesson, the graph and the sketch can start your Mission Project. If you choose Habitat Insulation, you repeat the test with your own materials and thicknesses. Lesson 3 moves from the ground to orbit: how a satellite stays up and what it sees.


# MODEL ANSWERS (draft)

## [teksti] how: How to use these answers
Try each question first and write your own answer. Then compare. A model answer shows one good way: the steps matter as much as the final number. Every calculation goes in the same order: what is given and asked, the principle, the symbols, the units, the numbers, the answer and a check that it is reasonable.

The formula for heat power through a wall is $P = \dfrac{kA\Delta T}{d}$, where $k$ is the thermal conductivity, $A$ the area, $\Delta T$ the temperature difference and $d$ the thickness. A difference of $1\,\text{K}$ is the same as a difference of $1\,{}^\circ\text{C}$.


## [teksti] a-check: Check yourself: model answers
1. The heat power is $P=\dfrac{kA\Delta T}{d}$. With the new thickness $d'=2d$ and the same $k$, $A$ and $\Delta T$, $P'=\dfrac{kA\Delta T}{2d}=\dfrac{P}{2}$. The heat power becomes half as large. This is reasonable: heat has twice as long a way to go through the material.

2. Thermal radiation. Between the Moon and space there is no matter to touch and no gas to move, so conduction and convection cannot work. At night a habitat loses heat by radiation, and it can reduce this with a shiny, low-emissivity or multilayer outer skin that reflects infrared. (Shade helps only by day, against heat from the Sun.)

3. The bare cup shows how fast the water cools with no wrapping. Only by comparing each wrapped cup with it can you say how much the material changed the cooling, because the room and the cup would cool the water anyway.


## [teksti] a-claim: Your claim: a model answer
Use the practice values of Figure 5. Given: the bare cup cools from $45.0\,{}^\circ\text{C}$ to $31.5\,{}^\circ\text{C}$ and the wrapped cup from $45.0\,{}^\circ\text{C}$ to $37.2\,{}^\circ\text{C}$ in $20\,\text{min}$.

Claim, evidence and reason: “The wrapped cup kept the water warmer than the bare cup because the wrapping slows the heat loss. After $20\,\text{min}$ it was $37.2\,{}^\circ\text{C}-31.5\,{}^\circ\text{C}=5.7\,\text{K}$ warmer. The average cooling rate was $0.39\,\text{K/min}$ against $0.68\,\text{K/min}$ for the bare cup. This supports my prediction.”

The test compares wrappings: material and thickness together. At the same $A$ and $\Delta T$ the heat power falls when $k/d$ is small, so a thick layer of a poor conductor is best. A thin shiny foil does not work by a small $k$ (aluminium conducts heat well), but mainly by reflecting radiation and by trapping still air. Check: the difference is much larger than the reading error of $0.1\,\text{K}$ to $0.5\,\text{K}$, so the claim holds for this test. With your own results the numbers differ. If two wrappings are within about $1\,\text{K}$ of each other, say that the test cannot separate them.


## [teksti] a-ex1: Exercise 1: heat power through the foam wall
Given: $A=2.0\,\text{m}^2$, $d=0.10\,\text{m}$, $k=0.040\,\text{W}/(\text{m}\cdot\text{K})$, $\Delta T=40\,\text{K}$. Asked: the heat power $P$.

Principle: heat flows through a solid wall by conduction, and for a steady temperature difference the power is given by the formula above. No unit conversions are needed, because all quantities are in SI units.

$$\begin{aligned}P&=\frac{kA\Delta T}{d}\\&=\frac{0.040\cdot2.0\cdot40}{0.10}\,\frac{\text{W}}{\text{m}\cdot\text{K}}\cdot\frac{\text{m}^2\cdot\text{K}}{\text{m}}\\&=32\,\text{W}\end{aligned}$$

Answer: $P=32\,\text{W}$, two significant figures, as the data have two. Check: a thick foam wall of $2\,\text{m}^2$ with $40\,\text{K}$ of difference lets through about as much power as a small light bulb, which is reasonable for good insulation.


## [teksti] a-ex2: Exercise 2: the thickness of the foam
Given: $A=2.0\,\text{m}^2$, $k=0.040\,\text{W}/(\text{m}\cdot\text{K})$, $\Delta T=40\,\text{K}$ and a limit $P\le 10\,\text{W}$. Asked: the thickness $d$.

Principle: the same formula, now solved for $d$. Start from $P=\dfrac{kA\Delta T}{d}$. Multiply by $d$ and divide by $P$: $d=\dfrac{kA\Delta T}{P}$. A smaller $P$ needs a larger $d$, so $10\,\text{W}$ gives the least thickness.

$$\begin{aligned}d&\ge\frac{kA\Delta T}{P}\\&=\frac{0.040\cdot2.0\cdot40}{10}\,\frac{\text{W}}{\text{m}\cdot\text{K}}\cdot\frac{\text{m}^2\cdot\text{K}}{\text{W}}\\&=0.32\,\text{m}\end{aligned}$$

Answer: at least $0.32\,\text{m}$, two significant figures. Check: it is $3.2$ times the thickness of exercise 1, and the power is $32/10=3.2$ times smaller, so the two answers agree.


## [teksti] a-ex3: Exercise 3: cooling rates
Given: the bare cup goes from $45.0\,{}^\circ\text{C}$ to $31.5\,{}^\circ\text{C}$ and the wrapped cup to $37.2\,{}^\circ\text{C}$ in $\Delta t=20\,\text{min}$. Asked: the average rate $\dfrac{\Delta T}{\Delta t}$ of each, and the ratio of the rates.

Principle: the average rate is the fall in temperature divided by the time. The fall is the start minus the end. A change of $1\,{}^\circ\text{C}$ is a change of $1\,\text{K}$, so the rate is in $\text{K/min}$ and needs no conversion.

$$\begin{aligned}\Delta T_\text{bare}&=45.0\,{}^\circ\text{C}-31.5\,{}^\circ\text{C}=13.5\,\text{K}\\\frac{\Delta T_\text{bare}}{\Delta t}&=\frac{13.5\,\text{K}}{20\,\text{min}}=0.68\,\text{K/min}\end{aligned}$$

$$\begin{aligned}\Delta T_\text{wrapped}&=45.0\,{}^\circ\text{C}-37.2\,{}^\circ\text{C}=7.8\,\text{K}\\\frac{\Delta T_\text{wrapped}}{\Delta t}&=\frac{7.8\,\text{K}}{20\,\text{min}}=0.39\,\text{K/min}\end{aligned}$$

$$\frac{\Delta T_\text{bare}/\Delta t}{\Delta T_\text{wrapped}/\Delta t}=\frac{13.5\,\text{K}}{7.8\,\text{K}}=1.7$$

Answer: the rates are $0.68\,\text{K/min}$ and $0.39\,\text{K/min}$, and the bare cup cools $1.7$ times faster. Two significant figures, because the smaller fall, $7.8\,\text{K}$, has two. The $20\,\text{min}$ is exact. Check: the curves in Figure 5 are bent, so the rate is larger at the start; an average over $20\,\text{min}$ lies between the first and the last rates, and the bare cup is clearly steeper, which fits the ratio.


## [teksti] a-ex4: Exercise 4: the thermos flask
Principle: heat moves by conduction, convection and thermal radiation. Conduction needs touching particles and convection needs a moving gas or liquid. In a vacuum there are no particles, so the vacuum stops both of these between the walls.

What is left is thermal radiation, because radiation crosses a vacuum. Shiny walls reflect infrared radiation and send out little of their own, so less energy travels between the walls. Heat still leaks along the glass or metal at the neck and through the stopper, by conduction.

Check: this is why a flask with a vacuum and shiny walls keeps a drink warm much longer than a plain cup, and why a flask with a poor lid still cools the drink.


## [teksti] a-ex5: Exercise 5: Mia and Eli
Asked: two reasons why the test does not prove that foil is the worse insulator, and a fix for each.

Principle: a fair test changes one thing only. The cups differ in the material, the lid and the starting temperature, so the cause of the result cannot be told apart.

Reason 1: the starting temperatures differ, $41\,{}^\circ\text{C}$ against $48\,{}^\circ\text{C}$. Mia’s cup started $7\,\text{K}$ cooler, so it ends cooler even if it cooled at the same rate. Fix: start both cups at the same temperature, or compare the fall in temperature instead of the final temperature.

Reason 2: Mia’s cup had no lid, and an open cup loses heat by evaporation and by air moving across the water. The foil may not be the cause. Fix: lids on both cups. Also, one test of each material is not enough to prove anything, so repeat it and compare the results.

Check: after the fixes the claim would be about the material alone, and Mia can say which cup was warmer after $20\,\text{min}$ in a number and a unit.


## [teksti] a-ex6: Exercise 6: heat power and energy for a lunar night
Given: $A=60\,\text{m}^2$, $d=0.30\,\text{m}$, $k=0.040\,\text{W}/(\text{m}\cdot\text{K})$, inside $20\,{}^\circ\text{C}$, outside $-100\,{}^\circ\text{C}$, and a night of $14\,\text{days}$. Asked: the power $P$ and the energy $E$ in $\text{GJ}$ and in $\text{kWh}$.

Principle: the power through the wall is conduction. The energy that the heater must supply equals the heat that leaves, $E=Pt$, when the heater makes up for all of it. The temperature difference is $\Delta T=20\,{}^\circ\text{C}-(-100\,{}^\circ\text{C})=120\,{}^\circ\text{C}$ and a difference of $120\,{}^\circ\text{C}$ is $120\,\text{K}$.

$$\begin{aligned}P&=\frac{kA\Delta T}{d}\\&=\frac{0.040\cdot60\cdot120}{0.30}\,\frac{\text{W}}{\text{m}\cdot\text{K}}\cdot\frac{\text{m}^2\cdot\text{K}}{\text{m}}\\&=960\,\text{W}\end{aligned}$$

Units: for the energy in $\text{J}$, the time is $t=14\cdot 24\cdot 3600\,\text{s}$. For the energy in $\text{kWh}$, it is $t=14\cdot 24\,\text{h}$.

$$\begin{aligned}t&=1.2096\cdot10^{6}\,\text{s}\\E&=Pt\\&=960\,\text{W}\cdot1.2096\cdot10^{6}\,\text{s}\\&=1.16\cdot10^{9}\,\text{J}\end{aligned}$$

$$\begin{aligned}E&=0.960\,\text{kW}\cdot336\,\text{h}\\&=3.2\cdot10^{2}\,\text{kWh}\end{aligned}$$

Answer: $P=9.6\cdot10^{2}\,\text{W}$, $E=1.2\,\text{GJ}$ or $3.2\cdot10^{2}\,\text{kWh}$ (two significant figures, as the data have two; $14\,\text{days}$ is exact). Check: $1\,\text{kWh}=3.6\,\text{MJ}$, and $1.16\cdot10^{9}/3.6\cdot10^{6}=3.2\cdot10^{2}$, so both agree. $960\,\text{W}$ is about the power of a small electric heater, which is reasonable for a small base. The energy is about what a flat uses in a winter month, and it must come from batteries or a power plant in the night.

This model treats the wall as one flat layer with fixed surface temperatures. A real base also loses heat through doors, windows and pipes, so the true power is larger.


## [linkit] back: Back to the lesson

# ROUND 3 (visual, changed parts only)
The model answers now sit in closed boxes (`avattava`, native details) under the claim, the check questions and each exercise: blocks `sol-claim`, `sol-check`, `sol-ex1`..`sol-ex6`. Content is the round-2 PASS text (science and pedagogy carry over; only the formula of exercise 3 was broken into shorter lines and the exercise 1 principle names the formula). Captures: `lesson-2-open-*.png`, `s-sol-*-open-*.png`, `s-exercises-closed-*.png`, `s-exit-closed-*.png`.
