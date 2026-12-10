# Review packet: Lesson 6 · Mission Design (71.10f)

You review the whole page `transatlantic-lesson-6.html` (source `jaksot/transatlantic/lessons/lesson-06.json`). Course: ENA/FY Transatlantic Space Camp, students 16-19, English only (non-native speakers), 75-minute lesson: input 20 / work 45 / wrap-up 10 min (blueprint section 3: choose a Mission Project; complete the 8-part Mission Proposal; compare one well-scoped and one over-ambitious example; the proposal is one page). Lesson 2 (`lesson-02.json`) and lessons 4 and 5 are the models and passed their reviews. House rules: no promises, no names, no logos, no student-data collection (writing stays in the notebook or the school's own tool), safety first (warm water at most 50 degC, low voltage, no mains), values with units in LaTeX, decimal point, a model solution for every exercise. There is no hardware experiment today. No outside source is cited: all numbers are example data written for the course (page says so); the only physics formula is P = kA dT/d as in lesson 2; the 12 project questions come from the Mission Projects page. Figures drawn for the course: `kuvat/l06-problem-to-plan.svg`, `kuvat/l06-variables.svg`.

Screenshots: `after-390-NN.png` and `after-1280-NN.png` in this folder (consecutive 1800 px tiles of the whole page with every closed box opened).

Round 2: fixes since round 1 (reports `*-round1.md` in this folder): both figures redrawn with larger type and a vertical layout; ex5 now has one dependent variable; sol-ex4 check wording; sol-ex3 states the braking assumption. Read the round-1 reports to see what was asked.

Report format: first line VERDICT: PASS or FAIL, then findings Major / Minor with the block id and one line of evidence each. Science: every number, formula and model solution. Pedagogy: can a 16-19-year-old finish the proposal in the 45 min work part, is the scoped/over-ambitious comparison clear, are the model solutions complete. Visual/editorial: screenshots, the two figures, tables, English, spelling. Write your report to the file named in your task.

---


# STAGE Start


## [teksti] question: Essential question

How do we turn a real-world problem into a research project?


## [kuva] fig-flow: 

ALT: A row of five boxes joined by arrows: problem (who needs what), question (one measure), hypothesis (with a reason), design (a sketch) and test plan (runs and time). A dashed arrow runs from the test plan back to the start with the words too big, shrink it and check again.
CAPTION: Figure 1. A project is planned in five steps, and a plan that is too big goes round the dashed loop until it is small enough. The schematic is drawn for this course.


## [lista] objectives: Learning objectives

_By the end of this lesson you can:_

- turn a problem and a user need into one research question that a measurement can answer;
- name the independent, dependent and controlled variables of a test and write a hypothesis with a reason;
- count the runs and the minutes of a test and shrink a project that is too big;
- complete a one-page Mission Proposal with its eight parts and check another team's proposal.

## [kappale] question-2: 

Today you choose a Mission Project and write its proposal. The proposal is your plan for lessons 7 and 8, where you build and test. The lesson takes $75\,\text{min}$: $20\,\text{min}$ of input (this part of the page), then $45\,\text{min}$ of work and $10\,\text{min}$ of wrap-up. You write in your notebook or in the school's own document tool. Nothing on this page saves or sends what you write.


## [lista] activities: Today's activities

_Input · $20\,\text{min}$. Your task for this part: learn what a good research question and a small enough test look like._

- Read how a problem becomes a question and how to keep a test fair ($8\,\text{min}$).
- Read how to write a hypothesis and how to count the work of a test ($7\,\text{min}$).
- Compare a proposal that fits with one that is too big ($5\,\text{min}$).
- Then work, $45\,\text{min}$: choose a project, write the proposal and check another team's. Wrap up, $10\,\text{min}$: write your Mission Log entry.

## [lista] concepts: Key concepts

_Five ideas carry the lesson._

- A project starts with a user and a need, not with a gadget.
- A research question names one thing you change and one thing you measure.
- A hypothesis says what you expect and why. It may be wrong, and a wrong one still teaches you something.
- A fair test changes one variable and keeps the others the same.
- A good project is small enough to finish: count the runs and the minutes.

# STAGE Learn


## [taulukko] vocabulary: Key vocabulary

| Word | What it means | Example |
|---|---|---|
| problem | something that does not work well for a person or a group | A habitat loses heat at night. |
| user | the person or group who has the problem | The crew of a Moon habitat is the user. |
| need | what would help the user | The crew needs warm rooms that use little energy. |
| research question | a question that a measurement can answer | How does the wall material change how fast a cup of water cools? |
| hypothesis | a prediction with a reason; it can turn out wrong | Foam keeps water warmest, because it holds still air. |
| independent variable | the one thing you change on purpose | The wall material. |
| dependent variable | what you measure to see the effect | The temperature drop in $10\,\text{min}$. |
| controlled variable | something you keep the same so that the test is fair | The start temperature of the water. |
| scope | how much work a project needs | Nine runs is a small scope; $120$ runs is too big. |
| run | one complete test of one setting | One cup cools for $10\,\text{min}$. |
| prototype | a first working version that you test and improve | A cup wrapped in foam is a prototype of a wall. |
| milestone | a small goal with a day on which you check it | By lesson 8 the first test is done. |
| feasible | possible with the time, equipment and skills you have | A test that fits in $55\,\text{min}$ is feasible. |

## [teksti] problem: From a problem to a research question

Engineers start with a person who has a problem, not with a gadget. The user is that person, the need is what would help, and the project is a way to meet the need. Example: the crew of a Moon habitat is the user, and warm rooms that use little energy are the need. That is still too big to test.

A research question makes it small. It names one thing you change and one thing you measure, and a measurement can answer it: “How does the wall material change how fast a cup of warm water cools in $10\,\text{min}$?” The table shows weak questions and stronger ones.


## [taulukko] question-test: Weak and strong questions

| Weak question | What is wrong | Stronger question |
|---|---|---|
| How can we make a good habitat? | It names no measurement and no user. | How does the wall material change how fast a cup of warm water cools in $10\,\text{min}$? |
| Does AI make mission control better? | “Better” has no number. | How many of $10$ injected faults in a given data set does a fixed threshold find? |
| Build a rover that saves people. | It is an order, not a question, and “saves” cannot be measured. | How many collisions does a slow rover have in $10$ runs for each of three distance thresholds? |

## [teksti] variables: Variables and a fair test

A test is fair when only one thing changes. The thing you change on purpose is the independent variable. What you measure to see the effect is the dependent variable. Everything else that you keep the same is a controlled variable. If two things change at once, you cannot tell which one caused the result.


## [kuva] fig-vars: 

ALT: Two boxes joined by an arrow: on the left, you change the material (the independent variable); on the right, you measure the temperature drop (the dependent variable). Below them a wide box says that you keep the same the start temperature, the water volume, the lid and the layer thickness (the controlled variables).
CAPTION: Figure 2. The three kinds of variable in the cooling test. The schematic is drawn for this course.


## [teksti] hypothesis: A hypothesis has a reason

A hypothesis is a prediction with a reason: “If I [change], then [measurement] will [rise, fall or stay the same], because [reason].” The reason comes from physics. Example: “If I wrap the cup in foam, the water will cool less than in cardboard, because foam holds still air and air conducts heat badly.” In lesson 2 the heat power through a wall is:


## [kappale] hyp-f: 

$$P=\frac{kA\,\Delta T}{d}$$


## [kappale] hyp-2: 

Here $P$ is the heat power, $k$ the thermal conductivity of the material, $A$ the area, $\Delta T$ the temperature difference and $d$ the thickness of the wall. A smaller $k$ or a larger $d$ gives a smaller $P$. A hypothesis can be wrong. If the foam does worse than you expected, you have learned something real, and your report says so.


## [teksti] plan: Design, prototype and plan

Engineering design is a loop: sketch an idea, build a first version, test it and improve it. The first version is a prototype, and the smallest one that can be tested is the best one to start with. A project plan splits the work into tasks, says who does each one and gives each a day on which you check it. The next lessons already have a job for your project.


## [taulukko] path: Where your proposal is used

| Lesson | You | Your proposal must already say |
|---|---|---|
| 7 · Build | build the first version | the sketch and the materials |
| 8 · Test | run the test and record the data | the testing plan and the pass criterion |
| 9 · Data | graph and explain your data | what you record and in which unit |
| 12 · Improve | change the design and test again | what counts as better |
| 16 · Summit | pitch the project | the problem and the user |

## [teksti] scope: Is it small enough?

Count the work before you start. The number of runs is the number of settings times the number of repeats. A round is all the runs that you can do at the same time, and the time is the number of rounds times the minutes of one round:


## [kappale] scope-f: 

$$\begin{aligned}\text{runs}&=\text{settings}\cdot\text{repeats}\\\text{rounds}&=\frac{\text{runs}}{\text{runs at once}}\\\text{time}&=\text{rounds}\cdot t_\text{round}\end{aligned}$$


## [teksti] scope-2: Counting the example

The test of lesson 8 has about $55\,\text{min}$. Example: three materials and three repeats are $9$ runs. With three cups at once that is $3$ rounds. A round is $10\,\text{min}$ of cooling and $3\,\text{min}$ to refill, so $t_\text{round}=13\,\text{min}$ and the time is $3\cdot 13\,\text{min}=39\,\text{min}$. That fits.

Six materials, four thicknesses and five repeats are $120$ runs. That is $40$ rounds and $40\cdot 13\,\text{min}=520\,\text{min}$. That does not fit. Your teacher tells you how many cups and thermometers or sensors your group has.


## [taulukko] example-good: A proposal that fits

_This example is written for the course, it is not student work, and its numbers are example data. Notice that every part answers a question that the next lesson needs._

| Part | Example |
|---|---|
| 1 · The problem | A habitat loses heat to the cold outside, and heating costs energy. The user is a crew that needs warm rooms for little energy. |
| 2 · Research question | How does the wall material (foam, wool or cardboard) change the temperature drop of $200\,\text{mL}$ of warm water in a closed cup in $10\,\text{min}$? |
| 3 · Scientific background and hypothesis | Heat leaves through the wall by conduction, $P=kA\Delta T/d$. If I wrap the cup in foam, the water will cool least, because foam holds still air and air conducts heat badly. |
| 4 · Proposed solution | Three identical cups with lids, each wrapped in one layer of one material. All layers have the same thickness. |
| 5 · Sketch or model | A labelled drawing of a cup in cross-section: lid, probe, water and layer, with the thickness of the layer in $\text{mm}$. |
| 6 · Required materials | Three cups with lids, three thermometers or sensors, foam, wool and cardboard sheets, warm water, a timer and a tray. |
| 7 · Testing plan | Independent variable: the material ($3$ settings). Dependent variable: the temperature drop in $10\,\text{min}$, in $\text{K}$. Controlled: start temperature, volume, lid and thickness. Three repeats make $9$ runs, and three cups at once make $3$ rounds of $13\,\text{min}$, which is $39\,\text{min}$. It passes if the three repeats of one material differ by less than $1\,\text{K}$. |
| 8 · Team responsibilities | One person prepares the cups, one keeps the time and one records the readings. Everybody draws the graph of one material. The roles change in the second round. |

## [taulukko] example-big: A proposal that is too big

_Compare these three sentences with the example above. A project can be exciting and still too big._

| What it says | What is wrong | A smaller version |
|---|---|---|
| Build a model Mars base with heating, power, air recycling and plants, and show that people could live in it. | There is no measurable question. Four systems change at once. A school cannot make Mars conditions, and plants grow too slowly for the course. | Pick one need, keeping heat in, and ask the cooling question of the example above. |
| Test six materials in four thicknesses with five repeats. | That is $120$ runs, about $520\,\text{min}$ with three cups at once. | Three materials, one thickness and three repeats: $9$ runs and $39\,\text{min}$. |
| Show that the best wall is the best in every situation. | “Every situation” can never be tested. One test gives a result for one set-up. | Claim only what the data show: “In this test, foam kept the water warmest.” |

## [lista] shrink: How to shrink a project

_When your idea is too big, do these four moves in this order._

- Keep one user and one need.
- Change one thing and measure one thing.
- Use a model or a simulation where you cannot make the real conditions.
- Count the runs and the minutes, and cut until they fit in about $55\,\text{min}$.

## [taulukko] language: English for proposals

_Use these frames in your proposal, in your feedback and in your Mission Log entry._

| Purpose | Frame | Example |
|---|---|---|
| Define the problem | [User] needs [need], but [problem]. | The crew needs warm rooms, but the habitat loses heat at night. |
| Ask a question | How does [independent variable] change [dependent variable] in [conditions]? | How does the wall material change the temperature drop in $10\,\text{min}$? |
| State a hypothesis | If I [change], then [measurement] will [rise, fall or stay the same], because [reason]. | If I add a layer, the water will cool less, because the layer slows the heat. |
| Give feedback | I like [part]. I do not understand [part]. Could you [change]? | I like the sketch. I do not understand the pass criterion. Could you give a number? |

# STAGE Investigate


## [lista] work-activities: Today's activities, part 2: work

_Work · $45\,\text{min}$. Your task for this part: choose a Mission Project and write a proposal that passes the scope check._

- Look through the twelve projects and choose one with your team ($6\,\text{min}$).
- Read the safety rules, then fill in the eight parts of the Mission Proposal ($25\,\text{min}$).
- Challenge: swap proposals with another team and check them against the criteria ($10\,\text{min}$).
- Use the feedback to improve your proposal and write the final one-page version ($4\,\text{min}$).

## [taulukko] choose: Choose a Mission Project

_Choose the project that makes you most curious, and start from its smallest first version. If it works, you can grow it. Your teacher tells you which equipment your group has._

| Project | The question | Smallest first version |
|---|---|---|
| A1 · Keep the habitat warm | How do material and thickness change how fast a warm container cools? | Compare two materials with a thermometer. |
| A2 · A greenhouse that looks after itself | How do temperature and light inside a closed box change over a day, and can a simple controller keep them in range? | Log temperature and light, with no controller. |
| A3 · Power for a Mars settlement | How does panel angle change power, and how many panels would a settlement need on Mars? | Three angles in one table. |
| B1 · Send a sensor up the hill | How does air pressure change with height, and how small a change can your sensor detect? | Read two sensors at two heights. |
| B2 · Finland and Florida from space | What does open satellite data show about one measurable change in each place, and how reliable is the graph? | Describe one image pair and one graph. |
| B3 · The strongest satellite frame | Which frame design is strongest for its mass within a size limit? | Compare two frames by mass and load. |
| C1 · A rover that dodges obstacles | How reliably can a slow rover detect and avoid obstacles in a model disaster area? | A fixed distance threshold on one course. |
| C2 · Map a disaster area | Which search route maps an area in the fewest steps? | Two routes on a small grid. |
| C3 · Deliver the load | Can a line-following cart deliver a small load reliably on a model route? | A straight line only. |
| D1 · Catch the faulty sensor | When does a simple rule detect a sensor problem, and when does it raise false alarms? | A fixed threshold on a given data set. |
| D2 · The screen mission control needs | What does an operator need on one screen to decide right within a time limit? | Three displays on one page. |
| D3 · Rules or AI? | Does a rule-based or an AI-assisted method allocate scarce resources with less waste in a scenario? | Two simple rules. |

## [lista] safety: Plan it safely

_Your testing plan must say how the test stays safe. Read this before you write it._

- Water for a test is warm, never above $50\,{}^\circ\text{C}$ and never boiling. No kettle comes to the table.
- Electric parts run on batteries or on a USB supply of at most $5\,\text{V}$. No mains and no soldering.
- Keep every test on the table or the floor. Nothing is thrown or dropped from a height.
- Follow the safety rules of your school. If you are not sure that your test is safe, change the plan or ask your teacher before you write it down as final.

## [taulukko] proposal: The Mission Proposal: eight parts

_Copy the table into your notebook or the school's document tool. The proposal is one page in all._

| Part | What to write | Check yourself |
|---|---|---|
| 1 · The problem | The user, the need and what goes wrong. Two sentences. | Can a stranger tell who needs what? |
| 2 · Research question | One question: one thing you change and one thing you measure, with a unit. | Can a measurement answer it? |
| 3 · Scientific background | The law or idea behind the question in three sentences, and your hypothesis with “because”. | Does the reason come from physics, not from a feeling? |
| 4 · Proposed solution | What you will build or simulate: the smallest version that can be tested. | Can you build it in lesson 7? |
| 5 · Sketch or model | A labelled drawing with sizes, or a plan of the simulation. | Could a partner build it from your drawing? |
| 6 · Required materials | A list with amounts. Mark what you have and what you must ask for. | Is every part of the sketch on the list? |
| 7 · Testing plan | The three kinds of variable, settings, repeats, what you record and in which unit, the time and what counts as a pass. | Do the runs and minutes fit in about $55\,\text{min}$? |
| 8 · Team responsibilities | Who does what in lesson 7 and in lesson 8, and when the roles change. | Does everybody have a task in both lessons? |

## [taulukko] scope-check: Scope check

_Use this before you hand the proposal to another team._

| Question | If the answer is no |
|---|---|
| Does the question name one thing you change and one thing you measure? | Cut or split the question. |
| Can you do it with the equipment on the bench? | Use a model or a simulation. |
| Do the runs and minutes fit in about $55\,\text{min}$? | Count again with fewer settings or repeats. |
| Is there a number to record, with a unit? | Find a quantity that you can measure. |
| Is there a named user with a need? | Go back to part 1. |

## [teksti] read-result: Writing the final version

Read your proposal once more as if you were the partner who must build from it in lesson 7. Is there a number wherever there should be one? Is every unit written? Cut every sentence that does not help someone build or test. One clear page is better than three long ones.


## [lista] further: Go further (optional)

_If you finish early, choose one._

- Write a second, bigger version of your question that you would ask if you had a week, and say what makes it too big for lessons 7 and 8.
- Draw the plan of your project as a chart with the lessons 7, 8, 9 and 12 in a row and a task under each.
- Add the advanced extension of your project to your notes, and say what you would need to do it.

# STAGE Challenge


## [teksti] challenge: Challenge: be the review panel

Engineers check a plan on paper before they build it. Swap your proposal with another team. Read theirs and check it against the table. Find one thing you would keep and one change that would make their project easier to test. Give your feedback with the frame from the language box.


## [taulukko] challenge-criteria: What a good proposal shows

| Part | Passes when |
|---|---|
| Question | It names one thing to change and one to measure, with a unit. |
| Variables | The controlled variables are listed and nothing else changes. |
| Scope | The runs and the minutes are counted and fit in about $55\,\text{min}$. |
| Safety | The plan says how the test stays safe. |
| Team | Everybody has a task in lesson 7 and in lesson 8. |

## [lista] challenge-steps: Steps of the challenge

_$10\,\text{min}$. If your teacher has set up a shared document with your partner team, you can use it instead of a swap in the room._

- Read the other team's proposal and check the five rows of the table ($4\,\text{min}$).
- Tell them one thing you would keep and one thing you would change, and why ($4\,\text{min}$).
- Write down the feedback that you get in your notebook ($2\,\text{min}$).

# STAGE Exercises


## [teksti] ex1: Exercise 1 · Level 1

_Each exercise has a model solution behind its button._

A student tests how the speed of a model rover changes the distance it travels after its sensor sees a wall, until it stops. She sets three speeds in the program. She uses the same rover, the same floor and the same wall, and measures the distance with a ruler. (a) Which variable is independent? (b) Which is dependent, and in which unit? (c) Name two controlled variables.


## [avattava] sol-ex1: Show solution to exercise 1


## [teksti] : 

Given: three speeds set in the program, one rover, one floor, one wall, a ruler. Asked: the three kinds of variable. Principle: the independent variable is what the student sets, the dependent variable is what she measures, and the rest is kept the same.


## [teksti] : 

Answer: (a) the speed of the rover. (b) The stopping distance, measured with the ruler in $\text{cm}$ (or in $\text{m}$). (c) For example the floor, the wall, the start distance from the wall and the charge of the battery. Check: the student sets one thing and reads one thing, so the test is fair.


## [teksti] ex2: Exercise 2 · Level 1

Which of these are research questions? For each one that is not, say why not and write a better one. (i) How can we make a better satellite? (ii) How does the mass of a card frame change the load it holds before it bends? (iii) Build a rover that saves people. (iv) How does the angle of a solar cell change the power that it gives?


## [avattava] sol-ex2: Show solution to exercise 2


## [teksti] : 

Given: four sentences. Asked: which are research questions. Principle: a research question names one thing you change and one thing you measure, and a measurement can answer it.


## [teksti] : 

Answer: (ii) and (iv) are research questions. In (ii) the mass changes and the load is measured. In (iv) the angle changes and the power is measured. (i) is not: “better” has no measure. A better version: “Which of two frames holds the greater load for its mass?” (iii) is not: it is an order, and “saves” cannot be measured. A better version: “How many obstacles does a slow rover avoid in $10$ runs?” Check: each better version has one change and one measurement.


## [teksti] ex3: Exercise 3 · Level 2

The rover of exercise 1 needs $0.10\,\text{s}$ to react after its sensor sees the wall, and it keeps its speed in that time. (a) How far does it go in that time at $0.30\,\text{m/s}$ and at $0.60\,\text{m/s}$? (b) Write a hypothesis for the test with a reason. (c) What result would show the hypothesis wrong?


## [avattava] sol-ex3: Show solution to exercise 3


## [teksti] : 

Given: reaction time $t=0.10\,\text{s}$, speeds $v_1=0.30\,\text{m/s}$ and $v_2=0.60\,\text{m/s}$. Asked: the distance $s$ before the rover reacts. Principle: at constant speed $s=vt$.


## [kappale] : 

$$\begin{aligned}s_1&=0.30\,\text{m/s}\cdot 0.10\,\text{s}\\&=0.030\,\text{m}=3.0\,\text{cm}\\s_2&=0.60\,\text{m/s}\cdot 0.10\,\text{s}\\&=0.060\,\text{m}=6.0\,\text{cm}\end{aligned}$$


## [teksti] : 

Answer: (a) $3.0\,\text{cm}$ and $6.0\,\text{cm}$. (b) “If I double the speed from $0.30\,\text{m/s}$ to $0.60\,\text{m/s}$, the stopping distance will grow by at least $3.0\,\text{cm}$, because the distance before the rover reacts alone grows from $3.0\,\text{cm}$ to $6.0\,\text{cm}$.” (c) A growth of less than $3.0\,\text{cm}$ would show it wrong, because, if the rover brakes the same way at both speeds, the distance after the reaction does not get smaller at a higher speed. Check: the numbers are small, a few centimetres, which a ruler can show.


## [teksti] ex4: Exercise 4 · Level 2

A team plans to test $4$ materials in $3$ thicknesses with $3$ repeats. A round is $8\,\text{min}$ of cooling and $2\,\text{min}$ to reset, and they have four cups. (a) How many runs is that? (b) How many rounds? (c) How long does the test take? (d) Does it fit in $55\,\text{min}$? (e) Suggest one cut that makes it fit.


## [avattava] sol-ex4: Show solution to exercise 4


## [teksti] : 

Given: $4$ materials, $3$ thicknesses, $3$ repeats, four runs at once, $t_\text{round}=8\,\text{min}+2\,\text{min}=10\,\text{min}$. Asked: runs, rounds, time, and a cut. Principle: runs $=$ settings $\cdot$ repeats, rounds $=$ runs $/$ runs at once, time $=$ rounds $\cdot$ $t_\text{round}$.


## [kappale] : 

$$\begin{aligned}\text{runs}&=4\cdot 3\cdot 3=36\\\text{rounds}&=\frac{36}{4}=9\\\text{time}&=9\cdot 10\,\text{min}=90\,\text{min}\end{aligned}$$


## [teksti] : 

Answer: (a) $36$ runs. (b) $9$ rounds. (c) $90\,\text{min}$. (d) No, $90\,\text{min}$ is more than $55\,\text{min}$. (e) Keep one thickness: $4\cdot 1\cdot 3=12$ runs, which is $3$ rounds and $30\,\text{min}$, so it fits. Another cut works too if the time is $55\,\text{min}$ or less. Check: two fewer thickness settings cut the time to a third, as expected. Do not cut the repeats to one: then you cannot say how far the result can be trusted.


## [teksti] ex5: Exercise 5 · Level 3

A team writes: “We will build an AI that runs mission control and keeps the whole base safe.” (a) Give two reasons why this is not yet a research project. (b) Rewrite it as a research question for project D1. (c) Name the three kinds of variable. (d) Write a pass criterion with numbers.


## [avattava] sol-ex5: Show solution to exercise 5


## [teksti] : 

Given: one sentence of an over-ambitious proposal. Asked: reasons, a question, the variables and a pass criterion. Principle: use the scope check: one change, one measurement, equipment on the bench, a number to record.


## [teksti] : 

Answer: (a) “Keeps the whole base safe” has no measurement, and “runs mission control” is many systems at once. (b) “How many of $10$ injected faults in a given data set does a fixed threshold find, for each of three thresholds?” (c) Independent: the threshold ($3$ settings). Dependent: the number of faults found, one measure. Controlled: the data set and the injected faults. (d) For example: “With the best threshold at least $8$ of the $10$ faults are found.” The number is a choice of the team, and it must be set before the test. A fuller study would also count false alarms, but one measure keeps the first version small. Check: with three settings and one data set the test takes minutes, so it fits in $55\,\text{min}$. Other good answers exist if they pass the scope check.


## [teksti] ex6: Exercise 6 · Level 3

A team's pass criterion is: the repeats of one material differ by less than $1.0\,\text{K}$. Their three repeats for cardboard give temperature drops of $6.5\,\text{K}$, $7.1\,\text{K}$ and $6.8\,\text{K}$. (a) What is the mean drop? (b) What is the range of the repeats, and is the criterion met? (c) Foam gave a mean drop of $4.2\,\text{K}$. Is the difference between foam and cardboard larger than the range?


## [avattava] sol-ex6: Show solution to exercise 6


## [teksti] : 

Given: drops $6.5\,\text{K}$, $7.1\,\text{K}$, $6.8\,\text{K}$; criterion: range $<1.0\,\text{K}$; foam mean $4.2\,\text{K}$. Asked: the mean, the range, and the comparison. Principle: the mean is the sum divided by the number of values, and the range is the largest value minus the smallest.


## [kappale] : 

$$\begin{aligned}\bar{x}&=\frac{6.5+7.1+6.8}{3}\,\text{K}\\&=6.8\,\text{K}\\\text{range}&=7.1\,\text{K}-6.5\,\text{K}\\&=0.6\,\text{K}\\\Delta&=6.8\,\text{K}-4.2\,\text{K}\\&=2.6\,\text{K}\end{aligned}$$


## [teksti] : 

Answer: (a) $6.8\,\text{K}$. (b) The range is $0.6\,\text{K}$, which is less than $1.0\,\text{K}$, so the criterion is met. (c) The difference of $2.6\,\text{K}$ is more than four times the range of $0.6\,\text{K}$, so the test can tell foam from cardboard. Check: this compares only one range, and lesson 9 gives better tools, but it shows why a pass criterion with a spread is written before the test.


# STAGE Wrap-up


## [lista] wrapup: Wrap-up: Mission Log entry

_$6\,\text{min}$. Write your entry in your notebook. Keep your proposal with it. Nothing on this page saves or sends what you write._

- Which project did I choose, and why? One sentence.
- My research question in one sentence, and the one thing I cut to make it smaller.
- What feedback did I get, and what did I change because of it? One sentence with “because”.
- What must I bring or prepare for lesson 7?

## [lista] exit: Check yourself

_Answer in your notebook in one or two sentences each, then open the answers ($4\,\text{min}$, or at home if the lesson is out of time)._

- In the test “How does the length of a pendulum change its period?”, name the independent variable, the dependent variable and one controlled variable.
- Why is “Does AI make mission control better?” not yet a research question?
- A test has $2$ settings and $3$ repeats. One run takes $5\,\text{min}$ and you can do one run at a time. How long does the test take?

## [avattava] sol-check: Show answers to the check questions


## [teksti] : 

1. The independent variable is the length of the pendulum. The dependent variable is the period, which you find by timing $10$ swings and dividing by $10$. A controlled variable is, for example, the mass of the bob or the angle at which you let it go.

2. “Better” has no unit and the question names no thing to change. A version that can be tested: “How many false alarms does a fixed threshold raise on a given data set for three thresholds?”

3. Runs: $2\cdot 3=6$. One at a time makes $6$ rounds of $5\,\text{min}$:


## [kappale] : 

$$\begin{aligned}\text{time}&=6\cdot 5\,\text{min}\\&=30\,\text{min}\end{aligned}$$


## [teksti] : 

This fits in $55\,\text{min}$.


## [teksti] project: How this lesson feeds your project

The proposal is the plan and the first document of your Mission Project. In lesson 7 you build from your sketch and your list of materials, in lesson 8 you run your testing plan, and in lesson 12 you compare the improved design with your pass criterion. Your problem and your background can become the opening of your magazine article, and your problem and your user are the start of your pitch.


## [teksti] next: Next steps

In lesson 7 you build the first version of your project from your proposal. Bring your one-page proposal, the feedback you got and your list of materials. If a part of the proposal is missing, ask your teacher before the lesson.


## [teksti] sources: Sources

This lesson cites no outside page and uses no outside data. All numbers in the examples and the exercises are example data written for the course, and the lesson needs no constant from a table. The formula for heat conduction is the one of lesson 2. The questions and the smallest first versions of the twelve projects are those of the Mission Projects page.
