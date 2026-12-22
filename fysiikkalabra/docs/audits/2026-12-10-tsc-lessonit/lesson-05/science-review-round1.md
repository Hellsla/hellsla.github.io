VERDICT: PASS

Scope: physics, electronics, arithmetic and code of `transatlantic-lesson-5.html` (source `jaksot/transatlantic/lessons/lesson-05.json`), Figures 2 and 3 checked in `after-1280-04.png`. Every number was recomputed in one script with my own formulas.

## Major

None.

## Minor

- **sol-ex3**: the answer says "The data have three significant figures", but the sensor slope is $10\,\text{mV}$ (two figures) and part (b) is given as $0.49\,\text{K}$ (two figures). The evidence is $\Delta\vartheta=4.888\,\text{mV}/(10\,\text{mV/K})=0.489\,\text{K}$. The reason given for the rounding should match the figures actually used.
- **challenge-criteria (A)**: "nothing jumps by more than about $1\,\text{K}$ between two readings" can fail a working build. The evidence is that one step is $0.49\,\text{K}$ (ex3), so noise of $\pm 1$ to $2$ steps alone gives about $1\,\text{K}$. Fingertip warming at $10\,\text{s}$ intervals can also rise faster than $1\,\text{K}$ per reading at first. Suggest about $2\,\text{K}$, or "no single reading out of line with its neighbours".
- **troubleshoot vs sol-ex6**: the checklist sends "The reading jumps about" to "check that the fixed resistor really joins A0 to GND". But sol-ex6 says, correctly, that a fixed resistor missing from GND leaves A0 at the supply through the sensor (stuck near $1023$), so it does not float. A0 floats only when it is joined to nothing. The two rows send a student to the same wire for two different symptoms.
- **number-2 / number-f** (C level, no change needed): the text takes one step as $U_\text{ref}/1023$. Arduino documentation uses $U_\text{ref}/1024$ ($4.9\,\text{mV}$). The lesson's own convention is consistent in the text, ex3 and the code (`raw*5.0/1023.0`). The difference ($0.1\,\%$) is below the sensor's accuracy.

## Checked

- **Divider**:
  - $U_\text{out}=U R_2/(R_1+R_2)$ is correct, with $R_1$ to the supply and $R_2$ to ground.
  - Figure 3 and b-steps put the light sensor on top, so A0 is high in light. This matches the build-b text and ex4.
  - The LED is drawn with its anode towards the resistor and pin 9, as the caption says.
- **Code A**: it compiles as Arduino C++. `(v-0.5)*100` is right for $500\,\text{mV}$ at $0\,{}^\circ\text{C}$ and $10\,\text{mV/}{}^\circ\text{C}$, and `delay(10000)` gives the $10\,\text{s}$ the text states.
- **Code B**: it compiles. The LED turns on when the reading is below $400$ ($1.96\,\text{V}$), which makes it a night light as the text says. `\textless` renders as `<`.
- **Exercise answers**:
  - ex1: $300\,\Omega$; with $330\,\Omega$ the current is $9.09\,\text{mA}$.
  - ex2: $22\,{}^\circ\text{C}$.
  - ex3: $0.782\,\text{V}$, $28.2\,{}^\circ\text{C}$, $4.89\,\text{mV}$.
  - ex4: $4.17\to4.2\,\text{V}$ in light and $0.455\to0.45\,\text{V}$ in the dark.
  - ex5: $241$ readings and $1446\,\text{bytes}$; at most $333$ readings; $2.77\to2.8\,\text{h}$ and $11.07\to11\,\text{h}$; $41$ readings in $20\,\text{min}$.
  - Exit check: $2.5\,\text{V}$.
- **Build C table**: with threshold $400$ the light switches $3$ times, with threshold $300$ once. Threshold $300$ is the better choice, as intended.
- **ex6 physics**: a missing ground path or a shorted sensor both give a reading of $1023$. The reading is above the threshold, so the LED stays off. The first check given is sound.
- **Hysteresis**: the go-further task (on below $350$, off above $450$) is correct.
- **Safety**: supply of at most $5\,\text{V}$ and a series resistor for the LED; the risk of a sensor heating up when its supply and ground are swapped is stated correctly.
