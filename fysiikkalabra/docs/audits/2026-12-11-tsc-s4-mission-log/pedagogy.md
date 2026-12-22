VERDICT: PASS
Scope: shared Mission Log component (`logi` block), not lesson content. Read: README, 390 and 1280 captures, built page text (lessons 1-12 read in full, the rest skimmed). No P0.

## P0 (blocking)
None. Nothing is disclosed, nothing breaks, the no-storage rule is honest.

## P1
1. **"Write" has no place to write on screen.** The boxes are empty `aria-hidden` divs (no input), yet the page says "write the entry". The intro offers "print this page, or copy the boxes into your notebook", but a student on a phone or laptop with no printer sees four unlabeled-looking empty boxes they cannot type in. Say in one line that the boxes are for paper only (print, or copy the headings into a notebook or document). The README's own limit (no storage, no form) stays; the instruction must match it. Screen-reader and keyboard users get a list of questions and no boxes (aria-hidden): acceptable only if the page says the boxes are for paper.
2. **Printing is all or nothing.** The PDF is 17 A4 pages (one entry per page). A student who has done 4 lessons prints 17 pages, or prints the whole thing again each time. Add one line: "In the print dialog, choose the pages for the lessons you have done." No storage, so reprinting is the only route; the page should say so (it says "nothing saves", but not what to do instead).

## P2
3. **Which box answers which question?** Each entry has 3-4 wrap-up questions and four generic boxes (Date, What I did, What I learned, Evidence or link). The page does not say that the questions are prompts for "What I learned", or where the numbers, units and sentences "with because" go. One sentence in the intro would do: "Answer the questions in What I learned; use What I did for the steps; Evidence for a photo, a graph or a link."
4. **Wrap-up questions copied without their context.** Some only make sense in the lesson: lesson 1 "the sentences from the work part"; lesson 10 "$8\,\text{min}$: Mission Failure Analysis ... with Figure 1 in front of you" (a timing and a figure the log does not have); lesson 11 "Did this change your prediction?"; lesson 6 "What must I bring or prepare for lesson 7?" (a task, not a log item). The lesson 10 line is the worst: a timed instruction on a record page. Needs a per-lesson log-question list (`logi` field) or the lesson's wording fixed; README already flags lesson 1.
5. **Load.** 16 entries x 4 boxes plus 3-4 questions is fine for one page per lesson (about 5 min each) if the log replaces the wrap-up writing. The page does not say whether the student answers in the lesson or here. Risk: the same answers written twice. State once: "the wrap-up is answered here".
6. Each entry repeats "Lesson N." in front of every question and a "Lessons: Lesson N" link under a heading that already says it. Noise on a phone; drop the prefix when the entry has one lesson.

## P3
7. "Wrap-up" is not a name the lesson page uses (it has Testaa ja arvioi / Pohdintatehtävä); students may not find it. Use the lesson page's name or "the lesson's closing questions".
8. The "Date" box has no hint that it is the date of the lesson, not of writing; trivial.
9. The page is English only, in a Finnish site menu with the Finnish language switch; acceptable for the TSC programme, only note it.
10. The pink rule, chip row and one-column layout work at 390 and 1280; the wide capture leaves the right half empty (reading column, per house rule: fine).

## Checked
Intro text, the no-storage statement (accurate: no form, no script), print note, entry structure, 390 and 1280 captures (first entry visible only; the rest not captured), the question lists of lessons 1-12.
