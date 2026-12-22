# Review packet: Lesson 12 · Engineering Lab III: Improve (71.10l)

You review the whole page `transatlantic-lesson-12.html` (source `jaksot/transatlantic/lessons/lesson-12.json`). Course: ENA/FY Transatlantic Space Camp, students 16-19, English only (non-native speakers), 75-minute lesson: input 5 / work 60 / wrap-up 10 min. The blueprint row (section 3) for lesson 12: "Reads partner feedback; lists weaknesses; changes the design; retests; fills in the before-and-after table"; thread MP and MAG evidence; almost all hands-on, as the teacher's brief asks (brief: review experimental findings, analyse international peer feedback, identify weaknesses, modify designs, conduct additional tests, compare versions, evaluate functionality and user benefit; introduce iterative engineering design; provide a simple before-and-after comparison template; deliverable: improved prototype or simulation and documented evidence of development). Lessons 2, 5, 7 and 8 are the models; the template and rules are in `docs/audits/2026-12-10-tsc-lessonit/LESSON_TEMPLATE.md` (no promises, no names or logos, no student-data collection, safety first, values with units in LaTeX, decimal point, a model solution for every exercise). Earlier reviewers asked for: a safety line for batteries, honest rounding, "caused by" rather than "put down to", exercise levels that match their difficulty, no claim a source does not make, figure labels that agree with the text.

(Round 2: the page text changed after round 1; the source file lessons/lesson-12.json is the truth, this packet is round 1 and stale. Read the round-1 report of your own kind in this folder and check that its findings are fixed and nothing new broke.)

Sources: one outside page was opened and read, the NASA page linked in Sources (first ASPIRE flight carried almost an exact copy of the 2012 Mars Science Laboratory parachute; the second and third carried chutes of similar dimensions but reinforced with stronger materials and stitching; on 3 Oct 2018 the team determined the strengthened parachute had passed its tests; the page says the load was about 85 % above what is expected at Mars; one parachute flies to Mars). The page does not state why the first flight carried the old design; Exercise 6 says so. The current formula I = Q/t (Exercise 2) is MAFY's (repository `docs/fy6/kaavanimet.tsv`). All readings in figures and exercises are made-up example values, labelled so. Figures: `jaksot/transatlantic/kuvat/l12-improve-loop.svg`, `l12-before-after.svg` (drawn in the site palette).

Screenshots: `after-390-NN.png` (17 tiles) and `after-1280-NN.png` (12 tiles) in this folder (the whole page, every closed box opened). Open ALL of them, not a sample, and say in your report how many you opened.

Report format: VERDICT PASS or FAIL, then Major / Minor findings with block id and one line of evidence. Write the report to the file named in your task.

---


## [teksti] question: Essential question

How can we improve our solution using evidence and feedback?

## [kuva] fig-loop: 

ALT: A loop of four boxes joined by arrows. Box 1, Test, five or more tries, leads to box 2, Read the evidence, then to box 3, Change one thing only, then to box 4, Test again the same way. An arrow labelled repeat leads from box 4 back to box 1.
CAPTION: Figure 1. The improvement loop. Engineers go round it until the prototype meets the pass criterion that was set before the test. The drawing was made for this course.

## [lista] objectives: Learning objectives

_By the end of this lesson you can:_

- read your test record and your partner team's feedback and list the weaknesses of your first prototype;
- choose the weakness that matters most and change one thing to deal with it;
- test the new version in the same way as the old one and give the mean and the range of both;
- fill in a before-and-after table and say whether the change helped, using the change in the mean and the range as evidence;
- say who the change helps and what it costs.

## [kappale] question-2: 

Today your team improves the prototype that you built in Lesson 7 and tested in Lesson 8. The lesson takes $75\,\text{min}$: $5\,\text{min}$ of input (this part of the page), then $60\,\text{min}$ of work and $10\,\text{min}$ of wrap-up. Almost all the time is hands-on. A first prototype is never the last one. Engineers improve a design by testing it, reading the evidence, changing it and testing again.

## [lista] activities: Today's activities

_Input · $5\,\text{min}$. Your task for this part: decide what evidence you will use to choose your change._

1. Read how the improvement loop works and how to tell a real improvement from chance ($5\,\text{min}$).

## [lista] concepts: Key concepts

_Six ideas carry the lesson._

- Iterative design repeats a loop: test, read the evidence, change one thing, test again.
- Evidence comes from your own test record and from feedback. Good feedback is about one thing, says what was seen and ends with a question.
- Change one thing at a time. If you change two, you cannot tell which one helped.
- Test the new version in the same way as the old one: same plan, same tool, same number of tries.
- The change in the mean is the mean after minus the mean before. A change smaller than the range may be only chance.
- A better prototype must still serve its user, so check the pass criterion and the user's need.

## [taulukko] vocabulary: Key vocabulary

| Word | What it means | Example |
|---|---|---|
| iteration | one turn of the loop: test, read, change, test again | The second iteration gave a faster rover. |
| version | one stage of a design, numbered | Version 2 has new wheels. |
| feedback | what other people tell you about your work | The feedback asked how we measured. |
| evidence | readings, failures and observations that support a claim | Our evidence is five readings. |
| weakness | a part of the design that does not meet the aim | The weakness is the loose lid. |
| before and after | the same test on the old and the new version | The before-and-after table shows the change. |
| change | the value after minus the value before | The change in the mean is $-0.9\,\text{s}$. |
| trade-off | something you give up to gain something else | A thicker wall keeps heat in but is heavier. |
| user benefit | how the solution helps the person who uses it | The user benefit is a longer battery life. |
| improvement | a change that makes the result better, shown by evidence | The test shows a real improvement. |

## [teksti] loop: The improvement loop

Figure 1 shows how engineers improve a design. You test it, read the evidence, change one thing and test again in the same way. One turn of the loop is an iteration. Each stage of the prototype is a version: version 1 is the one you built in Lesson 7, and today you make version 2.

## [teksti] evidence: Where does the evidence come from?

There are two sources. The first is your own test record from Lesson 8: the readings, the failures and the pass criterion. The second is feedback from other people: your partner team's reply to your project update and the questions of your classmates.

If no reply has arrived, work from your own record and ask a classmate from another team to look at your prototype. The improvement does not wait for a reply.

## [taulukko] feedback-kinds: Reading feedback

| Kind of feedback | Example (made up) | What to do |
|---|---|---|
| A question about your test | “Did you keep the amount of water the same?” | Check your plan. If the answer is no, repair the plan first. |
| An observation | “The lid came off when we shook it.” | Add it to your list of weaknesses. |
| An opinion without a reason | “It looks bad.” | Ask what they saw. Act on it only if you find evidence. |
| A suggestion | “Use a bigger battery.” | Treat it as an idea. Test it as your one change, then see. |

## [teksti] choose: Choose what to change

List the weaknesses that you found: a failed try, a reading that missed the pass criterion, a question from your partner team. Then choose one. A good choice has evidence in your record, matters for the user and can be changed and retested in the time you have.

Every change has a price. A thicker wall keeps a cup warm for longer, but it is heavier. This is a trade-off. Write down what could get worse before you start.

## [teksti] real: Did the change help?

Test version 2 in exactly the same way as version 1, with the same number of tries. Then find the mean and the range of both versions and the change in the mean. Check also that the change is larger than the resolution of your tool (Lesson 8).

## [kappale] change-f: 

$$\Delta x=x_\text{after}-x_\text{before}$$

## [kappale] rel-f: 

$$\text{relative change}=\frac{\Delta x}{x_\text{before}}\cdot100\,\%$$

## [kappale] change-2: 

Here $x_\text{before}$ and $x_\text{after}$ are the means of version 1 and version 2, and $\Delta x$ is the change in the mean. For panel A of Figure 2 the means are $15.0\,\text{s}$ and $13.0\,\text{s}$, so $\Delta x=-2.0\,\text{s}$, which is $-13\,\%$ of $15.0\,\text{s}$. A negative change in a time means that version 2 is faster.

## [kuva] fig-ba: 

ALT: Two panels, each with a time axis from 12.5 to 15.5 seconds and two rows of five markers. In panel A the before row (circles) spreads from 14.6 to 15.4 and the after row (squares) from 12.7 to 13.3, so the rows do not overlap and the change of minus 2.0 seconds is larger than both ranges. In panel B the before row spreads from 14.6 to 15.4 and the after row from 14.3 to 15.1, so the rows overlap and the change of minus 0.3 seconds is smaller than the ranges. A dashed line marks each mean.
CAPTION: Figure 2. Before and after: circles are the five readings of version 1, squares those of version 2, a bar is the range and a dashed line is the mean. In A the change is larger than both ranges. In B it is smaller, so the test cannot tell the versions apart. The readings are example values; the drawing was made for this course.

## [teksti] rule: How to decide

If the change in the mean is larger than both ranges, as in panel A, the change probably helped. If it is smaller than the ranges, as in panel B, the readings of the two versions overlap and you cannot say. Then make the change bigger or find out why the readings spread. This is a rule of thumb for this course. Lesson 9 gives you more tools.

## [teksti] nasa: Example: a parachute improved between flights

Before Perseverance flew to Mars, NASA tested its parachute in a series of test flights on a sounding rocket. The first flight carried almost an exact copy of the parachute that helped to land the Mars Science Laboratory rover in 2012. The second and third flights carried parachutes of similar dimensions, made stronger with new materials and stitching. In October 2018 NASA's managers decided that the strengthened parachute had passed its tests.

The mission carries only one parachute, so it had to be tested and improved on Earth first. NASA kept the dimensions similar and compared the versions in the same kind of test.

## [taulukko] template: Before-and-after table

_Copy this table into your notebook. It is the only template you need today._

| Row | Version 1 (before) | Version 2 (after) |
|---|---|---|
| The one thing that is different | Nothing: the first version | Write the change in one sentence |
| Readings with units | From your Lesson 8 record | Your new test record, at least five tries |
| Mean and range | Write both, with units | Write both, with units |
| Change in the mean |   | Value, unit and per cent |
| Pass criterion met? | Yes or no | Yes or no |
| Failures seen | From your record | From your new record |
| Trade-off: what got worse? |   | Write it, or write “nothing we saw” |
| Who benefits, and how? |   | One sentence about the user |

## [taulukko] language: English for improving

_Use these frames in your table and in your feedback._

| Purpose | Frame |
|---|---|
| Describe a weakness | “The weakness is … . The evidence is … .” |
| Say what you changed | “In version 2 we changed … . Everything else stayed the same.” |
| Compare the versions | “The mean changed from … to … , a change of … . The ranges are … and … .” |
| Draw a conclusion | “The change [helped / did not help], because … .” |
| Give feedback | “We noticed … . Could you tell us … ?” |

## [lista] work-activities: Today's activities, part 2: work

_Work · $60\,\text{min}$. Your task for this part: find out whether version 2 is better than version 1, and show the evidence._

1. Read the safety rules, then read your test record and the partner feedback and list the weaknesses ($10\,\text{min}$).
1. Choose one weakness, write the change and your prediction ($5\,\text{min}$).
1. Make the change ($20\,\text{min}$).
1. Test version 2 in the same way, at least five tries ($15\,\text{min}$).
1. Fill in the before-and-after table, decide whether the change helped and share it ($10\,\text{min}$).

## [lista] equipment: What you need

- Your prototype or simulation (version 1) from Lessons 7 and 8, with your test plan and your test record.
- The materials and tools that your teacher gives you for the change.
- A notebook for the weakness list and the before-and-after table.
- Your partner team's reply to your update, if one has arrived. Your teacher shares it.
- A phone or camera to take one picture of each version. Take pictures of the objects only, with no people in them.

## [lista] safety: Safety first

_Read this before you change anything._

- Change only the prototype from Lesson 7, with the parts and the supply your teacher gave you: USB or batteries, at most $5\,\text{V}$. Never use the mains.
- Disconnect the power before you change a wire or a part. Connect it again only when your partner has checked the wiring.
- Cut, drill or glue only with the tools and materials that your teacher gives you, where your teacher says. No soldering iron, hot-glue gun or heat gun today.
- If you use water, use warm water only, never boiling, and wipe up spills at once.
- Tests that move, drop or launch something are done where your teacher says, with other people standing clear.
- If a part gets hot, makes a smell or smokes, unplug it and tell your teacher.
- Do not use damaged or swollen batteries, and no lithium cells unless your teacher gives them to you.
- Follow the safety rules of your school. If you are not sure, ask before you start.

## [teksti] step1: Step 1 · Read the evidence and list the weaknesses

Read your test record from Lesson 8: the failures, the readings that missed the pass criterion and the biggest spread. Then read your partner team's feedback, if it has arrived, and sort each piece with the table of feedback kinds. Write two to five weaknesses, each with its evidence: a reading, a failure or a question.

## [taulukko] weak-list: Weakness list

_Copy the table into your notebook. Add rows if you need them._

| Weakness | Evidence | Matters for the user (high, medium, low) | Can we change it today? (yes, no) |
|---|---|---|---|
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |

## [teksti] step2: Step 2 · Choose one change and predict

Choose the weakness that has evidence, matters most to the user and can be changed in $20\,\text{min}$. Write the change, a prediction with a number and the trade-off. A frame: “I predict that version 2 will [result], because [reason]. The mean time will be about [value].” Keep the pass criterion from Lesson 8. If you change it, say why before the test, not after.

## [teksti] step3: Step 3 · Make version 2

Change only the thing that you chose. Take a photo and a note of version 1 first, so that you can see what changed. If the room, the battery or the water is not the same as in Lesson 8, test version 1 again too, so that both versions are tested in the same conditions. Write down what you changed, with a sketch or a picture of the object.

## [teksti] step4: Step 4 · Test version 2 in the same way

Follow your test plan from Lesson 8: same tool, same number of tries, same things kept the same. Use the same test record table, with a new page. Write each reading as soon as you have it and write every failure. Then find the mean and the range of version 2.

## [teksti] step5: Step 5 · Fill in the table and decide

Fill in the before-and-after table. Find the change in the mean and the change in per cent. Compare the change with both ranges. Then write two or three sentences with the frames: did version 2 help, what is the evidence and what will you do next? A change that did not help is a result too. Write it down.

## [teksti] step6: Step 6 · Share and ask

If your teacher has a call with the partner team in this lesson, show version 2 and the table for a few minutes and ask for feedback. If not, your teacher sends a short video or a picture with the table through the school's channel, and the feedback comes back as text. This page does not send or save anything. Your table stays in your notebook until your teacher shares it.

## [lista] further: Go further (optional)

_If you finish early, choose one._

- Make version 3 with a second change and test it in the same way. Does the second change add to the first?
- Write the trade-off of your change in two sentences: what did it cost and was it worth it?
- Ask your partner team to run your test on their own version, so that you can compare the changes.

## [teksti] challenge: Engineering challenge: a conclusion that holds up

Give your before-and-after table to a team that did not write it. They read it and mark one claim that the data supports and one claim that the data does not support, for example “better” when the change is smaller than the ranges. Fix your conclusion and the table.

## [taulukko] challenge-criteria: What a good before-and-after report shows

| Part | Good evidence |
|---|---|
| The change | Only one thing differs between the versions, and it is written down |
| The test | Same plan, same tool and same number of tries for both versions |
| The data | Mean and range of both versions, and the change with sign and unit |
| The conclusion | Helped or did not help, backed by the change and the ranges |
| The user | Who benefits, and what the trade-off is |

## [lista] challenge-steps: Challenge steps

_Do this only if your table is finished early; otherwise do it at the start of the next lesson._

1. Swap tables with another team and read theirs without asking questions.
1. Mark one claim the data supports and one it does not. Write your feedback in three sentences: “We noticed … . Could you tell us … ?”
1. Read the feedback that you got and correct your conclusion.

## [teksti] ex1: Exercise 1 · Level 1

_Write your work in your notebook, symbols first and then numbers with units. Open a solution only after you have tried._

A team times a small rover on a ramp, five tries for each version. Version 1: $9.6$, $9.9$, $9.4$, $9.8$ and $9.7\,\text{s}$. Version 2, with new wheels: $8.8$, $8.6$, $9.0$, $8.7$ and $8.9\,\text{s}$. Find the mean and the range of each version and the change in the mean. Is the change larger than both ranges? (The readings are example data.)

## [avattava] sol-ex1: Show solution to exercise 1

Given: five times for each version. Asked: the means $t_1$ and $t_2$, the ranges and the change $\Delta t$.

Principle: the mean is the sum divided by the number of readings, the range is the largest minus the smallest, and the change is the mean after minus the mean before. No unit conversion is needed. The sums are $48.4\,\text{s}$ and $44.0\,\text{s}$.

$$\begin{aligned}t_1&=\frac{9.6+9.9+9.4+9.8+9.7}{5}\,\text{s}\\&=\frac{48.4}{5}\,\text{s}\\&=9.68\,\text{s}\approx9.7\,\text{s}\end{aligned}$$

$$\begin{aligned}t_2&=\frac{8.8+8.6+9.0+8.7+8.9}{5}\,\text{s}\\&=\frac{44.0}{5}\,\text{s}\\&=8.80\,\text{s}\approx8.8\,\text{s}\end{aligned}$$

$$\begin{aligned}\Delta t&=t_2-t_1\\&=8.80\,\text{s}-9.68\,\text{s}\\&=-0.88\,\text{s}\approx-0.9\,\text{s}\end{aligned}$$

$$\begin{aligned}\text{range}_1&=9.9\,\text{s}-9.4\,\text{s}=0.5\,\text{s}\\\text{range}_2&=9.0\,\text{s}-8.6\,\text{s}=0.4\,\text{s}\end{aligned}$$

Answer: the means are $9.7\,\text{s}$ and $8.8\,\text{s}$, the ranges $0.5\,\text{s}$ and $0.4\,\text{s}$, and the change is $-0.9\,\text{s}$, one decimal as the readings have. The change is larger than both ranges, so version 2 is probably faster. Check: the slowest reading of version 2 ($9.0\,\text{s}$) is faster than the fastest of version 1 ($9.4\,\text{s}$), so the readings do not overlap.

## [teksti] ex2: Exercise 2 · Level 2

A logger is powered by a battery that holds $2000\,\text{mAh}$. Version 1 of the logger draws $80\,\text{mA}$. In version 2 the team switches the display off, and the logger draws $50\,\text{mA}$. How long does the battery last with each version? Give the change in hours and in per cent. Assume the battery gives the same charge at both currents. (The values are example data; a real battery gives a little less at a larger current.)

## [avattava] sol-ex2: Show solution to exercise 2

Given: charge $Q=2000\,\text{mAh}$, currents $I_1=80\,\text{mA}$ and $I_2=50\,\text{mA}$. Asked: the times $t_1$ and $t_2$, the change $\Delta t$ and the relative change.

Principle: the current is the charge that flows in one unit of time, $I=Q/t$ (MAFY). Solve for the time first: $t=Q/I$. Both quantities have the prefix milli, so $\text{mAh}/\text{mA}=\text{h}$ and no conversion is needed.

$$\begin{aligned}t_1&=\frac{Q}{I_1}=\frac{2000\,\text{mAh}}{80\,\text{mA}}=25\,\text{h}\\t_2&=\frac{Q}{I_2}=\frac{2000\,\text{mAh}}{50\,\text{mA}}=40\,\text{h}\end{aligned}$$

$$\begin{aligned}\Delta t&=t_2-t_1=40\,\text{h}-25\,\text{h}=15\,\text{h}\\\frac{\Delta t}{t_1}&=\frac{15\,\text{h}}{25\,\text{h}}=0.60=60\,\%\end{aligned}$$

Answer: the battery lasts $25\,\text{h}$ with version 1 and $40\,\text{h}$ with version 2, which is $15\,\text{h}$ or $60\,\%$ longer. Check: the time is inversely proportional to the current, and $80/50=1.6$, so $1.6\cdot25\,\text{h}=40\,\text{h}$.

## [teksti] ex3: Exercise 3 · Level 2

In version 2 of a rover a team changes the wheels, the battery and the angle of the ramp, all at the same time. The mean time falls from $9.7\,\text{s}$ to $8.8\,\text{s}$. A teammate says: “The new wheels made it faster.” Why can the team not say this? Describe a better plan.

## [avattava] sol-ex3: Show solution to exercise 3

Principle: a fair comparison changes one thing and keeps everything else the same. Then a difference in the result has one possible cause.

1. Three things changed at once. A steeper ramp or a stronger battery could have made the rover faster, with the old wheels. The test cannot tell which change did it.

2. The angle of the ramp is part of the test, not of the rover. It must be the same for both versions, or the two times are not comparable at all.

3. A better plan: keep the ramp the same. Make version 2a with only the new wheels and version 2b with only the new battery. Test each at least five times in the same way and give the mean and the range. Compare each with version 1.

Answer: with three changes at once the cause is unknown. Check: in the better plan each version differs from version 1 in only one thing, so each difference has one cause.

## [teksti] ex4: Exercise 4 · Level 2

Four pieces of feedback arrive for a team's insulated cup (made-up examples): (a) “It looks nice.” (b) “In your table, tries 2 and 4 differ by $1.2\,\text{K}$. Did you use the same amount of water each time?” (c) “The lid fell off when we turned the cup over.” (d) “You should use a thicker wrap.” For each piece say which kind of feedback it is and what the team does next.

## [avattava] sol-ex4: Show solution to exercise 4

Principle: sort feedback by what it contains. Evidence and questions about the test come first. An opinion needs a reason and a suggestion is an idea to test.

(a) An opinion without a reason. The team can ask what the partners noticed. It gives nothing to change yet.

(b) A question about the test. The team checks its plan and its record. If the amounts of water differed, it fixes the plan and repeats the test. This is the most useful piece, because it points at a reading.

(c) An observation. The team writes “the lid falls off when the cup is turned over” on its weakness list and checks whether it matters for the user.

(d) A suggestion. The team treats a thicker wrap as one possible change, tests it in the same way and then decides.

Answer: (b) and (c) give evidence, (d) is an idea, (a) gives nothing to act on. Check: each next step either changes the plan or the list, or is a question, so the team does not change the design because of an opinion.

## [teksti] ex5: Exercise 5 · Level 3

A team adds a layer of foam to a cup of warm water. In $10\,\text{min}$ the temperature of the water falls by these amounts, five tries each. Version 1: $12.5$, $13.1$, $12.0$, $12.8$ and $12.6\,\text{K}$. Version 2, with the foam: $11.9$, $12.7$, $11.6$, $12.5$ and $12.2\,\text{K}$. The thermometer has a resolution of $0.1\,\text{K}$. Did the foam help? Write the conclusion in two sentences and say what the team should do next. (The readings are example data.)

## [avattava] sol-ex5: Show solution to exercise 5

Given: five falls in temperature for each version, resolution $0.1\,\text{K}$. Asked: whether the foam helped.

Principle: compare the change in the mean with both ranges and with the resolution. A smaller fall means better insulation. The sums are $63.0\,\text{K}$ and $60.9\,\text{K}$.

$$\begin{aligned}\Delta\vartheta_1&=\frac{63.0}{5}\,\text{K}=12.6\,\text{K}\\\Delta\vartheta_2&=\frac{60.9}{5}\,\text{K}=12.18\,\text{K}\approx12.2\,\text{K}\end{aligned}$$

$$\begin{aligned}\text{change}&=12.18\,\text{K}-12.6\,\text{K}\approx-0.4\,\text{K}\\\text{range}_1&=13.1\,\text{K}-12.0\,\text{K}=1.1\,\text{K}\\\text{range}_2&=12.7\,\text{K}-11.6\,\text{K}=1.1\,\text{K}\end{aligned}$$

Answer: the change of $-0.4\,\text{K}$ is larger than the resolution of $0.1\,\text{K}$ but much smaller than both ranges of $1.1\,\text{K}$. The readings overlap, since $12.7\,\text{K}$ with foam is larger than $12.0\,\text{K}$ without it. Conclusion: “The foam may help, but our test cannot show it, because the change in the mean is smaller than the ranges.”

Next: find out why the readings spread (the same amount of water, the same start temperature, the same lid, the same place), or make the change bigger with a thicker layer, then test again in the same way. Check: a change of $0.4\,\text{K}$ in a spread of $1.1\,\text{K}$ is the situation of panel B in Figure 2.

## [teksti] ex6: Exercise 6 · Level 3

Read the NASA example in this lesson. (a) The first test flight carried almost an exact copy of the parachute used in 2012. Why is it useful to test the old design first? (b) The later parachutes had similar dimensions but stronger materials and stitching. What does keeping the dimensions similar do for the comparison? (c) NASA changed the materials and the stitching together. What can the tests show about this change, and what can they not show?

## [avattava] sol-ex6: Show solution to exercise 6

Principle: an improvement is shown by comparing a new version with an old one in the same kind of test. The page does not state NASA's reasons, so the answers below are the general reasons.

(a) The old design is the “before”. Testing it first shows how a known design behaves in this test, so the later results have something to be compared with.

(b) The size and the shape are kept, so the difference in the result comes from the stronger materials and stitching and not from a different size. It makes the comparison fairer.

(c) The tests can show that the strengthened parachute survived the load and that it passed. They cannot show whether the materials or the stitching mattered more, because both changed together. In your own project change one thing at a time, unless you only need to know whether the whole package passes.

Answer: see (a), (b) and (c). Check: each answer links the change to what was kept the same, as in your own before-and-after table.

## [lista] wrapup: Wrap-up: Mission Log entry

_$5\,\text{min}$, then the self-check ($2\,\text{min}$) and the check yourself ($3\,\text{min}$). Write your entry in your notebook. Keep your before-and-after table, both test records and the pictures with it. Nothing on this page saves or sends what you write._

1. What was the weakness of version 1, what did we change, and what was the evidence? One sentence with “because”.
1. What are the mean and the range of version 1 and version 2, and what is the change? Two sentences, with units.
1. Did the change help the user, what did it cost and what do we do next? One or two sentences.

## [lista] selfcheck: Self-check: yes or not yet

_Answer “yes” or “not yet” for each statement in your notebook. “Not yet” shows your next step. It is not a mark or a grade, and nothing is saved or sent._

- I can point to the one change that I made and the evidence that led to it.
- Both versions were tested in the same way.
- I give the mean, the range and the change with units.
- My conclusion matches the data, also when the change did not help.
- I can say who the change helps and what it costs.

## [lista] exit: Check yourself

_Answer in your notebook in one sentence each, then open the answers ($3\,\text{min}$)._

1. Why do you change only one thing between version 1 and version 2?
1. Version 1 has a mean of $20.1\,\text{s}$ and a range of $0.6\,\text{s}$. Version 2 has a mean of $19.3\,\text{s}$ and a range of $0.5\,\text{s}$. Did the change help?
1. A partner team writes “Your design is bad.” What do you do?

## [avattava] sol-check: Show answers to the check questions

1. If you change two things, you cannot tell which one caused a difference. With one change, the difference has one cause.

2. The change in the mean is $\Delta x=19.3\,\text{s}-20.1\,\text{s}=-0.8\,\text{s}$.

$$\begin{aligned}\Delta x&=x_\text{after}-x_\text{before}\\&=19.3\,\text{s}-20.1\,\text{s}\\&=-0.8\,\text{s}\end{aligned}$$

The change of $0.8\,\text{s}$ is larger than both ranges ($0.6\,\text{s}$ and $0.5\,\text{s}$), so the change probably helped.

3. Thank them and ask what they saw: which reading, which failure or which use. An opinion without a reason is not evidence. Add it to the weakness list only when they or your own record give evidence.

## [teksti] project: How this lesson feeds your project

The before-and-after table is the main evidence in your Mission Project that the prototype works better and who it helps. Pictures of version 1 and version 2 (objects only), the two test records and your conclusion can go into your project documents, and the change with its ranges can become a figure or a sentence in your magazine article.

## [teksti] next: Next steps

In Lesson 13 you write your team's science article from a scaffold, and every student writes one labelled section. Bring your before-and-after table, your two test records and the pictures of both versions.

## [linkit] sources: Sources

_The NASA statements in the lesson and in Exercise 6 are read from this NASA page. The readings in the figure and in the exercises are made-up example values for practice. The mean, the range, the change and the per cent are standard school mathematics, and the current formula $I=Q/t$ in Exercise 2 is MAFY's._

- NASA: ASPIRE Test Confirms Mars 2020 Parachute a Go: https://www.nasa.gov/missions/mars-2020-perseverance/third-aspire-test-confirms-mars-2020-parachute-a-go/


## Stages
[{"id": "start", "title": "Start", "blocks": ["question", {"beside": ["fig-loop", "objectives"]}, "question-2", "activities", "concepts"]}, {"id": "learn", "title": "Learn", "blocks": ["vocabulary", "loop", "evidence", "feedback-kinds", "choose", "real", "change-f", "rel-f", "change-2", "fig-ba", "rule", "nasa", "template", "language"]}, {"id": "investigate", "title": "Investigate", "blocks": ["work-activities", ["equipment", "safety"], "step1", "weak-list", "step2", "step3", "step4", "step5", "step6", "further"]}, {"id": "challenge", "title": "Challenge", "blocks": ["challenge", "challenge-criteria", "challenge-steps"]}, {"id": "exercises", "title": "Exercises", "blocks": [{"task": ["ex1", "sol-ex1"]}, {"task": ["ex2", "sol-ex2"]}, {"task": ["ex3", "sol-ex3"]}, {"task": ["ex4", "sol-ex4"]}, {"task": ["ex5", "sol-ex5"]}, {"task": ["ex6", "sol-ex6"]}]}, {"id": "wrap-up", "title": "Wrap-up", "blocks": ["wrapup", "selfcheck", "exit", "sol-check", "project", "next", "sources"]}]