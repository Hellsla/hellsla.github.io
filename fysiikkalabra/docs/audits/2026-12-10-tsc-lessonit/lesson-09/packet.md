# Review packet: Lesson 9 · Data Lab (71.10i)

You review the whole page `transatlantic-lesson-9.html` (source `jaksot/transatlantic/lessons/lesson-09.json`). Course: ENA/FY Transatlantic Space Camp, students 16-19, English only (non-native speakers), 75-minute lesson: input 20 / work 45 / wrap-up 10 min (blueprint: tabulate and graph own data; mean and spread by hand and with a tool; two sources of error; results paragraph with sentence starters; compare with partner data if received; only mean, range, simple spread and uncertainty by repeat, no statistics beyond upper secondary maths; comparison optional). House rules: no promises, no names, no logos, no student-data collection, safety first, values with units in LaTeX, decimal point, model solution for every exercise. 

Sources: NO outside source was cited. Every number (Figure 1, Figure 2, Table 1, exercises) is made-up example data, labelled so. No MAFY constant is used. The factor 5/9 (a temperature difference of 1 °F is 5/9 K) is the definition of the Fahrenheit scale; the NIST page was not reachable from the session (host blocked), so it is not cited. The rule "uncertainty = half the range" is declared on the page as a simple rule of this course. Figures (drawn for the course): `jaksot/transatlantic/kuvat/l09-graph-parts.svg`, `l09-two-groups.svg`.

ROUND 3 (after round 2: Table 3 headings now carry units and its lead says the data is made up; Table 1 headings carry (K); Sources names Table 3; Step 1 names Table 3; reports science-round2.md, visual-round2.md, pedagogy-round2.md). ROUND 2: the page was revised after round 1 (see science-round1.md, pedagogy-round1.md, visual-round1.md in this folder): Table 1 headings are plain text (the stacked table cannot render LaTeX in a heading; a shared-component issue left to the coordinator), Table 3 is a raw practice data set for a team with no data, exercises are marked as outside the 75 min, the systematic-error sentence, ex6 significant figures, ex4 hedge and several minors were fixed. Verify the fixes and look for anything new.

Screenshots: `after-390-NN.png` (18 tiles) and `after-1280-NN.png` (11 tiles) in this folder, 1800 px tiles of the whole page with every closed box opened. Please open ALL of them (earlier reviewers opened only some).

Report format: VERDICT PASS or FAIL, then Major / Minor findings with block id and one line of evidence.

---


## [teksti] question: Essential question

What does our evidence actually tell us?

## [kuva] fig-graph: 

ALT: A line graph. The horizontal axis is time in minutes from 0 to 10. The vertical axis is temperature in degrees Celsius from 40 to 65. Six pink dots fall from 60.0 degrees at 0 minutes to 44.5 degrees at 10 minutes. A smooth blue curve runs close to the dots and bends, falling faster at the start than at the end. Two notes say that each dot is one reading and that the curve follows the trend.

CAPTION: Figure 1. A graph that can be read alone: each axis has a quantity and a unit, the dots are the readings and the curve follows the trend. The readings are example values for a cooling cup, made up for this course.


## [lista] objectives: Learning objectives

By the end of this lesson you can:

- organise readings in a table and draw a graph with labelled axes and units;
- give the mean, the range and a simple uncertainty of repeated readings;
- say whether two results really differ or whether the difference is lost in the spread;
- name two sources of error and say how each one could change the result;
- write a results paragraph in English that claims only what the evidence supports.

## [kappale] question-2: 

Today your team looks at the data from Lesson 8. The lesson takes $75\,\text{min}$: $20\,\text{min}$ of input (this part of the page), then $45\,\text{min}$ of work and $10\,\text{min}$ of wrap-up. Data is not the answer by itself. Your job is to say what the data shows, how sure you are and what it does not show. If your team has no data yet, use the practice readings in Table 3 (Investigate stage) and do every step with them.

## [lista] activities: Today's activities

Input · $20\,\text{min}$. Your task for this part: decide which quantity goes on which axis of your graph.

- Read how to organise readings and draw a graph ($6\,\text{min}$).
- Read about the mean, the range and uncertainty, and how to tell whether two results differ ($8\,\text{min}$).
- Read about sources of error, look at the English frames and at an example results paragraph ($6\,\text{min}$).

## [lista] concepts: Key concepts

Six ideas carry the lesson.

- A table comes first: one row per try, a quantity and a unit in each column heading.
- A graph has the changed quantity on the horizontal axis, the measured quantity on the vertical axis, a unit on each axis and the dots for the readings.
- The mean is the centre of the readings. The range is the largest minus the smallest. Half the range is a simple uncertainty.
- With this course's simple rule, two results differ only if the difference is larger than the spread of the readings. If the intervals overlap, you cannot tell.
- Random errors change from try to try and spread the readings. A systematic error moves all readings the same way, and repeating does not remove it.
- Evidence “suggests” or “supports”. It does not “prove”, and it always has limits.

## [taulukko] vocabulary: Key vocabulary

| Word | What it means | Example |
| data | the readings and other facts you collect | Our data is in a table. |
| table | readings in rows and columns | Each row of the table is one try. |
| axis | the line on a graph that shows one quantity | The horizontal axis shows time in minutes. |
| scale | the equal steps of numbers along an axis | The scale goes up in steps of $5\,{}^\circ\text{C}$. |
| trend | the general way the readings change | The trend is down: the cup cools. |
| mean | the sum of the readings divided by their number | The mean drop is $9.7\,\text{K}$. |
| range | the largest reading minus the smallest | The range is $1.5\,\text{K}$. |
| uncertainty | how far the true value could be from the result | The result is $9.7\pm0.8\,\text{K}$. |
| random error | an error that changes from try to try | The reading was taken a second late. |
| systematic error | an error that moves all readings the same way | The thermometer reads $1.5\,\text{K}$ too high. |
| repeatable | giving nearly the same result each time | The test is repeatable: the range is small. |
| interval | the mean minus the uncertainty up to the mean plus the uncertainty | The interval is $8.9$ to $10.5\,\text{K}$. |
| outlier | a reading far from all the others | One reading of $14\,\text{K}$ is an outlier. |
| evidence | data that supports or does not support a claim | The evidence supports our claim. |
| claim | a statement that you say is true | Our claim is that wool keeps the water warmer. |

## [teksti] organise: Organise the readings

Start with a table. Write one row for each try and one column for each quantity. Put the quantity and the unit in the column heading, for example “drop in temperature $\Delta\vartheta\ (\text{K})$”, and write only numbers in the cells. Keep every reading, even a strange one. If a reading looks wrong, mark it and write why. You decide later what to do with it, and you say so in your report.

Table 1 shows example data for a cup test: the drop in temperature $\Delta\vartheta$ of warm water in two cups after $10\,\text{min}$, five tries each. Every number in the table is in kelvin ($\text{K}$). The rows at the bottom are worked out in the next steps.

## [taulukko] data-table: Table 1 · Example data and its calculation

CAPTION: Example data, made up for this course. Both cups held the same amount of warm water and stood side by side

| Try | Foil cup (K) | Wool cup (K) |
| $1$ | $9.5$ | $7.0$ |
| $2$ | $10.0$ | $7.5$ |
| $3$ | $9.0$ | $6.5$ |
| $4$ | $10.5$ | $8.0$ |
| $5$ | $9.5$ | $7.0$ |
| Sum | $48.5$ | $36.0$ |
| Mean, sum $/\,5$ | $9.7$ | $7.2$ |
| Range, largest $-$ smallest | $1.5$ | $1.5$ |
| Half the range | $0.75$ | $0.75$ |
| Result, mean $\pm$ uncertainty | $9.7\pm0.8$ | $7.2\pm0.8$ |

## [teksti] graph: Draw the graph

A graph lets the eye see what a table hides. Put the quantity you change on the horizontal axis and the quantity you measure on the vertical axis. Write the quantity and the unit on each axis. Choose a scale with equal steps that fills most of the graph, and say so if an axis does not start at zero. Mark every reading with a dot. Figure 1 shows a trend, so the curve follows the dots without joining them one by one.

If you compare two conditions, as in Table 1, draw a dot plot like Figure 2 instead: the readings of each condition in a column, with the mean marked and the range shown by a bracket. Never draw a line between conditions: there is nothing between “foil” and “wool”.

## [kuva] fig-groups: 

ALT: A dot plot of temperature drop in kelvin from 6 to 11. For the foil cup five dots lie between 9.0 and 10.5 with a dashed mean line at 9.7. For the wool cup five dots lie between 6.5 and 8.0 with a dashed mean line at 7.2. A bracket beside each column shows its range. A scale bar between 8.0 and 9.0 marks a gap of 1.0 kelvin between the two ranges.

CAPTION: Figure 2. The data of Table 1. The brackets show the ranges. The two ranges do not overlap: there is a gap of $1.0\,\text{K}$ between the smallest drop of the foil cup and the largest drop of the wool cup. The readings are example values.


## [teksti] mean-range: Mean, range and uncertainty

The mean tells you the centre of your readings. The range tells you how far they spread. For a simple uncertainty, take half the range. Then give the result as the mean, plus and minus the uncertainty, with the unit.

## [kappale] mean-f: 

$$x_\text{mean}=\frac{x_1+x_2+\dots+x_n}{n}$$

## [kappale] range-f: 

$$\text{range}=x_\text{max}-x_\text{min}$$

## [kappale] unc-f: 

$$\Delta x\approx\frac{x_\text{max}-x_\text{min}}{2}$$

## [kappale] res-f: 

$$x=x_\text{mean}\pm\Delta x$$

## [kappale] unc-2: 

Here $x_1,\dots,x_n$ are the $n$ readings and $\Delta x$ is the uncertainty. For the foil cup in Table 1, $\Delta x\approx1.5\,\text{K}/2=0.75\,\text{K}$. Round the uncertainty to one significant figure, $0.8\,\text{K}$, and give the mean with the same number of decimals: $9.7\pm0.8\,\text{K}$. This is a simple rule for this course. It works when you have about five readings. With three or four, use it and say how few readings you have. Never give an uncertainty smaller than half the resolution of your tool. The thermometer of Table 1 shows $0.5\,\text{K}$ steps, so half its resolution is $0.25\,\text{K}$, which is smaller than $0.75\,\text{K}$.

## [teksti] compare: Do two results differ?

Write each result as an interval: the mean minus the uncertainty up to the mean plus the uncertainty. The foil cup gives $8.9$ to $10.5\,\text{K}$ and the wool cup gives $6.4$ to $8.0\,\text{K}$. The intervals do not overlap, and the means differ by $2.5\,\text{K}$, more than the range of either cup. So the data suggests that the two wrappings really differ.

If the intervals overlap, this simple rule says you cannot tell. A difference smaller than the spread may be chance. Then you repeat the test, make the change bigger or use a better tool. Even a clear difference is not a proof: five tries of one set-up show only what happened in that set-up.

## [teksti] errors: Sources of error

No measurement is perfect. A source of error is something that makes a reading differ from the true value. Name it, say which way it pushes the result and say what you would change. Table 2 sorts the common kinds.

## [taulukko] error-table: Table 2 · Kinds of error

CAPTION: Four things that make data differ from the truth

| Kind | What it does | Example | What to do |
| Random error | changes from try to try and spreads the readings | reading the thermometer a little early or late | repeat the test and use the mean and the range |
| Systematic error | moves every reading the same way | a thermometer that reads $1.5\,\text{K}$ too high | repeating does not help; check the tool against a second one |
| Mistake | a slip such as a wrong digit or a wrong unit | writing $9.0$ for $9.5$ | check each reading when you write it |
| Outlier | one reading far from the rest | one try with a draught from a window | do not delete it; find the cause and report the result with and without it |

## [kappale] systematic: 

A systematic error does not always spoil a comparison. If the same thermometer reads $1.5\,\text{K}$ too high at the start and at the end, the drop in temperature is correct. If the cups stand in different places, another systematic effect, such as a draught, acts on one cup only and does not cancel. Ask: does this error act on both results in the same way?

## [teksti] partner: Comparing with another team

Before you compare your result with a partner team's, check three things: the same quantity, the same unit and the same way of measuring. A team in the United States may give temperatures in degrees Fahrenheit. For a temperature difference, $1\,{}^\circ\text{F}$ is $5/9\,\text{K}$, so multiply by $5/9$. If the methods differ, say so: the difference between teams may come from the method and not from the physics.

Comparing is optional. Your teacher tells you whether partner data has arrived and in what form. If no data has arrived, use Exercise 4, which has example data from an imagined partner team.

## [taulukko] language: English for results

CAPTION: Sentence frames for the results paragraph

Use these frames in your results paragraph.

| Purpose | Frame |
| Say what the data shows | “Our results suggest that … .” |
| Give a measured value | “The measured values indicate that the mean was … with a range of … .” |
| Name an error | “One possible source of error is … .” |
| Support a claim | “The evidence supports … because … .” |
| Say what is missing | “Further testing is needed because … .” |
| Describe a graph | “The graph shows that … rises (falls) as … increases.” |

## [teksti] example-par: Example results paragraph

“We tested whether the wrapping of a cup changes how fast warm water cools. We measured the drop in temperature after $10\,\text{min}$, five times for each cup. The mean drop was $9.7\pm0.8\,\text{K}$ for the foil cup and $7.2\pm0.8\,\text{K}$ for the wool cup (Figure 2). The ranges do not overlap, so our results suggest that the wool cup cools less. One possible source of error is that we read the thermometer by eye, which can change a reading by half a step. Further testing is needed because we tested only one amount of water in one room.”

This paragraph uses the made-up data of Table 1. Notice what it does: it states the question, gives numbers with units, makes a careful claim, names one error and says what is missing.

## [lista] work-activities: Today's activities, part 2: work

Work · $45\,\text{min}$. Your task for this part: find out what your own data shows and write it down with the evidence.

- Read the safety rules, collect your data and tools, and put the readings in a table ($8\,\text{min}$).
- Work out the mean, the range and the uncertainty by hand, then check with a calculator or spreadsheet ($10\,\text{min}$).
- Draw the graph ($12\,\text{min}$).
- Name two sources of error and say how each could change the result ($5\,\text{min}$).
- Write the results paragraph ($10\,\text{min}$).

## [teksti] predict: Predict first

Before you calculate, look at your table and write one sentence: “I expect that the ranges of our results will [overlap / not overlap], so we [can / cannot] tell whether …”. Check your sentence when the graph is done. A wrong prediction that you can explain is still useful.

## [lista] equipment: What you need

- Your test record and test plan from Lesson 8. If you have no data, use the practice readings of Table 3.
- A calculator, and graph paper and a ruler or a spreadsheet or graphing tool that your teacher gives you.
- A notebook for the table, the calculation, the graph and the results paragraph.

## [lista] safety: Safety first

Read this before you start.

- Today you work with data, not with a new test. If you repeat a reading, use the same set-up and the safety rules of Lesson 8: parts on USB or batteries only, at most $5\,\text{V}$, never the mains, and warm water only.
- Spreadsheets and graphing tools are the school's. Do not put names or faces in a file or a graph you share with the partner team; use the team label your teacher gives.
- If you are not sure, ask your teacher before you start.

## [taulukko] practice-data: Table 3 · Practice readings

CAPTION: Example data, made up for this course, for a team with no data of its own: the time in seconds of a rover with two kinds of wheel on the same ramp. Work out the rest yourself.

Use this table only if your team has no data. The times are in seconds, and the data is made up for this course.

| Try | Wheel A (s) | Wheel B (s) |
| $1$ | $6.2$ | $5.4$ |
| $2$ | $6.6$ | $5.9$ |
| $3$ | $6.0$ | $5.3$ |
| $4$ | $6.5$ | $5.8$ |
| $5$ | $6.3$ | $5.6$ |

## [teksti] do-table: Step 1 · Table

Copy the quantity names and units from your test plan (or from Table 3) into the column headings. Write the readings in the same order as the tries. Add five rows under them: sum, mean, range, half the range and the result. If you have two conditions, give each its own column, as in Table 1.

## [teksti] do-calc: Step 2 · Calculate

Work out the sum, the mean, the range and half the range by hand for one column. Write the symbols first, then the numbers with units. Then check with the tool: in a spreadsheet the functions AVERAGE, MAX and MIN give the mean, the largest and the smallest reading. If the tool and your hand calculation disagree, find the reason before you go on. Then give the result as the mean plus and minus the uncertainty, rounded as in “Mean, range and uncertainty” above.

## [teksti] do-graph: Step 3 · Graph

Choose the type: a dot plot for two or more conditions (Figure 2), or a graph of one quantity against another or against time (Figure 1). Put the quantity you changed on the horizontal axis. Add the quantity and the unit to each axis, choose an even scale, mark every reading with a dot and show the mean or the trend. Then check your prediction. Write a caption that says what the graph shows and whether the data is example data.

## [teksti] do-errors: Step 4 · Sources of error

Name two sources of error from Table 2, if you can, one random and one systematic. For each, write which way it pushes the result (higher, lower or more spread) and one change that would reduce it. If one reading is an outlier, say what you did with it and what the result would be without it.

## [lista] do-par: Step 5 · Results paragraph

Write five or six sentences, one for each part. Use the frames in “English for results”. Each part must be about your own numbers.

- The question: what did you test and why? One sentence.
- The data: the mean, the range or uncertainty and the unit of each result, and the figure that shows them.
- The claim: what the evidence suggests, with “suggest”, “indicate” or “support”. Compare the results as intervals (the rule of this lesson; the difference of the means being larger than the range is a quick check).
- One possible source of error and which way it pushes the result.
- What is missing: why further testing is needed.

## [kappale] do-par-2: 

If your teacher has partner data, add one sentence: say whether the results agree and what might explain a difference. Your paragraph is a draft. It stays in your notebook, and nothing on this page saves or sends it. In Lesson 13 your team writes its article, and this draft is the starting point for its results section.

## [lista] further: Go further (optional)

Outside the 45 minutes: if you finish early, choose one.

- Draw the graph in a spreadsheet and compare it with your hand-drawn one. What is different?
- Leave out your biggest outlier and work out the mean and the range again. How much does the result change?
- Ask whether your partner team can send the same test's readings, and compare your intervals.

## [teksti] challenge: Engineering challenge: a graph that says it alone

Give your graph to another team without the caption and the paragraph. They write one sentence that starts “Our results suggest that …”, using only the graph. If their sentence says something different from yours, the graph is not clear. Find out why, for example a missing unit, a scale that starts in a strange place or dots that cannot be seen, and fix it.

## [taulukko] challenge-criteria: What a good graph and paragraph show

| Part | Good evidence |
| Graph | a quantity and a unit on each axis, an even scale, every reading marked, mean or trend shown, a caption |
| Numbers | the result as the mean $\pm$ the uncertainty, with units and a sensible number of figures |
| Claim | matches the data, uses “suggest” or “support”, never “prove”, and compares intervals |
| Errors | two sources named, each with the way it pushes the result and one change |
| Limits | one sentence on what the data does not show and what to test next |

## [lista] challenge-steps: Challenge steps

Do this only if your paragraph is finished early; otherwise do it at the start of the next lesson.

- Swap graphs with another team. Cover the caption.
- Write one “Our results suggest that …” sentence from the graph alone.
- Compare your sentence with the other team's own claim and mend the graph.

## [teksti] ex1: Exercise 1 · Level 1

The exercises are practice for after the lesson or for home; they are not part of the 75 minutes. Write your work in your notebook, symbols first and then numbers with units. Open a solution only after you have tried.

A team times a rover over a fixed distance five times: $4.8\,\text{s}$, $5.1\,\text{s}$, $4.9\,\text{s}$, $5.2\,\text{s}$ and $5.0\,\text{s}$. Give the result as the mean plus and minus the uncertainty, with the simple rule of this lesson.

## [avattava] sol-ex1: 


## [teksti] : 

Given: five times, in seconds. Asked: $t=t_\text{mean}\pm\Delta t$.

Principle: the mean is the sum divided by the number of readings, the range is the largest minus the smallest and the uncertainty is half the range. No unit conversion is needed. The five times add up to $25.0\,\text{s}$.

## [kappale] : 

$$\begin{aligned}t_\text{mean}&=\frac{t_1+\dots+t_5}{5}=\frac{25.0}{5}\,\text{s}=5.0\,\text{s}\end{aligned}$$

## [kappale] : 

$$\begin{aligned}\Delta t&\approx\frac{t_\text{max}-t_\text{min}}{2}\\&=\frac{5.2\,\text{s}-4.8\,\text{s}}{2}\\&=0.2\,\text{s}\end{aligned}$$

## [teksti] : 

Answer: $t=5.0\pm0.2\,\text{s}$. The uncertainty has one significant figure, and the mean has the same decimal as the uncertainty. Check: all five readings lie between $4.8$ and $5.2\,\text{s}$, which is the interval $5.0\pm0.2\,\text{s}$.

## [teksti] ex2: Exercise 2 · Level 2

A team tests two rover designs on a ramp, five tries each. Design P: $8.4$, $8.9$, $8.1$, $8.6$ and $8.5\,\text{s}$. Design Q: $8.0$, $8.3$, $7.6$, $8.2$ and $7.9\,\text{s}$. Give each result as the mean plus and minus the uncertainty. Can the team say that Q is faster than P? Say what it could do next.

## [avattava] sol-ex2: 


## [teksti] : 

Given: five times for each design. Asked: the two results and whether they differ.

Principle: work out the mean and half the range of each, write each as an interval and see whether the intervals overlap. All times are in seconds.

## [kappale] : 

$$\begin{aligned}t_{\text{P,mean}}&=\frac{8.4+8.9+8.1+8.6+8.5}{5}\,\text{s}\\&=\frac{42.5}{5}\,\text{s}\\&=8.5\,\text{s}\end{aligned}$$

## [kappale] : 

$$\begin{aligned}\Delta t_\text{P}&=\frac{8.9-8.1}{2}\,\text{s}\\&=0.4\,\text{s}\end{aligned}$$

## [kappale] : 

$$\begin{aligned}t_{\text{Q,mean}}&=\frac{8.0+8.3+7.6+8.2+7.9}{5}\,\text{s}\\&=\frac{40.0}{5}\,\text{s}\\&=8.0\,\text{s}\end{aligned}$$

## [kappale] : 

$$\begin{aligned}\Delta t_\text{Q}&=\frac{8.3-7.6}{2}\,\text{s}\\&=0.35\,\text{s}\approx0.4\,\text{s}\end{aligned}$$

## [teksti] : 

Results: P is $8.5\pm0.4\,\text{s}$, an interval from $8.1$ to $8.9\,\text{s}$. Q is $8.0\pm0.4\,\text{s}$, an interval from $7.6$ to $8.4\,\text{s}$. The intervals overlap between $8.1$ and $8.4\,\text{s}$, and the means differ by $0.5\,\text{s}$, which is less than the range of either design.

Answer: no. The difference of the means is about as big as the spread, so it may be chance. The team could repeat each design more times, make the difference between the designs bigger or time with a finer tool. Check: the means differ by $0.5\,\text{s}$ and each uncertainty is $0.4\,\text{s}$, so the intervals must overlap.

## [teksti] ex3: Exercise 3 · Level 2

A team measures the temperature of warm water in the foil cup at the start and after $10\,\text{min}$. Their thermometer reads $1.5\,\text{K}$ too high at every temperature. The true temperatures are $60.0\,{}^\circ\text{C}$ and $50.3\,{}^\circ\text{C}$. (a) What does the thermometer show at the start and at the end? (b) What is the drop in temperature from the readings, and from the true values? (c) Is this a random or a systematic error? Does repeating the test remove it?

## [avattava] sol-ex3: 


## [teksti] : 

Given: the true temperatures $\vartheta_1=60.0\,{}^\circ\text{C}$ and $\vartheta_2=50.3\,{}^\circ\text{C}$, and a reading that is $1.5\,\text{K}$ too high. Asked: the readings, the two drops and the kind of error.

Principle: a constant offset is added to every reading, so it cancels when you take a difference. The temperature steps are in kelvin, and a difference in degrees Celsius is the same size in kelvin.

## [kappale] : 

$$\begin{aligned}\vartheta_{1,\text{read}}&=60.0\,{}^\circ\text{C}+1.5\,\text{K}=61.5\,{}^\circ\text{C}\\\vartheta_{2,\text{read}}&=50.3\,{}^\circ\text{C}+1.5\,\text{K}=51.8\,{}^\circ\text{C}\end{aligned}$$

## [kappale] : 

$$\begin{aligned}\Delta\vartheta_\text{read}&=61.5\,{}^\circ\text{C}-51.8\,{}^\circ\text{C}=9.7\,\text{K}\\\Delta\vartheta_\text{true}&=60.0\,{}^\circ\text{C}-50.3\,{}^\circ\text{C}=9.7\,\text{K}\end{aligned}$$

## [teksti] : 

Answer: (a) $61.5\,{}^\circ\text{C}$ and $51.8\,{}^\circ\text{C}$. (b) Both drops are $9.7\,\text{K}$: the offset cancels in the difference. (c) It is a systematic error, because it moves every reading the same way. Repeating the test gives the same wrong readings again, so it does not remove it. A second thermometer in the same water would show it. Check: $1.5\,\text{K}$ was added to both readings, so it must cancel in the difference.

## [teksti] ex4: Exercise 4 · Level 2

An imagined partner team in the United States tested the same cups and reports a mean drop in temperature of $17.5\,{}^\circ\text{F}$ for the foil cup and $13.0\,{}^\circ\text{F}$ for the wool cup (example data). A temperature difference of $1\,{}^\circ\text{F}$ is $5/9\,\text{K}$. Convert the two drops to kelvin and compare them with Table 1. Do the results agree?

## [avattava] sol-ex4: 


## [teksti] : 

Given: $17.5\,{}^\circ\text{F}$ and $13.0\,{}^\circ\text{F}$ as drops, and the factor $5/9\,\text{K}$ per ${}^\circ\text{F}$. Asked: the drops in kelvin and whether they agree with $9.7\pm0.8\,\text{K}$ and $7.2\pm0.8\,\text{K}$.

Principle: a drop is a difference, so only the factor $5/9$ is needed and not the $32$ that is used for a temperature itself.

## [kappale] : 

$$\begin{aligned}\Delta\vartheta_\text{foil}&=17.5\cdot\frac{5}{9}\,\text{K}=9.72\,\text{K}\approx9.7\,\text{K}\\\Delta\vartheta_\text{wool}&=13.0\cdot\frac{5}{9}\,\text{K}=7.22\,\text{K}\approx7.2\,\text{K}\end{aligned}$$

## [teksti] : 

Answer: $9.7\,\text{K}$ and $7.2\,\text{K}$, rounded to one decimal, like the uncertainties of Table 1. Both values lie inside the intervals of Table 1, so the two teams' results agree within our uncertainty (the partner team gives no uncertainty of its own). Check: $10\,{}^\circ\text{F}$ is about $5.6\,\text{K}$, so $17.5\,{}^\circ\text{F}$ is a little under $10\,\text{K}$.

## [teksti] ex5: Exercise 5 · Level 3

A team wrote this results paragraph: “We tested the wool cup and the foil cup. The foil cup cooled by 10 and the wool cup by 7. This proves that wool is the best material. There were no sources of error.” Find four problems. Then write a better paragraph of five or six sentences from the data of Table 1.

## [avattava] sol-ex5: 


## [teksti] : 

Principle: a results paragraph gives the question, the data with units and uncertainty, a careful claim, a source of error and the limits. Check the paragraph against each of these.

Problems: (1) the numbers have no unit. (2) There is no mean, range or uncertainty, so we cannot tell how many tries were made or how far they spread. (3) “Proves” and “the best material” claim too much: only two materials were tested, in one set-up. (4) “No sources of error” cannot be true, because every measurement has some.

## [teksti] : 

Better paragraph: “We tested whether the wrapping of a cup changes how fast warm water cools. We measured the drop in temperature after $10\,\text{min}$, five times for each cup. The mean drop was $9.7\pm0.8\,\text{K}$ for the foil cup and $7.2\pm0.8\,\text{K}$ for the wool cup. The ranges do not overlap, so our results suggest that the wool cup cools less. One possible source of error is that the thermometer was read by eye. Further testing is needed because only two materials were tested.”

Answer: the better paragraph has units, a mean and an uncertainty, an interval comparison, “suggest”, an error and a limit. Check: each number is in Table 1, and no sentence claims more than two materials can show.

## [teksti] ex6: Exercise 6 · Level 3

Example readings of a cooling cup: at $0$, $2$, $4$, $6$, $8$ and $10\,\text{min}$ the temperature is $60.0$, $56.0$, $53.0$, $50.0$, $47.0$ and $44.5\,{}^\circ\text{C}$ (Figure 1). (a) Say how you draw the graph. (b) Find the rate of cooling between $0$ and $2\,\text{min}$ and between $8$ and $10\,\text{min}$. Is a straight line a good model? (c) Estimate the temperature at $5\,\text{min}$. Why is it not sensible to read the graph at $20\,\text{min}$?

## [avattava] sol-ex6: 


## [teksti] : 

(a) Time is the quantity that is changed, so it goes on the horizontal axis, with a scale $0$ to $10\,\text{min}$ in steps of $2\,\text{min}$. Temperature goes on the vertical axis, from $40$ to $65\,{}^\circ\text{C}$ in steps of $5\,{}^\circ\text{C}$. Each axis has its quantity and unit. Mark the six readings with dots, then draw one smooth curve close to them.

(b) Principle: the rate of cooling is the change in temperature divided by the time.

## [kappale] : 

$$\begin{aligned}\left(\frac{\Delta\vartheta}{\Delta t}\right)_{0\text{ to }2}&=\frac{60.0-56.0}{2}\,\text{K/min}\\&=2.0\,\text{K/min}\end{aligned}$$

## [kappale] : 

$$\begin{aligned}\left(\frac{\Delta\vartheta}{\Delta t}\right)_{8\text{ to }10}&=\frac{47.0-44.5}{2}\,\text{K/min}\\&=1.3\,\text{K/min}\end{aligned}$$

## [teksti] : 

The cup cools slower later, so the graph bends and a straight line is not a good model. The hotter the cup is above its surroundings, the faster it loses heat.

(c) The curve at $5\,\text{min}$ lies between $53.0$ and $50.0\,{}^\circ\text{C}$, close to $51.5\,{}^\circ\text{C}$. Because the curve bends, a reading of about $51\,{}^\circ\text{C}$ to $52\,{}^\circ\text{C}$ is fine.

Answer: $2.0$ and $1.3\,\text{K/min}$ (two significant figures, as the $2.5\,\text{K}$ difference has); the straight line is not a good model; about $51.5\,{}^\circ\text{C}$ at $5\,\text{min}$. At $20\,\text{min}$ the graph has no data, and the curve outside the data is a guess. Check: the estimate at $5\,\text{min}$ lies between the readings on each side.

## [lista] wrapup: Wrap-up: Mission Log entry

$7\,\text{min}$, then the check yourself ($3\,\text{min}$). Write your entry in your notebook. Keep the table, the graph and the results paragraph with it. Nothing on this page saves or sends what you write. If there is time, show your graph to a partner and ask what they read from it.

- What does our data show? Two sentences, with each result as the mean plus and minus the uncertainty, and the unit.
- What is our biggest source of error, and which way does it push the result? One sentence.
- What will we test or change next, and what do we ask our partner team? One sentence.

## [lista] exit: Check yourself

Answer in your notebook in one sentence each, then open the answers ($3\,\text{min}$).

- Four readings are $3.1$, $3.3$, $3.2$ and $3.2\,\text{s}$. Give the result as the mean plus and minus the uncertainty.
- Two results are $12.1\pm0.5\,\text{s}$ and $12.4\pm0.5\,\text{s}$. Can you say they differ?
- Which is better in a report, “our data proves” or “our data suggests”? Why?

## [avattava] sol-check: 


## [teksti] : 

1. The sum is $12.8\,\text{s}$ and there are four readings:

## [kappale] : 

$$\begin{aligned}t_\text{mean}&=\frac{3.1+3.3+3.2+3.2}{4}\,\text{s}\\&=\frac{12.8}{4}\,\text{s}\\&=3.2\,\text{s}\end{aligned}$$

## [kappale] : 

$$\begin{aligned}\Delta t&=\frac{3.3-3.1}{2}\,\text{s}\\&=0.1\,\text{s}\end{aligned}$$

## [teksti] : 

The result is $3.2\pm0.1\,\text{s}$.

2. No. The intervals are $11.6$ to $12.6\,\text{s}$ and $11.9$ to $12.9\,\text{s}$. They overlap, and the means differ by only $0.3\,\text{s}$, less than one uncertainty. The difference may be chance.

3. “Suggests” is better. Data from a few tries of one set-up can support a claim but cannot prove it, and the word shows that you know the limits.

## [teksti] project: How this lesson feeds your project

The table, the graph and the results paragraph are evidence for your Mission Project. The graph and the paragraph can go into your project documents. In Lesson 13 they become the figure and the results section of your team's article. The sources of error and the limits tell you what to improve in Lesson 12.

## [teksti] next: Next steps

In Lesson 10 you study what happens when technology fails, using the Apollo 13 mission. Read your Book Club III section at home first (at most about $60\,\text{min}$). Bring one question about how an engineer decides when the evidence is not enough.

## [linkit] sources: Sources

All numbers in the figures, Table 1, Table 3 and the exercises are made-up example data. The mean, the range and half the range as a simple uncertainty are standard school mathematics, and the factor $5/9$ comes from the definition of the Fahrenheit scale. No outside source is cited. The cup test is the one of Lessons 2 and 8.

- Lesson 2 · Living Beyond Earth: the cup test (transatlantic-lesson-2.html)
- Lesson 8 · Engineering Lab II: Test (transatlantic-lesson-8.html)
