# Review packet: Lesson 7 · Engineering Lab I: Build (71.10g)

You review the whole page `transatlantic-lesson-7.html` (source `jaksot/transatlantic/lessons/lesson-07.json`). Course: ENA/FY Transatlantic Space Camp, students 16-19, English only (non-native speakers), 75-minute lesson: input 10 / work 55 / wrap-up 10 min (blueprint section 3: builds a minimum viable prototype or simulation for the student's own Mission Project; documents with photo, sketch, code and notes; Book Club II kept short; Mission Log entry 1). Lessons 2, 4 and 5 (`lesson-02.json`, `-04.json`, `-05.json`) are the models for form and depth and passed their reviews. House rules: no promises, no names (book authors in the Book Club table follow Lesson 4), no logos, no student-data collection (writing stays in the student's notebook; photos are of the build, not of people), safety first (low voltage only, no mains, no soldering, no heating; tools only if the teacher has shown them), values with units in LaTeX, decimal point, model solution for every exercise (given/asked, principle, symbols first, units, substitution, answer with figures, check), figures drawn for the course in the site palette (`kuvat/l07-mvp-loop.svg`, `kuvat/l07-time-budget.svg`).

Sources actually opened in this session: NASA Earth fact sheet (volumetric mean radius 6371.000 km, escape velocity 11.186 km/s; surface gravity there is 9.820, the lesson uses g = 9.81 m/s^2 from MAFY). All other numbers (current, charge, masses, minutes, water volumes, barrel length) are example data given in the text and said to be so. The Book Club table's sections are by story phase (blueprint section 5); no book text is quoted; the editions are not fixed.

Checks to make. Science: every number and formula of the text and the solutions (ex1 P = UI, t = Q/I; ex2 mass budget; ex3 time budget; ex4 water store; ex5 a = gR/L from v^2 = 2aL and v^2 = 2gR; ex6 evidence from one run and 9 of 10 runs). Pedagogy: can a 16-19-year-old with any of the twelve Mission Projects pick a minimum viable prototype and make something work in 55 min; is the project table usable; is Book Club II short enough; is documentation realistic without cameras of faces; are the model solutions complete. Visual/editorial: the screenshots, the two figures, tables on a phone, English, spelling (program, not programme).

Screenshots: `after-390-NN.png` and `after-1280-NN.png` in this folder.

Report format: verdict PASS or FAIL, findings Major / Minor with the block id and one line of evidence each.

---

Round 3 (only sol-ex5 principle changed after the round-2 science report, science-review-round2.md): see round 2 below.

Round 2: the round-1 reports are `*-review-round1.md` (science FAIL on sol-ex4 (c) rounding; pedagogy and visual PASS with minors). Fixes: ex4 (c) now asks for the largest allowed use and rounds down to 2.0 L/day with a check against 5.0 days; ex5 wording and figures; Book Club questions 'choose two'; challenge swap inside the document step; B2 and D1 data from the teacher; ex1 'three days'; exercise lead once; Figure 1 header words removed and fonts raised.


# STAGE Start


## [teksti] question: Essential question

How can we turn our design into reality?


## [kuva] fig-mvp: 

FILE: l07-mvp-loop.svg
ALT: A row of three boxes joined by arrows: the smallest version that does one job, a test of it, and then adding one feature. A dashed arrow runs from the third box back to the second, with the word repeat.
CAPTION: Figure 1. Build the smallest working version, test it, then add one feature at a time. The schematic is drawn for this course.

## [lista] objectives: Learning objectives

_By the end of this lesson you can:_

- describe the minimum viable prototype (MVP) of your Mission Project and say what you leave out;
- build the MVP of your project, a model, a circuit, a program or a simulation, and check that it works once;
- plan the work part of a lesson as a time budget and say which constraint limits you;
- document the build with a photo, a sketch, code or a calculation, and short notes in English.

## [kappale] question-2: 

Today you turn your Mission Proposal into a first working version. The lesson takes $75\,\text{min}$: $10\,\text{min}$ of input, then $55\,\text{min}$ of work and $10\,\text{min}$ of wrap-up. Most of the lesson is for building. You do not need a finished product: one small thing that works is worth more than a big plan that does not. The build, the first check and the documentation are in the next parts of this page.

## [lista] activities: Today's activities

_Input · $10\,\text{min}$. Your task for this part: decide what the smallest version of your project is._

1. $4\,\text{min}$: read what a minimum viable prototype is and which version of your project is yours.
2. $6\,\text{min}$: Book Club II. Discuss how limits on resources, time, energy and knowledge shape the problem in your book.
3. Then, at the start of the work part: choose the one job of your prototype and write your prediction.

## [lista] concepts: Key concepts

_Five ideas carry the lesson._

- A minimum viable prototype (MVP) is the smallest version that does the one main job, so that you can test it.
- Build one piece, test it, then add the next. Add one feature at a time.
- A constraint is a limit: resources, time, energy or knowledge. Engineering is choosing well inside the limits.
- A build that is not documented cannot be tested, improved or explained to a partner team.
- A simulation or a spreadsheet model counts as a prototype if it answers your research question.

# STAGE Learn


## [taulukko] vocabulary: Key vocabulary

Word | What it means | Example
prototype | a first working version of a design, built to be tested | The first version of the rover only drives in a straight line.
minimum viable prototype | the smallest version that does the one main job | A logger that shows one temperature is a minimum viable prototype of a greenhouse monitor.
feature | an extra thing the design can do | A fan that switches on is a feature of the monitor.
constraint | a limit on what you can do | The battery is a constraint: it runs out.
budget | the amount of time, mass, energy or money you may use | The work part has a time budget of $55\,\text{min}$.
trade-off | a choice where you gain one thing and lose another | A thicker wall keeps the heat in but weighs more.
document | to record what you built and what happened | Take a photo and write two sentences.

## [teksti] mvp: What is a minimum viable prototype?

Engineers learn fastest from something that works, even if it is small. A minimum viable prototype (MVP) is the smallest version of your design that does its one main job. It is not pretty and it is not complete. Its purpose is to answer one question: does the main idea work?

Build it first. Test it. Only then add a feature, and test again (Figure 1). If you add five features before the first test and the build fails, you do not know which feature is the problem.


## [lista] mvp-questions: Three questions to find your MVP

_Answer these in your notebook before you build. Keep each answer to one sentence._

1. What is the one job of my prototype? (One verb: measure, switch, compare, drive, show.)
2. What can I leave out today without losing that job? Write it down as “later”.
3. How will I know it works? Write one result you can see or measure, with its unit.

## [taulukko] mvp-table: Your minimum viable prototype, project by project

_Find your project. If your own idea is different, write its MVP in the same way: one job, one result you can check._

Project | MVP: the first working version | Left for later
A1 · Keep the habitat warm | Two wrapped containers of warm water, one thermometer, one reading at the start and one after a set time | A cooling curve fitted in a spreadsheet
A2 · A greenhouse that looks after itself | A logger that records temperature and light, with no control yet | A rule that switches a fan or lamp (battery only)
A3 · Power for a Mars settlement | A small solar cell at three angles and one table of readings | A model of day, night and battery size
B1 · Send a sensor up the hill | Two sensors read at two heights | Logging to a card or a radio link
B2 · Finland and Florida from space | A description of one image pair and one graph, from data your teacher gives you, with source and date | A script that processes the data
B3 · The strongest satellite frame | Two frames compared by mass and by the load they carry | A design table that finds the best frame
C1 · A rover that dodges obstacles | One fixed distance threshold and one obstacle course | A rule that chooses a route
C2 · Map a disaster area | Two search patterns on a small grid | Random obstacles and more patterns
C3 · Deliver the load | A cart that follows a straight line | A junction in the track
D1 · Catch the faulty sensor | One fixed threshold on a data set your teacher gives you | A moving average or a learned threshold
D2 · The screen mission control needs | Three displays on one page | A live feed and an alarm log
D3 · Rules or AI | Two simple rules on the same scenarios | A comparison with a small learning method

## [taulukko] resources: Resources for your kind of build

_Your teacher tells you which board, parts and tools your group has. Equipment is not the same in every group._

Area | First step | Watch out
Electronics | Draw the circuit on paper, then wire it with the power off. Use the Lesson 5 builds as models. | At most $5\,\text{V}$, from USB or batteries. Never mains.
Programming | Make the smallest program that does one thing, such as printing one value. Test after every few lines added. | Read the first line of an error message. Fix one error at a time.
Sensors | Check the pin order, then print the raw reading before you use it in a decision. | A wrong pin order can make a part hot. Unplug at once if it is warm.
3D modelling | Only if your school has a printer and your teacher allows it: model one simple part with one measured size. | A print is often slower than a lesson, so agree on it with your teacher before today.
Mechanical construction | Build a model from card, tape, paper clips or wood strips. Test the fit before you fix a joint. | Use only tools that your teacher has shown you. Cut on a mat, away from your body.
Data collection | Decide the quantity, the unit, the time between readings and the table headings before the first reading. | Write each reading down at once, with its unit.
Simulations and spreadsheets | Start with one calculation in one cell, then copy it down. | Check one result by hand before you trust the sheet.

## [teksti] bookclub: Book Club II: Engineering Under Constraints

Today is Book Club II. Discuss in your reading group for $6\,\text{min}$. The reading before the lesson is one section of your book; it takes at most about an hour, and you do not need to finish the whole book. The books are not on this site: you read your own copy. If you have not read the section, listen to your group and prepare one question.

Your question: which limit, on resources, time, energy or knowledge, makes the problem in your section hard, and how do the people deal with it?


## [taulukko] bookclub-table: Section and science connection

Book | Section | Science connection
A: Verne, From the Earth to the Moon | The vehicle and the launch preparations | How large an acceleration a gun launch needs (Exercise 5)
B: Lovell and Kluger, Apollo 13 | The flight up to the accident | Power and consumables as limits (Exercise 1)
C: Weir, The Martian | Early survival problems and solutions | A resource problem you can model (Exercise 4)

## [lista] bookclub-questions: Book Club II questions

_You have $6\,\text{min}$, so choose two of the questions. Use your role from the list of your group. Take the next role, so that nobody has the same role twice in a row._

1. Which of the four limits matters most in your section: resources, time, energy or knowledge? Give one example from the text.
2. Find one trade-off: a choice that fixes one problem and costs something else. Say it with the frame “X gives …, but it costs …”.
3. Which fact in your section can you check with a calculation, and which part is story?
4. Critical thinking: what would you change in your own build today if your battery, your time or your parts were half as large?
5. Write one sentence in your Mission Log: what did the book show you about limits?

## [taulukko] language: English for building and documenting

_Use these frames in your notes and your Mission Log entry._

Purpose | Frame | Example
Describe the MVP | My prototype [verb] [thing]. It does not yet [feature]. | My prototype measures the temperature of the water. It does not yet switch on a fan.
Report a result | I expected [A] and I got [B]. [One reason]. | I expected $30\,{}^\circ\text{C}$ and I got $27\,{}^\circ\text{C}$. The sensor was not in the water.
Explain a trade-off | I chose [A] because [reason], but it costs [B]. | I chose card because it is light, but it costs strength.

# STAGE Investigate


## [lista] work-activities: Today's activities, part 2: work

_Work · $55\,\text{min}$. Your task for this part: build the MVP of your project and show that it works once. The challenge, the exercises and the Mission Log come after, as described in each section._

1. $5\,\text{min}$: plan. Write your MVP card and your prediction.
2. $30\,\text{min}$: build the smallest version, one piece at a time, and test each piece.
3. $8\,\text{min}$: first check. Run the check you wrote and record the result.
4. $12\,\text{min}$: document. Photo, sketch, code or calculation, and notes.

## [kuva] fig-time: 

FILE: l07-time-budget.svg
ALT: A horizontal bar of 55 minutes cut into four parts: plan 5 minutes, build 30 minutes, first check 8 minutes, document 12 minutes.
CAPTION: Figure 2. A time budget for the work part. Your own times may differ, but the four parts and the total of $55\,\text{min}$ stay. The diagram is drawn for this course.

## [teksti] predict: Predict first

Before you build, write one sentence in your notebook: “I predict that when [I do this], my prototype will [do that], because [reason]. The part most likely to fail is [part].” A wrong prediction that you can explain is good engineering.


## [lista] equipment: What you need

- Your Mission Proposal from Lesson 6 and your notebook.
- The parts, tools or computer for the MVP of your project. Your teacher tells you what is available.
- A phone or a school camera for photos of the build (photograph the build, not people).
- A pencil and paper for the sketch.

## [lista] safety: Safety first

_Read this before you build anything._

- Use only the power your teacher gives: USB or batteries, at most $5\,\text{V}$. Never use the mains or any other power source.
- Disconnect the power before you change a wire. Ask a partner to check the wiring against your sketch before you connect it again.
- If a part feels warm, unplug it and tell your teacher.
- No soldering and no heating in this lesson. Water for a test is warm, not hot, and handled as your teacher shows.
- Tools such as craft knives, hot-glue guns and drills only if your teacher has shown you how and allows them today. Without them, use card, tape and paper clips.
- Keep the table clear. Put tools and parts back in the box before you leave.
- Follow the safety rules of your school. If you are not sure, ask before you start.

## [lista] build-steps: Build the MVP, step by step

_For a simulation or a spreadsheet, a piece is one calculation or one screen. The steps are the same._

1. Write your MVP card in the notebook: the one job, the parts you have, what you leave for later, and the check that will show that it works (one result with its unit).
2. Gather only the parts for the MVP. Leave the extras in the box.
3. Build the first piece. Test it at once: does this piece do its small job?
4. Add the next piece and test again. Change one thing at a time.
5. Take a photo each time a piece works. A photo with a short note is the start of your documentation.
6. When the whole MVP works once, stop adding. Run your first check and write down the result.

## [taulukko] troubleshoot: When it does not work

_If you are stuck for more than $5\,\text{min}$, ask your partner, then your teacher. Say what you changed last._

What you see | Likely cause | What to check
Nothing happens | No power, or a wire is loose | Check the cable, the battery and every connection. Change one thing and test again.
It works, then stops | A loose joint, or a battery that is nearly empty | Press each joint. Try a fresh battery.
The numbers are wrong | Wrong unit, wrong pin or a wrong cell in the formula | Compare one result with a hand calculation or a second instrument.
The program or sheet reports an error | A typo or a missing part | Read the first error line. Fix that one only.
A part feels warm | Supply and ground may be swapped | Unplug at once and tell your teacher.
The model is too weak or does not fit | The joint or the size is wrong | Test a piece alone and measure it again.

## [teksti] check: First check: does it work once?

The first check is small. Write it before you build, as a sentence with a result you can see or measure: “When I [do this], the prototype shows [this value with a unit].” Then run it once and record what happened, even if it failed. One working run does not yet show that the design is good. It shows that you can now test it, which is the work of Lesson 8.


## [taulukko] log: First check record

_Copy the table into your notebook. One row for each try._

What I did | What I expected | What I got | What I changed
 |  |  | 
 |  |  | 
 |  |  | 

## [taulukko] documentation: Document your build

_Keep these in your notebook or in your school's own document tool. This page does not save or send anything._

What | What to record | Tip
Photo | The whole prototype, and a close-up of the part that matters | Photograph the build, not people. Write a short note under each photo. Do not put names in file names or notes.
Sketch | The parts and how they connect, with labels and sizes with units | Draw by hand. A clear sketch is better than a beautiful one.
Code or calculation | The version that works, with a line that says what it does | Save a copy before you change it. For a spreadsheet, show the main formula.
Notes | Three to five short sentences in English: what it does, what works, what fails, what is next | Use the frames in the language table.

## [teksti] read-result: What does the first check show?

If the check worked, you now have an MVP and a result to improve. Write the result with its unit. If it failed, you still have something valuable: you know where the first problem is. Write down what you found and what you will change. Both results belong in the Mission Log.


## [lista] further: Go further (optional)

_If you finish early, choose one._

- Add one feature to your working MVP, and test it alone before you test everything together.
- Write what the design would cost, with one cost line, for your Innovation Canvas in Lesson 11.
- Measure one number of your prototype, such as its mass or the time of one run, and put it in your notes with its unit.

# STAGE Challenge


## [teksti] challenge: Engineering challenge: show it, don't tell it

A prototype helps your team only when someone else can understand it. Give your partner your photo, sketch, notes and code for $3\,\text{min}$. They read them without any help from you and say what the prototype does, what does not work yet and what to test next. If there is time, you swap. This is part of the document step: the $12\,\text{min}$ include the swap.


## [taulukko] challenge-criteria: What good documentation shows

Part | It passes when
Photo and sketch | A partner can name the parts and say how they connect.
Notes | Three to five sentences say what works, what fails and what is next, with the numbers and units.
Code or calculation | A partner can find the line or the cell that does the main job.
First check | The result is written with its unit, and a partner could repeat the check.

## [lista] challenge-steps: How to do it

1. Put your photo, sketch, notes and code together on one page or in one folder.
2. Give them to your partner. Do not explain. Time: $3\,\text{min}$.
3. Your partner says what the prototype does and what is missing.
4. Compare with what you meant. Fix the notes where they differ ($2\,\text{min}$).

# STAGE Exercises


## [teksti] ex1: Exercise 1 · Level 1

_Write your work in your notebook, symbols first and then numbers with units. Open a solution only after you have tried. The exercises are practice after the lesson; Exercise 5 is optional and all of them can wait until after the lesson._

A data logger in a prototype takes a current of $40\,\text{mA}$ from a $5.0\,\text{V}$ supply. (a) What is its electric power? (b) A battery pack stores a charge of $2.0\,\text{Ah}$. How long does the logger run on it? (c) The logger must run for three days, $72\,\text{h}$. What charge does the pack need to store?


## [avattava] sol-ex1: 

Given: $U=5.0\,\text{V}$, $I=40\,\text{mA}$, $Q=2.0\,\text{Ah}$, three days, $72\,\text{h}$. Asked: the power $P$, the running time $t$ and the needed charge $Q_\text{needed}$.
Principle: the electric power is the product of voltage and current, $P=UI$. A constant current $I$ drawn from a charge $Q$ lasts $t=Q/I$, because the charge is current times time, $Q=It$. Conversion: $40\,\text{mA}=0.040\,\text{A}$.
$$\begin{aligned}P&=UI\\&=5.0\,\text{V}\cdot0.040\,\text{A}\\&=0.20\,\text{W}\end{aligned}$$
$$\begin{aligned}t&=\frac{Q}{I}\\&=\frac{2.0\,\text{Ah}}{0.040\,\text{A}}\\&=50\,\text{h}\end{aligned}$$
$$\begin{aligned}Q_\text{needed}&=It\\&=0.040\,\text{A}\cdot72\,\text{h}\\&=2.9\,\text{Ah}\end{aligned}$$
Answer, with two significant figures as the data have: (a) $0.20\,\text{W}$, (b) $50\,\text{h}$, (c) $2.9\,\text{Ah}$.
Check: $50\,\text{h}$ is less than $72\,\text{h}$, so one pack is not enough, and (c) is larger than $2.0\,\text{Ah}$. The numbers agree. The energy is a constraint: the team needs a larger pack, a smaller current or a plan to change the battery.

## [teksti] ex2: Exercise 2 · Level 1

A small satellite model must have a mass of at most $250\,\text{g}$. The parts have these masses: frame $120\,\text{g}$, battery $65\,\text{g}$, board $28\,\text{g}$, sensors $12\,\text{g}$, wires $10\,\text{g}$. (a) What is the total mass, and how much of the budget is left? (b) The team wants to add a camera of $30\,\text{g}$. Is that possible? What could the team do?


## [avattava] sol-ex2: 

Given: the limit $m_\text{max}=250\,\text{g}$ and five parts. Asked: the total mass, the margin and whether the camera fits.
Principle: a mass budget adds the masses of all the parts and compares the sum with the limit. The margin is $m_\text{max}-m_\text{total}$. No unit conversion is needed, all masses are in grams.
$$\begin{aligned}m_\text{total}&=120\,\text{g}+65\,\text{g}+28\,\text{g}\\&\quad+12\,\text{g}+10\,\text{g}\\&=235\,\text{g}\end{aligned}$$
$$\begin{aligned}m_\text{margin}&=m_\text{max}-m_\text{total}\\&=250\,\text{g}-235\,\text{g}\\&=15\,\text{g}\end{aligned}$$
$$\begin{aligned}m_\text{new}&=m_\text{total}+m_\text{camera}\\&=235\,\text{g}+30\,\text{g}\\&=265\,\text{g}\end{aligned}$$
(a) The total is $235\,\text{g}$ and the margin is $15\,\text{g}$, which is $6.0\,\%$ of the limit. (b) With the camera the mass is $265\,\text{g}$, which is $15\,\text{g}$ over the limit, so the camera does not fit. The team can choose a lighter camera (at most $15\,\text{g}$), a lighter frame or battery, or leave the camera for later. Each choice is a trade-off.
Check: the margin is positive without the camera and the camera is larger than the margin, so the answers agree.

## [teksti] ex3: Exercise 3 · Level 2

In the work part of $55\,\text{min}$ a team plans: assemble $18\,\text{min}$, program $15\,\text{min}$, first check $8\,\text{min}$, document $12\,\text{min}$ and an extra feature $18\,\text{min}$. (a) Does the plan fit the time budget? (b) What is the best change, and how much time is left? (c) Why should the team not take the time from the first check?


## [avattava] sol-ex3: 

Given: the budget $t_\text{max}=55\,\text{min}$ and five tasks. Asked: whether the plan fits, the best change and the time left.
Principle: the planned times add up, and the sum must not exceed the budget. A minimum viable prototype keeps the tasks that make the main job work and leaves out the feature. No unit conversion is needed.
$$\begin{aligned}t_\text{plan}&=18+15+8\,\text{min}\\&\quad+12+18\,\text{min}\\&=71\,\text{min}\end{aligned}$$
$$\begin{aligned}t_\text{plan}-t_\text{max}&=71\,\text{min}-55\,\text{min}\\&=16\,\text{min}\end{aligned}$$
$$\begin{aligned}t_\text{new}&=18+15+8+12\,\text{min}\\&=53\,\text{min}\\t_\text{left}&=55\,\text{min}-53\,\text{min}\\&=2\,\text{min}\end{aligned}$$
(a) No. The plan needs $71\,\text{min}$, which is $16\,\text{min}$ too much. (b) Leave out the extra feature: the four other tasks take $53\,\text{min}$ and $2\,\text{min}$ are left as a reserve. (c) The first check is the only task that shows whether the prototype works. Without it, the team does not know whether its build is an MVP. 
Check: $18+15+8+12+18=71$ and $71-18=53$, which is less than $55$. The answer agrees with the idea of an MVP: do the main job first.

## [teksti] ex4: Exercise 4 · Level 2

A model habitat has a water store of $36\,\text{L}$. Three people use $2.5\,\text{L}$ of water each per day. This is a made-up example in the style of the survival problems in your book. (a) How many days does the water last? (b) A leak loses $1.0\,\text{L}$ per day. How many days does the water last now? (c) How large may the use of each person be so that the store lasts at least $5.0$ days in spite of the leak?


## [avattava] sol-ex4: 

Given: store $V=36\,\text{L}$, $n=3$ people, use $q=2.5\,\text{L/day}$ each, leak $\ell=1.0\,\text{L/day}$, target at least $5.0$ days. Asked: the time in days and the largest allowed $q$.
Principle: the store lasts for the store divided by the loss per day, $t=V/R$. The loss per day is $R=nq+\ell$. No unit conversion is needed, all the volumes are in litres and the time in days.
$$\begin{aligned}t_1&=\frac{V}{nq}\\&=\frac{36\,\text{L}}{3\cdot2.5\,\text{L/day}}\\&=4.8\,\text{days}\end{aligned}$$
$$\begin{aligned}t_2&=\frac{V}{nq+\ell}\\&=\frac{36\,\text{L}}{7.5\,\text{L/day}+1.0\,\text{L/day}}\\&=4.2\,\text{days}\end{aligned}$$
For (c), the whole loss per day may be at most the store divided by the target time. The leak takes its part, so the people may use the rest, $nq=R-\ell$:
$$\begin{aligned}R&=\frac{V}{t}\\&=\frac{36\,\text{L}}{5.0\,\text{days}}\\&=7.2\,\text{L/day}\end{aligned}$$
$$\begin{aligned}q&=\frac{R-\ell}{n}\\&=\frac{7.2\,\text{L/day}-1.0\,\text{L/day}}{3}\\&=2.07\,\text{L/day}\end{aligned}$$
Answer: (a) $4.8$ days, (b) $4.2$ days, (c) each person may use at most $2.0\,\text{L/day}$, which is at least $0.5\,\text{L/day}$ less than before. The data have two significant figures, and an “at most” value is rounded down to the safe side: $2.07$ becomes $2.0$, not $2.1$.
Check: with $q=2.0\,\text{L/day}$ the loss is $3\cdot2.0+1.0=7.0\,\text{L/day}$ and the store lasts $36/7.0=5.1$ days, which is at least $5.0$ days. With $2.1\,\text{L/day}$ it would last $4.9$ days, too short, so rounding down was needed.

## [teksti] ex5: Exercise 5 · Level 3

In Verne's story, a capsule is launched from a giant gun. A body that starts at rest and gets all its speed in the barrel must reach the escape speed, $v^2=2gR$ for the Earth (air is ignored; see Lesson 4, Exercise 6). Use $g=9.81\,\text{m/s}^2$ and the mean radius of the Earth $R=6371\,\text{km}$. Suppose the barrel has the length $L=300\,\text{m}$ (an example value for this task, not from the book) and the acceleration is constant. (a) Show that the acceleration is $a=gR/L$ and calculate it. (b) How many times larger is it than $g$? (c) How long should the barrel be if the acceleration were only $10\,g$?


## [avattava] sol-ex5: 

Given: $v^2=2gR$, $g=9.81\,\text{m/s}^2$, $R=6371\,\text{km}$, $L=300\,\text{m}$, constant acceleration from rest. Asked: $a$, $a/g$ and the length for $a=10\,g$.
Principle: for a constant acceleration from rest over a length $L$, $v^2=2aL$. The relation $v^2=2gR$ is exact for the gravity of a round Earth, with $g$ the value at the surface, when air and the rotation of the Earth are ignored. The one assumption of this task is the constant acceleration inside the barrel. Setting this equal to $2gR$ gives the acceleration. The mass of the capsule cancels already in $v^2=2gR$, so the speed needed does not depend on it. Conversion: $R=6371\,\text{km}=6.371\cdot10^{6}\,\text{m}$.
$$\begin{aligned}2aL&=2gR\\a&=\frac{gR}{L}\\&=\frac{9.81\,\text{m/s}^2\cdot6.371\cdot10^{6}\,\text{m}}{300\,\text{m}}\\&=2.08\cdot10^{5}\,\text{m/s}^2\end{aligned}$$
$$\begin{aligned}\frac{a}{g}&=\frac{R}{L}\\&=\frac{6.371\cdot10^{6}\,\text{m}}{300\,\text{m}}\\&=2.12\cdot10^{4}\end{aligned}$$
$$\begin{aligned}L&=\frac{gR}{a}\\&=\frac{gR}{10\,g}\\&=\frac{R}{10}\\&=\frac{6371\,\text{km}}{10}\\&=637\,\text{km}\end{aligned}$$
Answer: (a) $a=2.08\cdot10^{5}\,\text{m/s}^2$, (b) $2.12\cdot10^{4}$ times $g$ (three significant figures as the data have; the length $300\,\text{m}$ is an example), (c) $L=637\,\text{km}$.
Check: a short barrel needs an enormous acceleration, and a gentle acceleration needs an impossible barrel. A person would feel a weight about twenty thousand times the normal weight, which no person survives. This is a constraint that no cleverness removes: it is why rockets, which push for a long time, are used instead.

## [teksti] ex6: Exercise 6 · Level 3

A team builds the MVP of a rover that avoids an obstacle. In its first test the rover stops in front of the box. The team writes in its log: “It works!” (a) What does one successful run show, and what does it not show? (b) Design the smallest test that gives better evidence, with what is kept the same and what is recorded. (c) In the better test the rover stops $9$ times in $10$ runs. What can the team say, and what can it not say?


## [avattava] sol-ex6: 

Given: one successful run, then $9$ successes in $10$ runs. Asked: what the evidence shows, a better test and a fair claim.
Principle: a claim is only as good as the evidence. One run cannot tell a reliable system from a lucky one, because a result that varies could turn out differently next time. A fair test changes nothing except one thing and is repeated.
(a) One run shows that the rover can stop in front of the box. It does not show that it stops every time, from other starting positions or at other speeds, and it does not give a number to compare with after an improvement.
(b) Run the rover $10$ times from the same start line, at the same speed, with the same box and the same floor. Record for each run: stopped in time (yes or no) and the distance from the box in $\text{cm}$. Change one thing only if you repeat the test later, for example the speed or the threshold.
(c) The team can say: in $10$ runs under these conditions, the rover stopped $9$ times, which is $90\,\%$. It cannot say “it always works” or “it works $90\,\%$ of the time on any floor”, because $10$ runs are few and the conditions were fixed. It should also look at the one failed run: when was it, and what was different?
Check: the claim is smaller than “it works!” and it is tied to the conditions and the number of runs. This is what a good test report in Lesson 8 does.

# STAGE Wrap-up


## [lista] wrapup: Wrap-up: Mission Log entry 1

_$7\,\text{min}$. Write your first Mission Log entry in your notebook. Keep your MVP card, the photos, the sketch and the code with it. Nothing on this page saves or sends what you write. If there is time, show your prototype to a partner and ask one question._

1. Which project am I building, and what is the one job of my MVP? Two sentences.
2. What works and what does not, with a result and its unit? Two sentences. Add a photo, a sketch, code or a calculation with a caption.
3. Which limit shaped my build most, resources, time, energy or knowledge, and what did I leave for later? One sentence with “because”.
4. What is the first test I will run next? One sentence.

## [lista] exit: Check yourself

_Answer in your notebook in one sentence each, then open the answers ($3\,\text{min}$)._

1. In one sentence, what is a minimum viable prototype, and what is one thing you left out of yours?
2. A logger takes $30\,\text{mA}$. How long does a battery pack of $1.5\,\text{Ah}$ run it?
3. Complete the sentence: “I chose …, which gives …, but it costs ….”

## [avattava] sol-check: 

1. A minimum viable prototype is the smallest version that does the one main job, so that it can be tested. The answer to the second part is your own: for example, “I left out the fan that switches on”.
2. The running time is the charge divided by the current. Conversion: $30\,\text{mA}=0.030\,\text{A}$.
$$\begin{aligned}t&=\frac{Q}{I}\\&=\frac{1.5\,\text{Ah}}{0.030\,\text{A}}\\&=50\,\text{h}\end{aligned}$$
The pack runs the logger for $50\,\text{h}$.
3. An example: “I chose card, which gives a light frame, but it costs strength.” Any choice with a gain and a cost is right.

## [teksti] project: How this lesson feeds your project

The first prototype is the first deliverable of your Mission Project. It is also evidence for the assessment of functionality: the prototype works in a stated check, and the failures are written down. Your photos and your notes can go into your project documents, and a clear photo or a result can become a figure in your magazine article.

Book Club II is the second of four milestones. The next one is in Lesson 10.


## [teksti] next: Next steps

After this lesson, keep your prototype and your documentation safe. Lesson 8 is the testing lesson: you run a test plan on your prototype, record the data and the failures, and write a short update for your partner team. Bring your MVP, your photos and the question: what is the first thing I want to find out about my prototype?


## [linkit] sources: Sources

_Course pages on this site, and the NASA value of Exercise 5. The other numbers in this lesson are example data that the exercises give; they come from no source. The standard value $g=9.81\,\text{m/s}^2$ is MAFY's. Check the details of any real part in its data sheet._

- Mission Projects (this site) transatlantic-mission-projects.html
- Book Club (this site) transatlantic-book-club.html
- NASA Earth fact sheet (volumetric mean radius $6371\,\text{km}$, escape velocity $11.186\,\text{km/s}$) https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
