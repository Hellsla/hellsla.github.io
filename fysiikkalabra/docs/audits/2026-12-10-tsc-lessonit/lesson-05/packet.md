# Review packet: Lesson 5 · Engineering Toolkit (71.10e)

You review the whole page `transatlantic-lesson-5.html` (source `jaksot/transatlantic/lessons/lesson-05.json`). Course: ENA/FY Transatlantic Space Camp, students 16-19, English only (non-native speakers), 75-minute lesson: input 15 / work 50 / wrap-up 10 min (blueprint: pick ONE of three starter builds: temperature logger, light-activated switch or no-hardware data-logging sheet; illustrated tutorial; troubleshooting checklist; Mission Project link). Lesson 2 (`lesson-02.json`) is the model for form and depth and passed its reviews. House rules: no promises, no names, no logos, no student-data collection (writing stays in the student's notebook), safety first (low voltage only, no mains, no soldering, no heating), values with units in LaTeX, decimal point, model solution for every exercise (given/asked, principle, symbols first, units, substitution, answer with figures, check), figures drawn for the course in the site palette (`jaksot/transatlantic/kuvat/engineering-system.svg`, `temperature-sensor-wiring.svg`, `light-switch-wiring.svg`). External pages could not be opened in this session, so no outside source is cited: the sensor values (a sensor with 500 mV at 0 degC and 10 mV per degC), the 10-bit/5 V converter and the memory size of exercise 5 are example data given in the text. Equipment is assumed, nothing confirmed; the page says the teacher tells which board the group has. Code is shown as display LaTeX (no code block exists in the shared library).

Screenshots: `after-390-NN.png` and `after-1280-NN.png` in this folder (consecutive 1800 px tiles of the whole page with every closed box opened).

Report format: verdict PASS or FAIL, findings Major / Minor with the block id and one line of evidence each. Science reviewer: check every number and formula of the text and of the solutions and the code (does the Arduino-style code compile and do what the text says; does the divider orientation give a high voltage in light). Pedagogy reviewer: can a 16-19-year-old finish one build in the 50-minute work part, is the three-way choice workable, is the challenge and the troubleshooting useful, are the model solutions complete. Visual/editorial: the screenshots, the three figures, the code listings, tables, English, spelling.

---


# STAGE Start


## [teksti] question: Essential question

How do engineers turn ideas into working systems?


## [kuva] fig-system

ALT: A row of three boxes joined by arrows: a sensor (input) measures, a program (process) decides, and an LED or a log (output) acts. A dashed arrow runs from the output back to the start with the words test, find the fault, fix.
CAPTION: Figure 1. Every build today has the same three parts, and engineers go round the dashed loop until it works. The schematic is drawn for this course.

## [lista] objectives: Learning objectives

_By the end of this lesson you can:_

- name the input, the process and the output of a simple system and draw them as a block diagram;
- build one small system (a temperature logger, a light-activated switch or a paper data-logging sheet) and test it;
- use Ohm's law and the voltage divider to predict a voltage, and the reading to check it;
- find a fault by changing one thing at a time, and report it in English.

## [kappale] question-2

Today you choose one of three starter builds and make it work. The lesson takes $75\,\text{min}$: $15\,\text{min}$ of input (this part of the page), then $50\,\text{min}$ of work and $10\,\text{min}$ of wrap-up. You are not expected to master every tool: the build is the same kind of system as the ones in your Mission Project, and one working build is enough. The build, the test and the challenge are in the next parts of this page.


## [lista] activities: Today's activities

_Input · $15\,\text{min}$. Your task for this part: choose one build and predict what it will do._

- Read what a system is, and how a sensor voltage becomes a number the program can use ($7\,\text{min}$).
- Read the three builds, choose one with your team and read its page ($5\,\text{min}$).
- Write your prediction of what your system will do ($3\,\text{min}$).

## [lista] concepts: Key concepts

_Five ideas carry the lesson._

- A system has an input (a sensor), a process (a program) and an output (an LED, a number, a log).
- A sensor changes a physical quantity, such as light or temperature, into a voltage.
- A board reads a voltage as a whole number, one of $1024$ steps from $0$ to $1023$.
- A fixed resistor and a sensor in series form a voltage divider: the voltage between them follows the sensor.
- To find a fault, change one thing at a time and test again.

# STAGE Learn


## [taulukko] vocabulary: Key vocabulary

Word | What it means | Example
sensor | a part that changes a physical quantity into an electrical signal | A light sensor gives a lower resistance in bright light.
microcontroller | a small computer on one chip that reads inputs and controls outputs | The board runs your program again and again.
program | a list of instructions the microcontroller follows | The program turns the LED on when it is dark.
voltage | the electrical push between two points, in volts ($\text{V}$) | The pin reads the voltage between A0 and ground.
resistor | a part that limits the current | A resistor protects the LED.
threshold | the value where the program changes its decision | The LED turns on below the threshold.
data logging | measuring and saving values again and again | The logger writes one temperature every $10\,\text{s}$.
prototype | a first working version that you test and improve | Your build today is a prototype.
debugging | finding and fixing the cause of a fault | Debugging means changing one thing at a time.

## [teksti] system: Input, process, output

Look at Figure 1. A sensor measures something in the world. The program decides what to do with the number. The output shows the result: an LED, a number on a screen, a line in a log. A thermostat, a car's parking sensor and a satellite's camera all follow this pattern, and so does every Mission Project.

Engineers do not build the whole system at once. They build the smallest version that works, test it and fix what fails. The dashed arrow in Figure 1 is that loop. Today you go round it more than once.


## [teksti] divider: From a sensor to a voltage

Many sensors are resistors whose resistance changes. Your board cannot measure resistance, only voltage. So you place the sensor and a fixed resistor in a row and connect them to the supply. The voltage between them depends on the sensor, and the board reads it.

For two resistors $R_1$ and $R_2$ in series on a supply of voltage $U$, the voltage across $R_2$ is the following. Here $R_1$ is the one connected to the supply and $R_2$ the one connected to ground.


## [kappale] divider-f

$$U_\text{out}=U\,\frac{R_2}{R_1+R_2}$$


## [kappale] divider-2

If $R_2$ is much larger than $R_1$, the output is close to $U$. If $R_2$ is much smaller, it is close to $0\,\text{V}$. This is Ohm's law, $U=RI$, applied to two resistors that carry the same current.


## [teksti] number: From a voltage to a number

The board has a converter that turns the voltage into a whole number. On a board with a $5\,\text{V}$ reference and a 10-bit converter, $0\,\text{V}$ gives $0$ and $5\,\text{V}$ gives $1023$. Your teacher tells you whether your board works this way. The reading is then proportional to the voltage, and the program can compare it with a threshold.


## [kappale] number-f

$$\text{reading}=\frac{U}{U_\text{ref}}\cdot 1023$$


## [kappale] number-2

Here $U$ is the voltage at the pin and $U_\text{ref}$ the reference voltage. One step is $U_\text{ref}/1023$. With $U_\text{ref}=5.00\,\text{V}$ this is $4.89\,\text{mV}$, so the reading cannot show a smaller change than that.


## [taulukko] builds: Choose one build

_Pick the one that fits the equipment your teacher gives your team. Build C teaches the same ideas, so nobody is left without a build._

 | A · Temperature logger | B · Light-activated switch | C · Paper logging sheet
What it does | Reads a temperature every $10\,\text{s}$ and shows it as a number. | Turns an LED on when the light level falls below a threshold. | Uses a table of readings and a rule by hand, with no hardware.
Input | a temperature sensor | a light sensor and a fixed resistor | given readings
Output | numbers on the screen | an LED | a table and a decision
You need | a board, a sensor, wires, a computer | a board, a light sensor, a fixed resistor, an LED, a resistor, wires | paper or a spreadsheet

## [taulukko] language: English for building and fixing

_Use these frames in your test log and your Mission Log entry._

Purpose | Frame | Example
Describe a system | When [input], the [system] [output]. | When it gets dark, the switch turns the LED on.
Report a fault | I expected [A] but I got [B]. I checked [C]. | I expected a reading near $500$ but I got $1023$. I checked the wire to A0.
Justify a fix | I changed [one thing] because [reason]. Now [result]. | I changed the threshold because the LED flickered. Now it changes once.

# STAGE Investigate


## [lista] work-activities: Today's activities, part 2: work

_Work · $50\,\text{min}$. Your task for this part: get your build to pass its test._

- Read the safety rules and collect the parts for your build ($5\,\text{min}$).
- Build it, following the steps and the picture of your build ($20\,\text{min}$).
- Test it and use the checklist when it does not work. Write each test and fix in the test log ($20\,\text{min}$).
- Write what the result shows and how sure you are ($5\,\text{min}$).

## [teksti] predict: Predict first

Before you build, write one sentence in your notebook: “I predict that when [input], my system will [output], because [reason].” For build A the input is a warm fingertip on the sensor. For build B it is a hand over the light sensor. For build C it is a cloud in the example data. A wrong prediction that you can explain is good engineering.


## [lista] equipment: What you need

- The parts of your build. Your teacher tells you which board and parts your group has.
- A computer with the programme for your board, and a USB cable.
- A notebook for the test log and the table of the build.
- Build C only: paper or a spreadsheet.

## [lista] safety: Safety first

_Read this before you connect anything._

- Use only the supply your teacher gives: USB or batteries, at most $5\,\text{V}$. Never use the mains or any other power source.
- Disconnect the power before you change a wire. Connect it again only when your partner has checked the wiring against the picture.
- Check the pin order of every part before you connect power. A part with its supply and ground swapped can get hot. If a part feels warm, unplug it and tell your teacher.
- No soldering and no heating in this lesson. Warm the temperature sensor with a finger only.
- An LED always has a resistor in series. Wash your hands if you handled wires for a long time, and follow the safety rules of your school.

## [teksti] build-a: Build A · Temperature logger

The sensor changes its output voltage with temperature. In the example sensor of this lesson the voltage is $500\,\text{mV}$ at $0\,{}^\circ\text{C}$ and rises by $10\,\text{mV}$ for every $1\,{}^\circ\text{C}$. Check the numbers in the data sheet that comes with your sensor: other sensors differ. The program reads the pin, turns the number into a voltage and then into a temperature.


## [kuva] fig-wiring-a

ALT: A board on the left has three pins marked 5 volts, A0 and GND. Three straight wires, labelled power, signal and ground, lead to the three legs of a sensor on the right, marked plus V, out and GND.
CAPTION: Figure 2. Wiring for build A (schematic). Pin order differs between sensors: check your own before you connect power.

## [lista] a-steps: Build A, step by step

- With the power off, connect the supply leg of the sensor to the $5\,\text{V}$ pin, the output leg to A0 and the ground leg to GND (Figure 2).
- Type the program below, choose your board and port in the programme and upload it.
- Open the serial monitor. One temperature in ${}^\circ\text{C}$ appears every $10\,\text{s}$.
- Write the first three values in your test log. Warm the sensor with a fingertip for $30\,\text{s}$ and watch the values rise. Let go and watch them fall.

## [kappale] a-code

$$\begin{aligned}&\texttt{void setup() \{}\\&\quad\texttt{Serial.begin(9600);}\\&\texttt{\}}\\&\texttt{void loop() \{}\\&\quad\texttt{int raw = analogRead(A0);}\\&\quad\texttt{float v = raw*5.0/1023.0;}\\&\quad\texttt{float t = (v-0.5)*100;}\\&\quad\texttt{Serial.println(t);}\\&\quad\texttt{delay(10000);}\\&\texttt{\}}\end{aligned}$$


## [kappale] a-code-2

The line with $\texttt{(v-0.5)}$ removes the $500\,\text{mV}$ offset, and the factor $100$ turns $10\,\text{mV}$ per ${}^\circ\text{C}$ into degrees. The function $\texttt{delay}$ waits $10\,000\,\text{ms}$. If your board is not a $5\,\text{V}$ board, your teacher gives you the right numbers for the second and third line.


## [teksti] build-b: Build B · Light-activated switch

The light sensor is a resistor whose resistance falls in bright light. With the fixed resistor it forms the divider of Figure 3, so the voltage at A0 is high in light and low in the dark. The program compares the reading with a threshold and switches the LED on when the reading is below it, so the LED works as a night light.


## [kuva] fig-wiring-b

ALT: A schematic with two branches. Left: the 5 volt rail, the light sensor, a junction connected to A0, a fixed resistor and ground in a row. Right: pin 9, a resistor, an LED and ground in a row.
CAPTION: Figure 3. Wiring for build B (schematic). The LED has a short leg and a long leg: the long leg is the one towards pin 9, through the resistor.

## [lista] b-steps: Build B, step by step

- With the power off, build the left branch of Figure 3: the light sensor from $5\,\text{V}$ to A0 and the fixed resistor from A0 to GND.
- Build the right branch: pin 9 through the resistor to the long leg of the LED, and the short leg to GND.
- Type the program below and upload it. Cover the sensor with your hand and uncover it.
- If the LED does not follow the light, add one line that prints the reading, find the reading in light and in the dark and set the threshold between them.

## [kappale] b-code

$$\begin{aligned}&\texttt{const int led = 9;}\\&\texttt{const int threshold = 400;}\\&\texttt{void setup() \{}\\&\quad\texttt{pinMode(led, OUTPUT);}\\&\texttt{\}}\\&\texttt{void loop() \{}\\&\quad\texttt{int light = analogRead(A0);}\\&\quad\texttt{if (light \textless\ threshold) \{}\\&\quad\quad\texttt{digitalWrite(led, HIGH);}\\&\quad\texttt{\} else \{}\\&\quad\quad\texttt{digitalWrite(led, LOW);}\\&\quad\texttt{\}}\\&\quad\texttt{delay(100);}\\&\texttt{\}}\end{aligned}$$


## [kappale] b-code-2

The number $400$ is a first guess, not a rule. The right threshold depends on your sensor, your resistor and your room, so you find it by measuring: this is the tuning that engineers do for every sensor.


## [teksti] build-c: Build C · Paper logging sheet

A switch like build B writes down what it measures and what it decides. You do the same by hand. The table has the readings of a light sensor, once an hour, on a scale from $0$ to $1023$. The switch rule is: “If the reading is below the threshold, the light is on.” These are example values made up for practice.


## [taulukko] c-data: Example readings for build C

_Copy the table into your notebook or a spreadsheet and fill the last two columns._

Time | Reading | Light on? (threshold $400$) | Light on? (threshold $300$)
$14{:}00$ | $820$ |  | 
$15{:}00$ | $390$ |  | 
$16{:}00$ | $760$ |  | 
$17{:}00$ | $520$ |  | 
$18{:}00$ | $410$ |  | 
$19{:}00$ | $350$ |  | 
$20{:}00$ | $120$ |  | 
$21{:}00$ | $80$ |  | 
$22{:}00$ | $70$ |  | 
$23{:}00$ | $75$ |  | 
$00{:}00$ | $70$ |  | 
$01{:}00$ | $65$ |  | 
The readings are made-up example values. A cloud passes at $15{:}00$.

## [lista] c-steps: Build C, step by step

- Apply the rule with the threshold $400$ to every reading and write yes or no. Count how many times the light switches on or off.
- Do the same with the threshold $300$. Compare the two counts.
- A street light that switches on and off a few times in one afternoon is a fault. Decide which threshold is better and write one sentence that justifies it with the frame “I chose … because … Now …”.
- Draw the block diagram of this system: input, process, output.

## [taulukko] troubleshoot: Troubleshooting checklist

_Change one thing, test again, and write it in the log. If you change two things, you do not know which one helped._

What you see | Likely cause | What to check
Nothing happens, no light on the board | No power | Try another cable or port. Check that the board is the one selected in the programme.
The upload fails | Wrong board or port selected | Choose your board and port again, then upload.
The reading is stuck at $0$ or $1023$ | A leg is not connected, or it goes straight to $5\,\text{V}$ or GND | Follow each wire from the pin to the leg. Press every wire into its hole.
The reading jumps about | A loose wire, or A0 is joined to nothing | Check that the fixed resistor really joins A0 to GND.
The LED never lights | The LED is the wrong way round, or the threshold is wrong | Turn the LED round. Print the reading and compare it with the threshold.
A part feels warm | Supply and ground may be swapped | Unplug at once, tell your teacher and check the pin order.

## [taulukko] testlog: Test log

_Copy the table into your notebook. One row for each time you test._

Test | What I did | What I expected | What I got | What I changed
$1$ |  |  |  | 
$2$ |  |  |  | 
$3$ |  |  |  | 
$4$ |  |  |  | 
$5$ |  |  |  | 

## [teksti] read-result: What does the result show?

Write two or three sentences. Start with what worked, then the evidence from your log, then what you would improve. A frame: “My [build] [worked / did not work] because [evidence from the log]. The hardest fault was [fault], and I fixed it by [one change]. Next I would [improvement].”

Your build may fail at first and that is normal: a fault that you found and fixed is evidence of engineering, so report it.


## [lista] further: Go further (optional)

_If you finish early, choose one._

- Build A: let the logger take a reading every $2\,\text{s}$ and draw a graph of one minute of warming and cooling. Does the curve look like the curves of Lesson 2?
- Build B: add a second threshold so that the LED turns on below $350$ and off only above $450$. This stops flickering near the limit.
- Build C: write the rule for the second threshold and test it on the table.

# STAGE Challenge


## [teksti] challenge: Engineering challenge: pass the test

Your build is a prototype. Now it must pass a test that a person other than you could repeat. You choose the test from the table, run it five times and record every try. Then you cause one fault on purpose, for example by moving one wire, and let your partner find it with the checklist. The aim is that you can show the system works and can fix it when it does not.


## [taulukko] challenge-criteria: What a good test shows

Build | The test | Passes when
A · Temperature logger | Warm the sensor with a fingertip for $30\,\text{s}$, then let go | The values rise, then fall, and nothing jumps by more than about $1\,\text{K}$ between two readings
B · Light-activated switch | Cover and uncover the sensor, five times each | The LED is on every time it is covered and off every time it is uncovered
C · Paper logging sheet | Give a partner the table and the rule | The partner gets the same decisions as you and the same count

## [lista] challenge-steps: How to do it

_The test is short. Take your time with the log._

- Write the test and the pass criterion in your test log before you run it.
- Run the test five times and write what you got each time.
- Your partner moves one wire (or changes one number in the sheet) without telling you. Find the fault with the checklist and write what you checked, in order.
- Write one sentence with the frame “I changed … because … Now …”.

# STAGE Exercises


## [teksti] ex1: Exercise 1 · Level 1

_Write your work in your notebook, symbols first and then numbers with units. Open a solution only after you have tried._

A red LED needs a current of $10\,\text{mA}$. The supply voltage is $5.0\,\text{V}$ and the voltage across the LED is $2.0\,\text{V}$. How large must the resistor in series with the LED be? Which of the standard values $270\,\Omega$, $330\,\Omega$ and $470\,\Omega$ is the best choice, and what current does it give?


## [avattava] sol-ex1

Given: $U=5.0\,\text{V}$, $U_\text{LED}=2.0\,\text{V}$, $I=10\,\text{mA}$. Asked: the resistance $R$ and the best standard value.

Principle: the resistor and the LED are in series, so they carry the same current, and the voltages across them add up to the supply voltage. The resistor takes the rest: $U_R=U-U_\text{LED}$, and Ohm's law gives $R=U_R/I$. Conversion: $10\,\text{mA}=0.010\,\text{A}$.

$$\begin{aligned}R&=\frac{U-U_\text{LED}}{I}\\&=\frac{5.0\,\text{V}-2.0\,\text{V}}{0.010\,\text{A}}\\&=300\,\Omega\end{aligned}$$

A resistor of exactly $300\,\Omega$ is not in the list. $270\,\Omega$ would give a current above $10\,\text{mA}$, so choose the larger one, $330\,\Omega$.

$$\begin{aligned}I&=\frac{U-U_\text{LED}}{R}\\&=\frac{3.0\,\text{V}}{330\,\Omega}\\&=9.1\,\text{mA}\end{aligned}$$

Answer: $R=300\,\Omega$; the best choice is $330\,\Omega$, which gives $9.1\,\text{mA}$, two significant figures as the data have. Check: the current is a little below the wanted $10\,\text{mA}$, so the LED is safe and only slightly dimmer.


## [teksti] ex2: Exercise 2 · Level 1

The output voltage of a temperature sensor is $500\,\text{mV}$ at $0\,{}^\circ\text{C}$ and rises by $10\,\text{mV}$ for every $1\,{}^\circ\text{C}$. The output now measures $0.72\,\text{V}$. What is the temperature?


## [avattava] sol-ex2

Given: $U_0=0.500\,\text{V}$ at $0\,{}^\circ\text{C}$, a slope of $0.010\,\text{V}$ per ${}^\circ\text{C}$, and $U=0.72\,\text{V}$. Asked: the temperature $\vartheta$ in ${}^\circ\text{C}$.

Principle: the voltage rises in a straight line with temperature, so the part above the offset is proportional to the temperature. Units: $500\,\text{mV}=0.500\,\text{V}$ and $10\,\text{mV}=0.010\,\text{V}$.

$$\begin{aligned}\vartheta&=\frac{U-U_0}{0.010\,\text{V}/{}^\circ\text{C}}\\&=\frac{0.72\,\text{V}-0.500\,\text{V}}{0.010\,\text{V}/{}^\circ\text{C}}\\&=22\,{}^\circ\text{C}\end{aligned}$$

Answer: $\vartheta=22\,{}^\circ\text{C}$, two significant figures as $0.72\,\text{V}$ has. Check: this is a normal room temperature, so the result is reasonable.


## [teksti] ex3: Exercise 3 · Level 2

A board with a $5.00\,\text{V}$ reference and a 10-bit converter ($0$ to $1023$) is connected to the sensor of exercise 2. The reading is $160$. (a) What is the voltage at the pin and what is the temperature? (b) What is the smallest change of temperature that the reading can show?


## [avattava] sol-ex3

Given: $U_\text{ref}=5.00\,\text{V}$, $1023$ steps, reading $160$, and the sensor of exercise 2. Asked: (a) $U$ and $\vartheta$, (b) the temperature change of one step.

Principle: the reading is proportional to the voltage, $\text{reading}=\dfrac{U}{U_\text{ref}}\cdot 1023$, so $U=\dfrac{\text{reading}}{1023}\,U_\text{ref}$. Then the sensor line of exercise 2 gives the temperature. One step in the reading is $U_\text{ref}/1023$ in voltage.

$$\begin{aligned}U&=\frac{160}{1023}\cdot 5.00\,\text{V}\\&=0.782\,\text{V}\\\vartheta&=\frac{0.782\,\text{V}-0.500\,\text{V}}{0.010\,\text{V}/{}^\circ\text{C}}\\&=28.2\,{}^\circ\text{C}\end{aligned}$$

$$\begin{aligned}\Delta U&=\frac{5.00\,\text{V}}{1023}\\&=4.89\,\text{mV}\\\Delta\vartheta&=\frac{4.89\,\text{mV}}{10\,\text{mV}/{}^\circ\text{C}}\\&=0.49\,\text{K}\end{aligned}$$

Answer: (a) $U=0.782\,\text{V}$ and $\vartheta=28.2\,{}^\circ\text{C}$; (b) $0.49\,\text{K}$. The data have three significant figures. A change of $1\,{}^\circ\text{C}$ is a change of $1\,\text{K}$. Check: $28\,{}^\circ\text{C}$ is a warm room or a sensor held in the hand, and a resolution of about half a degree is typical for a simple logger.


## [teksti] ex4: Exercise 4 · Level 2

In build B the light sensor is connected to $5.0\,\text{V}$ and the fixed resistor of $10\,\text{k}\Omega$ to ground. In bright light the sensor has a resistance of $2.0\,\text{k}\Omega$ and in the dark $100\,\text{k}\Omega$. Find the voltage at A0 in light and in the dark. The program turns the LED on when the voltage is below $2.5\,\text{V}$. In which case does the LED light?


## [avattava] sol-ex4

Given: $U=5.0\,\text{V}$, $R_2=10\,\text{k}\Omega$ (to ground), $R_1=2.0\,\text{k}\Omega$ in light and $100\,\text{k}\Omega$ in the dark, threshold $2.5\,\text{V}$. Asked: $U_\text{out}$ in both cases and the case where the LED lights.

Principle: the sensor ($R_1$) and the fixed resistor ($R_2$) are in series, so $U_\text{out}=U\,\dfrac{R_2}{R_1+R_2}$. The kilohms in the ratio cancel, so no conversion is needed.

$$\begin{aligned}U_\text{light}&=5.0\,\text{V}\cdot\frac{10\,\text{k}\Omega}{2.0\,\text{k}\Omega+10\,\text{k}\Omega}\\&=4.2\,\text{V}\end{aligned}$$

$$\begin{aligned}U_\text{dark}&=5.0\,\text{V}\cdot\frac{10\,\text{k}\Omega}{100\,\text{k}\Omega+10\,\text{k}\Omega}\\&=0.45\,\text{V}\end{aligned}$$

Answer: $4.2\,\text{V}$ in light and $0.45\,\text{V}$ in the dark, two significant figures as the data have. Only $0.45\,\text{V}$ is below $2.5\,\text{V}$, so the LED lights in the dark. Check: bright light gives a small $R_1$, so the voltage across $R_2$ is close to the supply voltage, and the dark gives a small voltage. The threshold lies between the two, as it should.


## [teksti] ex5: Exercise 5 · Level 3

A logger stores each reading as $2\,\text{bytes}$ and each time stamp as $4\,\text{bytes}$, so $6\,\text{bytes}$ in all. The board has $2000\,\text{bytes}$ of memory free. (a) The logger takes a reading every $30\,\text{s}$ for $2\,\text{h}$, including the one at the start. Does it fit in the memory? (b) How long can it log with the readings $30\,\text{s}$ apart? (c) How long with the readings $2\,\text{min}$ apart? Which interval would you choose to log the temperature of a cup cooling for $20\,\text{min}$, and why?


## [avattava] sol-ex5

Given: $6\,\text{bytes}$ per reading, $2000\,\text{bytes}$ free, intervals $30\,\text{s}$ and $120\,\text{s}$, a log of $2\,\text{h}$. Asked: (a) whether it fits, (b) and (c) the longest time.

Principle: the memory divided by the size of one reading gives the number of readings, $N$. A log of $N$ readings has $N-1$ intervals, so its length is $(N-1)\,\Delta t$. Units: $2\,\text{h}=7200\,\text{s}$.

$$\begin{aligned}N_a&=\frac{7200\,\text{s}}{30\,\text{s}}+1=241\\M&=241\cdot 6\,\text{bytes}\\&=1446\,\text{bytes}\end{aligned}$$

$$\begin{aligned}N_\text{max}&=\frac{2000\,\text{bytes}}{6\,\text{bytes}}\approx 333\\t_{30}&=(333-1)\cdot 30\,\text{s}\\&=9960\,\text{s}\approx 2.8\,\text{h}\\t_{120}&=(333-1)\cdot 120\,\text{s}\\&=39\,840\,\text{s}\approx 11\,\text{h}\end{aligned}$$

Answer: (a) $1446\,\text{bytes}$ is less than $2000\,\text{bytes}$, so it fits. (b) About $2.8\,\text{h}$. (c) About $11\,\text{h}$. The number of readings is a whole number, so it is rounded down. For a cup that cools in $20\,\text{min}$, the $30\,\text{s}$ interval gives $41$ readings, which is enough to see a curve, and a longer interval would give too few points. Check: a longer interval multiplies the time by the same factor, $4$, and $2.8\,\text{h}\cdot 4\approx 11\,\text{h}$.


## [teksti] ex6: Exercise 6 · Level 3

A team builds the light switch of build B. The reading at A0 is $1023$ both in bright light and when the sensor is covered. The LED never lights. Name two faults that could cause this. Which one check do you do first, and what does it tell you? What do you do with the other check?


## [avattava] sol-ex6

Given: the reading is stuck at $1023$, which means the voltage at A0 is about $5\,\text{V}$ in every condition. Asked: two possible faults and the first check.

Principle: in a divider the voltage at A0 follows the sensor only if current flows through both resistors to ground. A stuck reading means that A0 is joined to the supply, or that the path to ground is broken.

Fault 1: the fixed resistor is not connected to GND. No current flows, so A0 sits at the supply voltage whatever the sensor does. Fault 2: A0 is wired straight to $5\,\text{V}$, or the sensor is short-circuited. Then A0 is at the supply voltage as well.

First check: follow the wire from the fixed resistor to GND and press it in. This is the likelier fault, and it is one change. Then cover the sensor again. If the reading drops, fault 1 was the cause and the divider works.

The other check: if the reading is still $1023$, then, and only then, follow the wire from A0 to see whether it goes to the sensor and not to $5\,\text{V}$. Change one thing at a time. If you moved both wires together and the reading changed, you would not know which one was wrong. Check: the LED stays off because the program lights it only when the reading is below the threshold, and $1023$ is above it, so the LED is not the fault.


# STAGE Wrap-up


## [lista] wrapup: Wrap-up: Mission Log entry

_$10\,\text{min}$. Write your entry in your notebook. Keep your test log and the block diagram with it. Nothing on this page saves or sends what you write. If there is time, show your build to a partner and ask one question._

- What did I build, and did it pass its test? Two sentences, with numbers and units.
- What was the hardest fault, and how did I find it? One sentence with “because”.
- What would I change, and which part of my Mission Project could use this system? One sentence.

## [lista] exit: Check yourself

_Answer in your notebook in one sentence each, then open the answers ($4\,\text{min}$)._

- Name the input, the process and the output of build B.
- A voltage divider has $R_1=10\,\text{k}\Omega$ to the supply and $R_2=10\,\text{k}\Omega$ to ground, on $5.0\,\text{V}$. What is the voltage between them?
- Why do you change only one thing at a time when you look for a fault?

## [avattava] sol-check

1. The input is the light sensor (with the fixed resistor), the process is the program that compares the reading with the threshold, and the output is the LED.

2. The two resistors are equal, so the voltage divides in half:

$$\begin{aligned}U_\text{out}&=U\,\frac{R_2}{R_1+R_2}\\&=5.0\,\text{V}\cdot\frac{10\,\text{k}\Omega}{20\,\text{k}\Omega}\\&=2.5\,\text{V}\end{aligned}$$

This is half of the supply, as it should be when the resistances are equal.

3. If you change two things and the fault goes away, you do not know which change fixed it. If the fault stays, you do not know whether one of the changes made something else worse. One change per test gives a clear cause.


## [teksti] project: How this lesson feeds your project

The build is the first working part of a Mission Project. If your project needs a measurement, a switch or a log, such as a temperature in a habitat model or the light level in a satellite model, you have now done it once. Your test log and block diagram can go into your project documents, and a clear graph or photo can become a figure in your magazine article.


## [teksti] next: Next steps

After this lesson you have seen the four missions, met your team and tried the toolkit. Lesson 6 is where you choose a Mission Project and write its proposal. Bring your block diagram and the question: what is the smallest version of my idea that I could build and test?


## [teksti] sources: Sources

This lesson uses no outside data and cites no page. The sensor values and the example readings are for practice and are given in the text; for a real part, use the data sheet that comes with it. Ohm's law and the voltage divider are standard physics.
