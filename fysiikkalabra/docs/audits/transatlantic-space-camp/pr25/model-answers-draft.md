# Lesson 2 model answers (draft, not public)

Moves behind closed boxes in the lesson page when the `avattava` block (PR 2.5s) is on main. Source of truth: `answers-draft.json` (blocks of the former answers page).


## How to use these answers

Try each question first and write your own answer. Then compare. A model answer shows one good way: the steps matter as much as the final number. Every calculation goes in the same order: what is given and asked, the principle, the symbols, the units, the numbers, the answer and a check that it is reasonable.

The formula for heat power through a wall is $P = \dfrac{kA\Delta T}{d}$, where $k$ is the thermal conductivity, $A$ the area, $\Delta T$ the temperature difference and $d$ the thickness. A difference of $1\,\text{K}$ is the same as a difference of $1\,{}^\circ\text{C}$.


## Check yourself: model answers

1. The heat power is $P=\dfrac{kA\Delta T}{d}$. With the new thickness $d'=2d$ and the same $k$, $A$ and $\Delta T$, $P'=\dfrac{kA\Delta T}{2d}=\dfrac{P}{2}$. The heat power becomes half as large. This is reasonable: heat has twice as long a way to go through the material.

2. Thermal radiation. Between the Moon and space there is no matter to touch and no gas to move, so conduction and convection cannot work. At night a habitat loses heat by radiation, and it can reduce this with a shiny, low-emissivity or multilayer outer skin that reflects infrared. (Shade helps only by day, against heat from the Sun.)

3. The bare cup shows how fast the water cools with no wrapping. Only by comparing each wrapped cup with it can you say how much the material changed the cooling, because the room and the cup would cool the water anyway.


## Your claim: a model answer

Use the practice values of Figure 5. Given: the bare cup cools from $45.0\,{}^\circ\text{C}$ to $31.5\,{}^\circ\text{C}$ and the wrapped cup from $45.0\,{}^\circ\text{C}$ to $37.2\,{}^\circ\text{C}$ in $20\,\text{min}$.

Claim, evidence and reason: “The wrapped cup kept the water warmer than the bare cup because the wrapping slows the heat loss. After $20\,\text{min}$ it was $37.2\,{}^\circ\text{C}-31.5\,{}^\circ\text{C}=5.7\,\text{K}$ warmer. The average cooling rate was $0.39\,\text{K/min}$ against $0.68\,\text{K/min}$ for the bare cup. This supports my prediction.”

The test compares wrappings: material and thickness together. At the same $A$ and $\Delta T$ the heat power falls when $k/d$ is small, so a thick layer of a poor conductor is best. A thin shiny foil does not work by a small $k$ (aluminium conducts heat well), but mainly by reflecting radiation and by trapping still air. Check: the difference is much larger than the reading error of $0.1\,\text{K}$ to $0.5\,\text{K}$, so the claim holds for this test. With your own results the numbers differ. If two wrappings are within about $1\,\text{K}$ of each other, say that the test cannot separate them.


## Exercise 1: heat power through the foam wall

Given: $A=2.0\,\text{m}^2$, $d=0.10\,\text{m}$, $k=0.040\,\text{W}/(\text{m}\cdot\text{K})$, $\Delta T=40\,\text{K}$. Asked: the heat power $P$.

Principle: heat flows through a solid wall by conduction, and for a steady temperature difference the power is given by the formula above. No unit conversions are needed, because all quantities are in SI units.

$$\begin{aligned}P&=\frac{kA\Delta T}{d}\\&=\frac{0.040\cdot2.0\cdot40}{0.10}\,\frac{\text{W}}{\text{m}\cdot\text{K}}\cdot\frac{\text{m}^2\cdot\text{K}}{\text{m}}\\&=32\,\text{W}\end{aligned}$$

Answer: $P=32\,\text{W}$, two significant figures, as the data have two. Check: a thick foam wall of $2\,\text{m}^2$ with $40\,\text{K}$ of difference lets through about as much power as a small light bulb, which is reasonable for good insulation.


## Exercise 2: the thickness of the foam

Given: $A=2.0\,\text{m}^2$, $k=0.040\,\text{W}/(\text{m}\cdot\text{K})$, $\Delta T=40\,\text{K}$ and a limit $P\le 10\,\text{W}$. Asked: the thickness $d$.

Principle: the same formula, now solved for $d$. Start from $P=\dfrac{kA\Delta T}{d}$. Multiply by $d$ and divide by $P$: $d=\dfrac{kA\Delta T}{P}$. A smaller $P$ needs a larger $d$, so $10\,\text{W}$ gives the least thickness.

$$\begin{aligned}d&\ge\frac{kA\Delta T}{P}\\&=\frac{0.040\cdot2.0\cdot40}{10}\,\frac{\text{W}}{\text{m}\cdot\text{K}}\cdot\frac{\text{m}^2\cdot\text{K}}{\text{W}}\\&=0.32\,\text{m}\end{aligned}$$

Answer: at least $0.32\,\text{m}$, two significant figures. Check: it is $3.2$ times the thickness of exercise 1, and the power is $32/10=3.2$ times smaller, so the two answers agree.


## Exercise 3: cooling rates

Given: the bare cup goes from $45.0\,{}^\circ\text{C}$ to $31.5\,{}^\circ\text{C}$ and the wrapped cup to $37.2\,{}^\circ\text{C}$ in $\Delta t=20\,\text{min}$. Asked: the average rate $\dfrac{\Delta T}{\Delta t}$ of each, and the ratio of the rates.

Principle: the average rate is the fall in temperature divided by the time. The fall is the start value minus the end value. A change of $1\,{}^\circ\text{C}$ is a change of $1\,\text{K}$, so the rate is in $\text{K/min}$ and needs no conversion.

$$\begin{aligned}\Delta T_\text{bare}&=45.0\,{}^\circ\text{C}-31.5\,{}^\circ\text{C}=13.5\,\text{K}\\\frac{\Delta T_\text{bare}}{\Delta t}&=\frac{13.5\,\text{K}}{20\,\text{min}}=0.68\,\text{K/min}\end{aligned}$$

$$\begin{aligned}\Delta T_\text{wrapped}&=45.0\,{}^\circ\text{C}-37.2\,{}^\circ\text{C}=7.8\,\text{K}\\\frac{\Delta T_\text{wrapped}}{\Delta t}&=\frac{7.8\,\text{K}}{20\,\text{min}}=0.39\,\text{K/min}\end{aligned}$$

$$\frac{\Delta T_\text{bare}/\Delta t}{\Delta T_\text{wrapped}/\Delta t}=\frac{13.5\,\text{K}}{7.8\,\text{K}}=1.7$$

Answer: the rates are $0.68\,\text{K/min}$ and $0.39\,\text{K/min}$, and the bare cup cools $1.7$ times faster. Two significant figures, because the smaller fall, $7.8\,\text{K}$, has two. The $20\,\text{min}$ is exact. Check: the curves in Figure 5 are bent, so the rate is larger at the start; an average over $20\,\text{min}$ lies between the first and the last rates, and the bare cup is clearly steeper, which fits the ratio.


## Exercise 4: the thermos flask

Principle: heat moves by conduction, convection and thermal radiation. Conduction needs touching particles and convection needs a moving gas or liquid. In a vacuum there are no particles, so the vacuum stops both of these between the walls.

What is left is thermal radiation, because radiation crosses a vacuum. Shiny walls reflect infrared radiation and send out little of their own, so less energy travels between the walls. Heat still leaks along the glass or metal at the neck and through the stopper, by conduction.

Check: this is why a flask with a vacuum and shiny walls keeps a drink warm much longer than a plain cup, and why a flask with a poor lid still cools the drink.


## Exercise 5: Mia and Eli

Asked: two reasons why the test does not prove that foil is the worse insulator, and a fix for each.

Principle: a fair test changes one thing only. The cups differ in the material, the lid and the starting temperature, so the cause of the result cannot be told apart.

Reason 1: the starting temperatures differ, $41\,{}^\circ\text{C}$ against $48\,{}^\circ\text{C}$. Mia’s cup started $7\,\text{K}$ cooler, so it ends cooler even if it cooled at the same rate. Fix: start both cups at the same temperature (a cup that starts cooler also falls less, so comparing falls is fair only for close starting temperatures).

Reason 2: Mia’s cup had no lid, and an open cup loses heat by evaporation and by air moving across the water. The foil may not be the cause. Fix: lids on both cups. Also, one test of each material is not enough to prove anything, so repeat it and compare the results.

Check: after the fixes the claim would be about the material alone, and Mia can say which cup was warmer after $20\,\text{min}$ in a number and a unit.


## Exercise 6: heat power and energy for a lunar night

Given: $A=60\,\text{m}^2$, $d=0.30\,\text{m}$, $k=0.040\,\text{W}/(\text{m}\cdot\text{K})$, inside $20\,{}^\circ\text{C}$, outside $-100\,{}^\circ\text{C}$, and a night of $14\,\text{days}$. Asked: the power $P$ and the energy $E$ in $\text{GJ}$ and in $\text{kWh}$.

Principle: the power through the wall is conduction. The energy that the heater must supply equals the heat that leaves, $E=Pt$, when the heater makes up for all of it. The temperature difference is $\Delta T=20\,{}^\circ\text{C}-(-100\,{}^\circ\text{C})=120\,{}^\circ\text{C}$ and a difference of $120\,{}^\circ\text{C}$ is $120\,\text{K}$.

$$\begin{aligned}P&=\frac{kA\Delta T}{d}\\&=\frac{0.040\cdot60\cdot120}{0.30}\,\frac{\text{W}}{\text{m}\cdot\text{K}}\cdot\frac{\text{m}^2\cdot\text{K}}{\text{m}}\\&=960\,\text{W}\end{aligned}$$

Units: for the energy in $\text{J}$, the time is $t=14\cdot 24\cdot 3600\,\text{s}$. For the energy in $\text{kWh}$, it is $t=14\cdot 24\,\text{h}$.

$$\begin{aligned}t&=1.2096\cdot10^{6}\,\text{s}\\E&=Pt\\&=960\,\text{W}\cdot1.2096\cdot10^{6}\,\text{s}\\&=1.16\cdot10^{9}\,\text{J}\end{aligned}$$

$$\begin{aligned}E&=0.960\,\text{kW}\cdot336\,\text{h}\\&=3.2\cdot10^{2}\,\text{kWh}\end{aligned}$$

Answer: $P=9.6\cdot10^{2}\,\text{W}$, $E=1.2\,\text{GJ}$ or $3.2\cdot10^{2}\,\text{kWh}$ (two significant figures, as the data have two; $14\,\text{days}$ is exact). Check: $1\,\text{kWh}=3.6\,\text{MJ}$, and $\dfrac{1.16\cdot10^{9}}{3.6\cdot10^{6}}=3.2\cdot10^{2}$, so both agree. $960\,\text{W}$ is about the power of a small electric heater, which is reasonable for a small base. The energy is a large share of what a small flat without electric heating uses in a month, and it must come from batteries or a power plant in the night.

This model treats the wall as one flat layer with fixed surface temperatures. A real base also loses heat through doors, windows and pipes, so the true power is larger.


## Back to the lesson
