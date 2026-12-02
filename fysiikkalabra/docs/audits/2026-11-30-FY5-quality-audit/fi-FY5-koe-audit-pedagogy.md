# FY5 Esimerkkikoe: pedagogy audit (full, round 1)

CONTENT-HASH: 7b67e96be537b1db

Method: packet read in full (tasks.json, solutions.md, answers.py output, figures.py header). Every number of k1-k7 was recomputed by hand and agrees with the key. Figure bodies were not rendered.

## Findings

### Major
1. **fy5-k3 c: the velocity to mark is ambiguous and the rubric fixes one reading.** The statement says the camera "leijuu satelliitin suhteen paikallaan" and then asks to mark "kameran nopeus ja kiihtyvyys". The criterion and model solution demand a velocity arrow tangent to the orbit. A student who reads the statement literally has velocity zero relative to the satellite, and that answer loses the point. The task should name the frame ("Maan suhteen") or the rubric should accept both with a stated frame.

### Minor
2. **fy5-k7 (Osa 3) hands over the model.** The statement gives the reference-time rule, the 100 % dose definition and the plug attenuation. Parts b-e are then the same halving rule applied with new numbers. This tests careful reading and repeated calculation more than choosing and connecting a model, which the exam brief asks of Osa 3. Only e (recommendation and limits) has real evaluation. The statement plus source_note is also very long for a 360 px phone page.
3. **fy5-k6 b: the prompt prescribes the graph design.** "kuvaaja, jonka kulmakerroin on äänen nopeus" reduces the 1 p criterion for choosing the axes (2d against t). The task is still sound, but the transfer element is weaker than in an Osa 3 task.
4. **fy5-k6 d is overloaded for 4 p.** It asks for two relative uncertainties, a dB difference under two stated assumptions, and an interpretation. Rubric credit is 2 + 1 + 1, so the interpretation earns only 1 p for the reasoning that links precision against signal level.
5. **fy5-k4 c: the rubric example extrapolates.** The suggested read-off point (0,10 m; 0,49 s²) lies outside the measured range (0,30-1,30 m). It is read from the extended line, although the course teaches reading from the fitted line within the data. The "Hyväksytään myös" range of 9,5-10,2 m/s² is wide against a 4 % tolerance.
6. **fy5-k1 c, option D.** "Ovi työntää suoraan pyrkivää matkustajaa" is awkward Finnish. A reader may parse it as the door pushing a passenger who is trying to go straight, which is the intended meaning, but it is not natural.

## Strengths (checked, no defect)
- The structure follows the brief: 10 x 2 p, 4 x 15 p choose 2, 2 x 20 p choose 1. The part points sum correctly in every task.
- Osa 1 distractors are real misconceptions: centrifugal force, adding decibels, wrong direction of the Doppler shift, and amplitude changing the period. Correct options are spread over A-D.
- Every Osa 2 task has its own concept and quantitative core. The graph, uncertainty and explanation requirements are met by k4, k5 and k2.
- Osa 3 k6 is authentic and experimental. It ends in evaluation (precision, background noise, diffraction, reliability), and its first part is accessible. k7 is societal and numerical. The two differ in kind.
- Constants are given, source notes are honest (invented data marked as examples), and the force diagram precedes the equations in the solutions.
- Workload for 120 min is plausible.

## Scores (1-5)
- Alignment with course goals and LOPS: 5
- Reasoning quality and misconception design: 5
- Level, variety and choice structure: 4
- Rubric fairness and clarity: 4
- Phone usability and wording: 4

Counts: Critical 0, Major 1, Minor 5.

VERDICT: PASS
