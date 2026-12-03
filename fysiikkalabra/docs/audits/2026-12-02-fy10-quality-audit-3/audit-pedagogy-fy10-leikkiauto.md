VERDICT: PASS-WITH-FINDINGS (no Critical; one Major)
CONTENT-HASH: 97d5f2025a30c24d
(Quality audit, not a gate review. Read: investigation.json, investigation.md, teacher.md, contact-1.png, fig-4-390.png. Line numbers refer to investigation.md. No figure redraw proposals, per the FY10 limit.)

## Critical
None.

## Major
1. **Independent mode is told the linearisation (lines 37, 158 vs 15, 18, teacher.md "Eriyttäminen").**
   - Evidence: "Hypoteesista malliksi" and "Käsittele tulokset" show in every mode. Line 37 asks "Millaisen kuvaajan pitäisi mallisi mukaan olla origon kautta kulkeva suora? Mitä sen kulmakertoimen pitäisi olla?" Line 158 says "piirrä … kuvaaja, jonka pitäisi mallisi mukaan olla origon kautta kulkeva suora, ja määritä sen kulmakerroin". Line 15 and teacher.md promise that the independent student "keksii linearisoinnin ja valitsee akselit itse". `learn` goal 2 is "linearisoimaan mallin".
   - Why it matters: v = sqrt(2gh) is not a line through the origin. The wording tells the student a transformation exists, so the central reasoning step is not left to them. This is premature disclosure for the I mode.
   - Fix: in the all-mode text use a neutral wording ("Miten voisit testata mallia suoran avulla? Perustele akselit.", "piirrä kuvaaja, jonka avulla mallia voi testata"). Keep "origon kautta kulkeva suora, kulmakerroin" only inside `tuki O OO`.

## Minor
1. **Answers sit under the prompts without a gate (lines 44-110).** The model box "Tarkista kirjauksesi tästä" comes straight after the Ennusta and Hypoteesi prompts, and the page is static, so nothing waits for the student's own notebook entry. For an investigation page this is normal and the prompts do say "ennen kuin luet eteenpäin". Option, if the UI rule allows: make the box closed by default.
2. **Line 42 (all modes, incl. I).** "Jos mekaaninen energia säilyisi … koko potentiaalienergian muutos näkyisi nopeudessa" nearly states mgh = ½mv² before the student has derived it in I mode. Fix: move the sentence into the `tuki O OO` box or soften it.
3. **Workload.** The page is about 15 screens at 390 px, and measurement, report, extension and self-evaluation come on top. Fine for a double lesson with the reporting; teacher.md should state the intended time (e.g. 2 x 75 min) and that the extension is optional in O and OO. (line 212 says it belongs to the work only in I.)
4. **Line 193.** Adding the fit uncertainty and the width term linearly is a safe, simple rule. A sentence "lineaarinen summa yliarvioi hieman; riittää tällä tasolla" would let a student who has met quadrature in FY1 see that this is a choice, not an error.
5. **No sample dataset** for a group whose gate or car fails. The video fallback (line 135) covers the equipment but not a failed run. Optional: a short labelled example data table in teacher.md.

## Checked, no finding
- Prerequisites (fy4-7, fy4-8, fy1-3, fy1-4) are linked and fit the work.
- Prediction questions (lines 25-28) are arguable: doubling h, sketch, mass, energy loss and direction of the error. The measurement can refute them (slope below 2g, mass independence tested in the extension).
- Variable control is explicit: fixed slope, moved start, same mark on the car, random order (line 151), start from rest. Physics of the constant term and of the curved points is consistent with the model.
- Finnish is clear; the terms are consistent; numbers and units are in LaTeX.
- Figures: the hero, setup and graph figures are legible at 390 px (fig-4 capture checked: labels clear, dashed v^2 = 2gh is distinguished by line style, not by colour alone). Alt texts give the data without the answer. The model graphs sit inside the support box, so they do not give the answer to an unprompted student.
- Phone: one column, table fields stack; no overflow seen in the 390 captures.

## Scores
| Dim | Score | Note |
|---|---|---|
| 2 Conceptual clarity | 4 | clear derivation and a good rotational-energy remark; line 42 over-hints |
| 3 Pedagogical effectiveness | 4 | real prediction, refutable model; Major 1 weakens the I mode |
| 5 YO readiness | 4 | modelling, linearisation, uncertainty and a report; no short exam-style part (not needed here) |
| 6 Experimental reasoning | 4 | variable control, uncertainty (two methods) and systematic errors are good; the I mode needs Major 1 fixed to reach 5 |
| 10 Accessibility / phone | 4 | usable at 390 and 1280; long page |
