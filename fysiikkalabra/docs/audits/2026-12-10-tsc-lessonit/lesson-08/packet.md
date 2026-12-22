# Review packet: Lesson 8 · Engineering Lab II: Test (71.10h)

You review the whole page `transatlantic-lesson-8.html` (source `jaksot/transatlantic/lessons/lesson-08.json`). Course: ENA/FY Transatlantic Space Camp, students 16-19, English only (non-native speakers), 75-minute lesson: input 10 / work 55 / wrap-up 10 min (blueprint: run the test plan, record data and failures, one-table test template, short update to the partner team). Lessons 2, 4, 5 are the models. House rules: no promises, no names, no logos, no student-data collection, safety first, values with units in LaTeX, decimal point, model solution for every exercise. One outside source was opened and read: the NASA page linked in Sources (38 km, Mach 1.8, filled in under 0.4 s, load about 85 % above the expected Mars load; the 300 kN in Exercise 4 is the rounded 67,000 lbf of that page). All other readings are made-up example values, labelled so. Figure: `jaksot/transatlantic/kuvat/l08-repeat-readings.svg`.

Screenshots: `after-390-NN.png`, `after-1280-NN.png` in this folder (1800 px tiles, every closed box opened).

Report format: VERDICT PASS or FAIL, then Major / Minor findings with block id and one line of evidence.

---


## [teksti] question: Essential question

Does our solution actually work?


## [kuva] fig-repeat: 

ALT: A number line of temperature from 20.5 to 23 degrees Celsius with five pink dots at 21.0, 21.5, 21.5, 22.0 and 22.5. A bracket over the dots is labelled range 1.5 kelvin, and a dashed line at 21.7 is labelled mean 21.7 degrees Celsius.
CAPTION: Figure 1. Five repeated readings of the same thing. The mean is the middle of the dots and the range is how far they spread. The graph is drawn for this course; the readings are example values.

## [lista] objectives: Learning objectives

_By the end of this lesson you can:_

- plan a fair test of your prototype: one thing changed, everything else kept the same, and a pass criterion set before you start;
- repeat a measurement and give its mean and its range, with units;
- record what happens, including every failure, in a test table;
- write a short project update in English and ask your partner team one question.

## [kappale] question-2: 

Today your team tests the prototype you built in Lesson 7. The lesson takes $75\,\text{min}$: $10\,\text{min}$ of input (this part of the page), then $55\,\text{min}$ of work and $10\,\text{min}$ of wrap-up. A test that fails is not a bad result. It tells you what to improve, and engineers write failures down just as carefully as successes.


## [lista] activities: Today's activities

_Input · $10\,\text{min}$. Your task for this part: decide what your team will change in its test and what it will keep the same._

- Read what makes a test fair and why you repeat a measurement ($5\,\text{min}$).
- Read how NASA tested a parachute, and look at the test plan and the test table ($5\,\text{min}$).

## [lista] concepts: Key concepts

_Six ideas carry the lesson._

- A fair test changes one thing and keeps everything else the same.
- One reading can be luck. Repeat the test at least five times and give the mean and the range.
- The mean is the sum of the readings divided by how many there are. The range is the largest reading minus the smallest.
- A measuring tool cannot show a change smaller than its resolution.
- A pass criterion is written before the test, so the result cannot change it.
- A failure is data. Record what happened, when and what you changed.

## [taulukko] vocabulary: Key vocabulary

| Word | What it means | Example |
| test | a trial that shows whether something works | We test whether the rover climbs the ramp. |
| fair test | a test where only one thing is changed | The cups must hold the same amount of water. |
| variable | a quantity that can change in a test | The material is the variable we change. |
| repeat | to do the same test again in the same way | We repeat the test five times. |
| reading | one value from a measurement | The first reading was $21.5\,{}^\circ\text{C}$. |
| mean | the sum of the readings divided by their number | The mean of the five readings is $21.7\,{}^\circ\text{C}$. |
| range | the largest reading minus the smallest | The range is $1.5\,\text{K}$. |
| resolution | the smallest change a tool can show | The thermometer has a resolution of $1\,\text{K}$. |
| repeatable | giving nearly the same result each time | The test is repeatable: the range is small. |
| pass criterion | the result that counts as success, written before the test | The rover passes if it reaches the top in under $10\,\text{s}$. |
| failure | a try in which something does not work | Failure: the wheel slipped on the ramp. |
| margin | the extra strength or safety above what is expected to be needed | The parachute was tested with a large margin. |

## [teksti] fair: What makes a test fair?

A test asks: does the prototype do what we want? To answer it you change one thing, the variable, and watch what happens to one result. Everything else stays the same. If two prototypes are tested on different ramps, with different batteries, you do not know which difference caused the result.

Before you start, write down what you change, what you keep the same and what you measure. In Lesson 2 you did this when you compared three materials with the same amount of warm water.


## [teksti] repeat: Why repeat, and what to report

One reading can be wrong: a hand shakes, a wire moves, the timer starts late. So repeat the test at least five times in the same way. Figure 1 shows five readings of one temperature. The mean tells you the middle, and the range tells you how far the readings spread. A small range means the test is repeatable.


## [kappale] mean-f: 

$$x_\text{mean}=\frac{x_1+x_2+\dots+x_n}{n}$$


## [kappale] range-f: 

$$\text{range}=x_\text{max}-x_\text{min}$$


## [kappale] mean-2: 

Here $x_1,\dots,x_n$ are the $n$ readings, $x_\text{max}$ is the largest and $x_\text{min}$ the smallest. For Figure 1 the sum is $108.5\,{}^\circ\text{C}$ and $n=5$, so $x_\text{mean}=21.7\,{}^\circ\text{C}$. The largest reading is $22.5\,{}^\circ\text{C}$ and the smallest $21.0\,{}^\circ\text{C}$, so the range is $1.5\,\text{K}$.


## [teksti] resolution: Can your tool see the change?

Every tool has a resolution. A thermometer with marks every $1\,\text{K}$ cannot show that one design is $0.2\,\text{K}$ warmer than another. Before you test, check that the change you expect is larger than the resolution and larger than the range of your repeated readings. If it is not, the test cannot tell the designs apart. Make the change bigger, or choose a better tool.


## [teksti] nasa: Example: a parachute for Mars

Before Perseverance landed on Mars, NASA tested the parachute design in the air over Earth. Three test flights between October 2017 and September 2018 carried a parachute on a sounding rocket and opened it at high speed. On the third flight the parachute opened at a height of $38\,\text{km}$ and at Mach $1.8$, and it filled in less than half a second. It survived a load that NASA reports as about $85\,\%$ higher than the load expected at Mars. Testing above what you expect to need gives a margin: if the test is harder than the real job, a pass means more.


## [taulukko] template: Test plan

_Copy this table into your notebook. It is the only template you need today._

| Row | What to write |
| Question | What do we want to know? (one sentence) |
| What we change | The one variable (for example the material, the angle, the light) |
| What we keep the same | Three things (for example the amount of water, the ramp, the battery) |
| What we measure | The quantity, the tool, the unit and the resolution |
| How many repeats | At least $5$ |
| Pass criterion | The result that counts as success, with a number and a unit |
| Result | The mean and the range, and pass or not pass |

## [taulukko] language: English for testing

_Use these frames in your table and in your update._

| Purpose | Frame |
| Say what you change | “We change the …, and we keep the … the same.” |
| Compare with what you expected | “We expected …, but we got … .” |
| Describe the spread | “The readings varied between … and …, so the range is … .” |
| Report a failure | “The test failed when … . We think the cause is … .” |
| Ask a partner | “How did you measure …? Could you tell us what you kept the same?” |

## [lista] work-activities: Today's activities, part 2: work

_Work · $55\,\text{min}$. Your task for this part: find out whether your prototype passes the test you wrote before you began._

- Read the safety rules, collect your prototype and tools, and write the test plan ($10\,\text{min}$).
- Run the test at least five times and fill the test record ($25\,\text{min}$).
- Look at your failures, change one thing and test again ($10\,\text{min}$).
- Write the project update for your partner team ($10\,\text{min}$).

## [teksti] predict: Predict first

Before you test, write one sentence in your notebook: “I predict that the prototype will [result], because [reason].” Add the number you expect, for example “the mean time will be about $9\,\text{s}$”. A wrong prediction that you can explain teaches you something about your design.


## [lista] equipment: What you need

- Your prototype or simulation from Lesson 7, and the tools your teacher gives for measuring (for example a thermometer, a stopwatch, a ruler or a multimeter set to volts).
- A notebook for the test plan, the test record and the failure notes.
- A phone or camera to take one picture of the prototype. Take the picture of the object only, with no people in it.
- Your teacher tells you the channel your school uses to share the update with the partner team.

## [lista] safety: Safety first

_Read this before you start a test._

- Test only the prototype you built in Lesson 7, with the parts and the supply your teacher gave you: USB or batteries, at most $5\,\text{V}$. Never use the mains.
- Disconnect the power before you change a wire. Connect it again only when your partner has checked the wiring.
- If you use water, use warm water only, never boiling, and wipe up spills at once.
- Tests that move, drop or launch something are done where your teacher says, with other people standing clear.
- If a part gets hot, makes a smell or smokes, unplug it and tell your teacher.
- Follow the safety rules of your school. If you are not sure, ask before you start.

## [teksti] plan: Step 1 · Write the plan

Fill the first six rows of the test plan. Check three things before you move on. Do you change only one thing? Is the change you expect bigger than the resolution of your tool? Can another team repeat your test from your table alone? Write the pass criterion now. If you write it after you see the result, it is not a test.


## [taulukko] record: Test record

_Copy the table into your notebook. Add rows if you do more than five tries._

| Try | Reading (with unit) | What happened, what failed |
| $1$ |  |  |
| $2$ |  |  |
| $3$ |  |  |
| $4$ |  |  |
| $5$ |  |  |

## [teksti] run: Step 2 · Run the test

Run the test in the same way every time. Write each reading as soon as you have it, before you do the next try. If something goes wrong in a try, do not delete it: write what happened in the last column. Then work out the mean and the range from your readings and write them in the plan.


## [taulukko] failures: Failure log

_Change one thing, test again and write it down. Your failures belong in the report._

| What you see | Likely cause | What to change (one thing) |
| The readings jump about | A loose wire or a moving part | Fix the wire or hold the part still, then repeat |
| Nothing changes in any try | The tool cannot see the change | Make the change bigger or use a tool with a finer resolution |
| The first try is different from the rest | The set-up was not ready | Wait until the prototype is steady, then repeat |
| The result depends on who does the test | The method is not the same each time | Write the steps in the plan and follow them |
| The prototype breaks | A weak part or too much load | Strengthen that part, then test again |

## [teksti] read-result: Step 3 · What does the result show?

Write two or three sentences. Start with the answer to your question, then the evidence from your table, then what you will improve. A frame: “Our prototype [passed / did not pass] the test. The mean was [value with unit] and the range was [value with unit]. The biggest problem was [failure]. Next we will [change].”

If your range is as large as the difference you wanted to see, say so. You cannot yet tell whether the change helped. Lesson 9 is about this kind of question.


## [teksti] update: Step 4 · Project update for your partner team

Write three to five sentences and add one picture of your prototype. Say what you built, what you tested, what you found and what failed. End with one question for your partner team, for example how they measured or what they kept the same. A frame: “We built [prototype]. We tested [question] by changing [variable]. The mean was [value] and the range was [value]. One problem was [failure]. How do you [question]?”

If your teacher has a call with the partner team in this lesson, give the update there. If not, your teacher sends it through the school's channel. This page does not send or save anything; the update stays in your notebook until your teacher shares it.


## [lista] further: Go further (optional)

_If you finish early, choose one._

- Do the test again with a different value of the variable. Do the two ranges overlap?
- Find the part of your prototype that failed most often and write one sentence on how to make it stronger.
- Ask your teacher whether your partner team can run the same test so that you can compare your results.

## [teksti] challenge: Engineering challenge: a test another team can repeat

Give your test plan to a team that did not write it. They run your test from your table only. Their mean and range should be close to yours. If they are not, find out what your table left out: a missing step, a thing that was not kept the same, a tool with the wrong resolution. Fix the table and try again.


## [taulukko] challenge-criteria: What a good test report shows

| Part | Good evidence |
| Plan | One variable changed, three things kept the same, a pass criterion with a number and a unit |
| Data | At least five readings with units, the mean and the range |
| Failures | Each failure recorded with what happened and one change |
| Conclusion | Pass or not pass, with the mean and the range as evidence |
| Update | Three to five sentences, one picture and one question |

## [lista] challenge-steps: Challenge steps

_$10\,\text{min}$ of your work time if you have it; otherwise do it in the next lesson._

- Swap test plans with another team and run their test without asking questions.
- Compare your mean and range with theirs.
- Write in one sentence what the plan was missing, and correct the plan.

## [teksti] ex1: Exercise 1 · Level 1

_Write your work in your notebook, symbols first and then numbers with units. Open a solution only after you have tried._

A team times a small rover on a ramp five times. The times are $12.4\,\text{s}$, $12.9\,\text{s}$, $12.1\,\text{s}$, $12.6\,\text{s}$ and $12.4\,\text{s}$. What are the mean time and the range?


## [avattava] sol-ex1: Show solution to exercise 1


## [teksti] : 

Given: five times, $12.4$, $12.9$, $12.1$, $12.6$ and $12.4\,\text{s}$. Asked: the mean time $t_\text{mean}$ and the range.

Principle: the mean is the sum divided by the number of readings, and the range is the largest minus the smallest. No unit conversion is needed. The five times add up to $62.4\,\text{s}$.


## [kappale] : 

$$\begin{aligned}t_\text{mean}&=\frac{t_1+\dots+t_5}{5}\\&=\frac{62.4}{5}\,\text{s}\\&=12.5\,\text{s}\end{aligned}$$


## [kappale] : 

$$\begin{aligned}\text{range}&=t_\text{max}-t_\text{min}\\&=12.9\,\text{s}-12.1\,\text{s}\\&=0.8\,\text{s}\end{aligned}$$


## [teksti] : 

Answer: the mean is $12.5\,\text{s}$ and the range is $0.8\,\text{s}$. Check: the mean lies between the smallest and the largest reading, and the readings differ by less than $1\,\text{s}$, so the result is reasonable.


## [teksti] ex2: Exercise 2 · Level 1

A logger reads a sensor with a $10$-bit converter on a $5.00\,\text{V}$ range, so the voltage is given in $1023$ steps. The sensor output rises by $10\,\text{mV}$ for every $1\,\text{K}$. What is the smallest temperature change that the logger can show? Is it enough to see a change of $0.2\,\text{K}$?


## [avattava] sol-ex2: Show solution to exercise 2


## [teksti] : 

Given: $U_\text{ref}=5.00\,\text{V}$, $1023$ steps, and a slope of $10\,\text{mV}$ per kelvin. Asked: the smallest temperature change $\Delta\vartheta$ that one step shows.

Principle: one step is the whole range divided by the number of steps. Dividing one step by the slope gives the temperature change it stands for. Units: $10\,\text{mV}=0.010\,\text{V}$.


## [kappale] : 

$$\begin{aligned}\Delta\vartheta&=\frac{U_\text{ref}/1023}{0.010\,\text{V/K}}\\&=\frac{5.00\,\text{V}/1023}{0.010\,\text{V/K}}\\&=\frac{0.00489\,\text{V}}{0.010\,\text{V/K}}\\&=0.49\,\text{K}\end{aligned}$$


## [teksti] : 

Answer: the smallest change is $0.49\,\text{K}$, so a change of $0.2\,\text{K}$ is smaller than one step and the logger cannot show it. Check: one step is about $4.9\,\text{mV}$, which is about half of $10\,\text{mV}$, so about half a kelvin is right.


## [teksti] ex3: Exercise 3 · Level 2

A team compares two ways of wrapping a cup of warm water. The wool cup holds $200\,\text{mL}$ and stands in the classroom. The foil cup holds $150\,\text{mL}$ and stands by the window. The team reads each cup once after $10\,\text{min}$. Give three reasons why the test is not fair and say how to repair each one.


## [avattava] sol-ex3: Show solution to exercise 3


## [teksti] : 

Principle: a fair test changes only one variable, here the wrapping, and keeps everything else the same. It also repeats the measurement.

1. The amounts of water differ ($200\,\text{mL}$ and $150\,\text{mL}$). A smaller amount cools faster. Repair: use the same amount in both cups.

2. The places differ (classroom and window). The surroundings are at different temperatures. Repair: put both cups side by side.

3. Each cup is read only once. One reading can be luck. Repair: repeat the test at least five times and give the mean and the range.

Answer: after the repairs only the wrapping differs, so a difference in the result can be put down to the wrapping. Check: each repair removes one difference between the cups other than the wrapping.


## [teksti] ex4: Exercise 4 · Level 2

In the third test flight, NASA's parachute for Perseverance survived a load of about $300\,\text{kN}$. NASA reports that this was about $85\,\%$ higher than the load expected at Mars. What load did NASA expect at Mars? Why test with a higher load?


## [avattava] sol-ex4: Show solution to exercise 4


## [teksti] : 

Given: the tested load $F_\text{test}\approx300\,\text{kN}$, which is $85\,\%$ higher than the expected load $F_\text{exp}$. Asked: $F_\text{exp}$.

Principle: $85\,\%$ higher means $F_\text{test}=F_\text{exp}\cdot(1+0.85)$. Solve for $F_\text{exp}$ first.


## [kappale] : 

$$\begin{aligned}F_\text{exp}&=\frac{F_\text{test}}{1+0.85}\\&=\frac{300\,\text{kN}}{1.85}\\&=160\,\text{kN}\end{aligned}$$


## [teksti] : 

Answer: about $160\,\text{kN}$, two significant figures as $85\,\%$ has. Check: $1.85\cdot160\,\text{kN}=296\,\text{kN}$, which is close to $300\,\text{kN}$.

A test above the expected load gives a margin. If the parachute survives more than the real job needs, a small error in the expected load will not make it fail.


## [teksti] ex5: Exercise 5 · Level 2

A team tests two designs of a rover on a ramp, five tries each. Design 1: $8.2$, $8.6$, $8.0$, $8.4$ and $8.3\,\text{s}$. Design 2: $7.9$, $8.5$, $8.1$, $8.8$ and $8.2\,\text{s}$. Find the mean and the range of each design. Which design is faster, and which is more repeatable?


## [avattava] sol-ex5: Show solution to exercise 5


## [teksti] : 

Given: five times for each design. Asked: the mean and the range of each, and a conclusion.

Principle: mean $=$ sum$/n$ and range $=$ largest $-$ smallest. All times are in seconds.


## [kappale] : 

$$\begin{aligned}t_{1,\text{mean}}&=\frac{8.2+8.6+8.0+8.4+8.3}{5}\,\text{s}\\&=\frac{41.5}{5}\,\text{s}\\&=8.30\,\text{s}\end{aligned}$$


## [kappale] : 

$$\begin{aligned}t_{2,\text{mean}}&=\frac{7.9+8.5+8.1+8.8+8.2}{5}\,\text{s}\\&=\frac{41.5}{5}\,\text{s}\\&=8.30\,\text{s}\end{aligned}$$


## [kappale] : 

$$\begin{aligned}\text{range}_1&=8.6\,\text{s}-8.0\,\text{s}=0.6\,\text{s}\\\text{range}_2&=8.8\,\text{s}-7.9\,\text{s}=0.9\,\text{s}\end{aligned}$$


## [teksti] : 

Answer: both means are $8.30\,\text{s}$, so the test does not show that one design is faster. Design 1 has the smaller range ($0.6\,\text{s}$ against $0.9\,\text{s}$), so it is more repeatable. Check: the sums are equal, so the means must be equal.


## [teksti] ex6: Exercise 6 · Level 3

A team tests a small solar cell under a lamp. Five readings of the voltage are $1.8\,\text{V}$, $2.1\,\text{V}$, $1.9\,\text{V}$, $2.0\,\text{V}$ and $2.0\,\text{V}$. The pass criterion written before the test was “at least $1.9\,\text{V}$ on average”. Decide whether the cell passed, and write a project update of three to five sentences with one question for the partner team.


## [avattava] sol-ex6: Show solution to exercise 6


## [teksti] : 

Given: five readings and the criterion $U_\text{mean}\ge1.9\,\text{V}$. Asked: pass or not pass, and an update.

Principle: compare the mean, not one reading, with the criterion set before the test. No conversion is needed.


## [kappale] : 

$$\begin{aligned}U_\text{mean}&=\frac{1.8+2.1+1.9+2.0+2.0}{5}\,\text{V}\\&=\frac{9.8}{5}\,\text{V}\\&=2.0\,\text{V}\end{aligned}$$


## [kappale] : 

$$\text{range}=2.1\,\text{V}-1.8\,\text{V}=0.3\,\text{V}$$


## [teksti] : 

Answer: the mean is $2.0\,\text{V}$, two significant figures as the readings have, so the cell passed. One reading ($1.8\,\text{V}$) was below the criterion, but the criterion is about the mean. Check: $2.0\,\text{V}\ge1.9\,\text{V}$.

Example update: “We built a small solar cell. We tested whether it gives at least $1.9\,\text{V}$ under a lamp, five times in the same place. The mean was $2.0\,\text{V}$ and the range was $0.3\,\text{V}$, so it passed. One reading was low, and we think the lamp moved. How do you keep your light the same each time?”


## [lista] wrapup: Wrap-up: Mission Log entry

_$7\,\text{min}$. Write your entry in your notebook. Keep your test plan, the test record and the failure notes with it. Nothing on this page saves or sends what you write. If there is time, show your result to a partner and ask one question._

- What did we test and did the prototype pass? Two sentences, with the mean, the range and units.
- What was the biggest failure, and what did we change? One sentence with “because”.
- What did we ask our partner team, and what do we test next? One sentence.

## [lista] exit: Check yourself

_Answer in your notebook in one sentence each, then open the answers ($3\,\text{min}$)._

- Name two things you keep the same in a fair test of two prototypes.
- Four readings are $5.0$, $5.4$, $5.2$ and $5.4\,\text{s}$. What are the mean and the range?
- Why is the pass criterion written before the test?

## [avattava] sol-check: Show answers to the check questions


## [teksti] : 

1. For example the amount of material or water and the place where you test. The tool, the starting state and the steps are other good answers.

2. The sum is $21.0\,\text{s}$ and there are four readings:


## [kappale] : 

$$\begin{aligned}t_\text{mean}&=\frac{5.0+5.4+5.2+5.4}{4}\,\text{s}\\&=\frac{21.0}{4}\,\text{s}\\&=5.3\,\text{s}\end{aligned}$$


## [kappale] : 

$$\text{range}=5.4\,\text{s}-5.0\,\text{s}=0.4\,\text{s}$$


## [teksti] : 

3. If you write the criterion after you see the result, you can set it to fit the result, and then every test passes. A criterion set first makes the result an honest answer to the question.


## [teksti] project: How this lesson feeds your project

The test plan, the test record and the failure notes are the first evidence of your Mission Project. A clear table or a photo of a failure can go into your project documents, and the mean and the range can become a figure or a sentence in your magazine article. Lesson 9 shows you how to graph and compare this kind of data.


## [teksti] next: Next steps

In Lesson 9 you organise your data, draw a graph, name two sources of error and write the results paragraph. Bring your test record and the question: what does my evidence tell me, and what does it not?


## [linkit] sources: Sources

_The NASA values in the text and in Exercise 4 are read from this NASA page. The readings in the figure and in the exercises are made-up example values for practice. The mean and the range are standard school mathematics._

- NASA: Third ASPIRE test confirms Mars 2020 parachute a go https://www.nasa.gov/missions/mars-2020-perseverance/third-aspire-test-confirms-mars-2020-parachute-a-go/