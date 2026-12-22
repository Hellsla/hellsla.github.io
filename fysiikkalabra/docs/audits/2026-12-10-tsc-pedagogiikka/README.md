# TSC-5: pedagogical review of the published Transatlantic Space Camp pages (work queue 75.C4)

Date 2026-12-10. Teacher decisions: B 364, B 365 (the whole book belongs to the course and is read at home), B 366 (overnight authority); the
coordinator's TSC log (`../2026-12-10-tsc-kehityslogi/README.md`, PR #1270). Reviewed on `main` at f9c658d1: the four pages of
`jaksot/transatlantic/jakso.json` (Mission Control, Flight Plan, Mission Projects, Book Club) and the published lessons 1–9 and 11–13
(`jaksot/transatlantic/lessons/`). Lessons 10, 14, 15 and 16 are not published and not judged; where they matter, this report says what their
workers must follow. The reviewer's stance: an experienced upper-secondary physics, English and STEAM teacher. Only verified problems are listed;
each has the file and a quotation. The assessment proposal is in `ARVIOINTIKEHYS.md` and is **not published**.

Classes: **P0** contradicts a recorded teacher decision or is plainly wrong for the student; **P1** a first-time student is misled, blocked or
overloaded; **P2** weakens the course but has a workaround; **P3** polish.

## 1. What this pull request changes

Text fixes in existing blocks only (no new component, no new block); no shared file.

| File | Change | Finding |
|---|---|---|
| `jakso.json` Book Club, block `load` | "Reading the whole book is optional" removed; the whole book belongs to the course and is homework, separate from the 75-minute lessons; 60 min core section + the rest of the book at home between milestones; discussion "up to 15 minutes in lesson 4 and shorter in the later milestones" | P0-1, P1-1, P1-2 |
| `jakso.json` Book Club, `lead` and `milestones` | "at home" added; "You read the section at home before that lesson; in the lesson you only discuss it" | P0-1 |
| `jakso.json` Mission Control, card "A book from the Book Club" | "You read the whole book at home during the course; in the lessons you only discuss it briefly" | P0-1 |
| `jakso.json` Flight Plan, `lead` | "Reading your Book Club book is homework at home, separate from the 75-minute lessons." | P0-1 |
| `lessons/lesson-04, 07, 13.json`, block `bookclub` | "you do not need to finish the whole book" replaced by "you read it at home before the lesson … the rest of the book you also read at home"; lesson 4's "read the first pages now" (reading in the lesson) replaced by "listen to your group, prepare one question and read the opening at home after the lesson" | P0-2, P1-3 |
| `lessons/lesson-03, 06, 12.json`, block `next` | one sentence each: read your Book Club section at home before the next milestone (lesson 9 already had it) | P1-4 |
| `lessons/lesson-02, 03.json`, block `wrapup` | "15 min" → "10 min, then the check yourself (5 min)", as in lessons 1 and 4–13 | P1-5 |
| `jakso.json` Mission Control | "Live sessions … belong to lessons …" → "are planned for"; the "also plan" list of experts → "Nothing in this list has been arranged yet, and the dates are to be confirmed" | P1-6 |
| `jakso.json` Mission Projects, CanSat card | "can continue to the CanSat competition (planned)" → "may be able to continue to a CanSat competition. This is not confirmed: the organisers set who may take part and when." | P1-6 |

Not changed: the introduction "You read one English-language book" (correct), the three books, the legal text, the blueprint (the approved
blueprint §5 and §10 still say "reading the whole book is optional" and "about 4 h out of lessons"; B 364/B 365 supersede them, the coordinator
may add a pointer) and every packet of other workers.
No science text was touched (no physics statement, number or formula changed), so no science review was asked for.

## 2. Findings

### Book Club (task 1)

| # | Class | Finding and evidence | Status |
|---|---|---|---|
| P0-1 | P0 | The Book Club page said "Reading the whole book is optional." (`#load`) while the introduction says "You read one English-language book" and B 364/B 365 say the whole book belongs to the course. It also gave 15 minutes of discussion as the rule for every milestone and did not say where the reading happens. | Fixed |
| P0-2 | P0 | Lessons 4, 7 and 13, block `bookclub`: "it takes at most about an hour, and you do not need to finish the whole book". Same contradiction, inside the lessons. | Fixed |
| P1-1 | P1 | **The reading arithmetic no longer fits.** The blueprint (§5, §10) planned four core sections of about 60 minutes (about 4 h at home) because the whole book was optional. A whole book is far longer (the three titles are novels or non-fiction of roughly 200–400 printed pages each; exact length depends on the edition, to be verified when the editions are fixed), so "60 minutes per milestone" is true only of the *core section* the discussion uses. The page now says exactly that and adds that the rest is read at home between milestones, without inventing a total in hours. **The teacher must decide the real home load** (how many pages per milestone, whether one book is shorter than another, how this counts towards the provisional two credits): question Q1 below. | Wording fixed; decision open |
| P1-2 | P1 | **15 minutes of discussion vs lesson 7's six minutes: intentional, but the page hid it.** Blueprint §3: lesson 4 "Book Club I limited to 15 min" (15/45/15), lesson 7 "Book Club II kept to 10 min of the 10 input" (lesson 7 uses 4 + 6), lesson 13 inside its 15 input (lesson 13 uses 5). §5's "15 minutes" is the upper limit, not the rule. The page now says "up to 15 minutes in lesson 4 and shorter in the later milestones". Lesson 10 (not published) must follow the same limit: its worker should fit Book Club III in its input part and say the minutes. No lesson was lengthened. | Fixed |
| P1-3 | P1 | Lesson 4 (`bookclub`): "If you have not read the opening yet, read the first pages now" put reading into a 75-minute lesson, against B 365 ("oppitunneilla ei lueta kirjaa"). | Fixed |
| P1-4 | P1 | Only lesson 9's `next` block told the student to read before the next milestone ("Read your Book Club III section at home first"). Lessons 3, 6 and 12, the lessons before milestones I, II and IV, did not, so a student reached lesson 4, 7 or 13 without knowing there was homework. Lesson 3 said only "decide which one your group reads. Reading milestone I comes in Lesson 4." | Fixed |
| P1-7 | P1 | **The Book Club page promises more than the lesson delivers.** `#compare`: "At milestones III and IV, each reading group sends one speaker to a mixed group with readers of the other two books." Lesson 13 (milestone IV) has one 5-minute discussion "in your reading group" and no mixed group (`bookclub`, `Book Club IV questions`: "You have 5 min, so choose one question"). Five minutes cannot hold both. | **Open: Q2** |
| P2-1 | P2 | Lesson 4 is the densest published lesson: in the 45-minute work part, introductions (8 min, with a partner school at another time), forming a team of four to six (4), a shared research question (10), the editorial team (4) and Book Club I (15) sum to 45 with the prepare step (4). Book Club I is a third of the work part. Not changed (shortening is the teacher's choice; it adds no workload). Suggestion: 10 minutes, with the freed 5 given to the introductions. | Suggestion |
| – | ok | Milestones, lesson numbers, the story phases per book and the rotating roles match the blueprint §5 table (I lesson 4, II lesson 7, III lesson 10, IV lesson 13; five roles over four milestones, never the same twice in a row). The legal text (Verne in the public domain, the other two copyrighted, the site holds no book text) is kept. | Verified |

### First-time student experience (task 2)

A student who opens `TSC.html` can answer "what is this?", "what do I make?", "who are the partners?", "is there a trip?" and "where do I start?"
well. The gaps:

| # | Class | Finding and evidence | Status |
|---|---|---|---|
| P1-5 | P1 | Lessons 2 and 3 sum to 80 minutes: header "20/40/15" (lesson 2) and "25/35/15" (lesson 3), but the wrap-up (`$15 min`) and the separate "Check yourself ($5 min)" are 20 minutes. Lessons 1 and 4–13 state the entry and the check apart so that they add up. | Fixed (10 + 5) |
| P1-6 | P1 | Claims stronger than what is confirmed: Mission Control "We also plan: … a meeting with experts from Aalto University's satellite laboratory" (the brief §12 and blueprint §7 call every expert "potential, none confirmed"); "Live sessions with Pluris belong to lessons 4, 8, 12, 15 and 16" while lessons 8 and 12 say "If your teacher has a call … If not, your teacher sends it through the school's channel"; Mission Projects "your team can continue to the CanSat competition (planned)" (the application hopes for it, the teacher says it cannot be recorded as certain). | Fixed |
| P1-8 | P1 | **No course facts for a first-time student.** Mission Control does not say how many hours, how it is assessed, whether it earns credits, what English level or earlier physics is expected, what equipment or device is needed, or when the lessons are. The brief (line 70) calls the extent "provisional … 2 Finnish upper secondary school credits", the blueprint sets no grading ("[Q8]"). A student cannot judge the workload (especially after B 364). | **Open:** a block of confirmed facts is proposed in §3 below; Mission Control is rewritten by TSC-1 (C1), so the block goes to that worker, not into this pull request |
| P1-9 | P1 | **Published lessons cannot be reached from the Flight Plan.** `transatlantic-flight-plan.html`: the cards of lessons 8, 9, 11, 12 and 13 have no `href`, while their lesson files are published (known: link-PR 2, #1256 linked lessons 1 and 3–7). A card without a link and without a status word looks the same as a lesson that does not exist yet, so a student cannot tell "not ready" from "broken". | Open: coordinator's link-PR; suggest a visible status word ("opens when finished") on cards without a link |
| P2-2 | P2 | Lessons 2, 5, 8 and 11 do not say whether the Challenge and the Exercises are inside the 75 minutes. Their minute budgets add to 75 without them, so they are out of lesson time, but only lessons 1, 3, 4, 7, 9, 12 and 13 say "for homework / after the lesson / take-home". A student does not know whether to finish them at home. | Suggest one sentence per lesson in the shared review round, not now |
| P2-3 | P2 | "A trip to Orlando (planned)" answers "what if I cannot travel": "The 16 lessons are complete without them." It does not say in so many words that not travelling has no effect on the course. The blueprint keeps selection apart from assessment (B 340 allows one line); a sentence "Taking part in the course does not depend on the trip" would be accurate. | Suggestion for C1 |
| P3-1 | P3 | "Where to start" on Mission Control lists lessons 1 and 2 only; with eleven published lessons a "latest lesson" is a coordinator choice. | Note |
| P3-2 | P3 | The Mission Projects page says "The project pages open here as they are finished" but shows twelve questions as cards without a status; compare the status words of other jaksot (`valmis`, `luonnos`, `idea`). | Note for C2 |

Checked and fine: every lesson page has its essential question, learning objectives, time-boxed activities and a Mission Log; lessons 8, 9, 11
and 12 give a fallback when partner data or a reply has not arrived; no page collects or sends anything ("Nothing on this page saves or sends
what you write" in each lesson; the survey in lesson 1 is the school's own form); the time-gap text in lesson 4 (seven hours; six hours
for one to three weeks twice a year, because the clocks change on different dates) is correct for 2027.

### Lesson workload (task 3)

"In" = inside the 75 minutes as the page budgets it. "Home" = said to be after class. The Mission Log and the check are inside.

| Lesson | Input / work / wrap-up (page) | Sum with the check | In-lesson check | Home / optional (stated) |
|---|---|---|---|---|
| 1 | 25 / 35 / 15 | 10 + 5 = 15, 75 | Feasible; the survey (10) sits in the work part | Exercises "for homework or extra time" |
| 2 | 20 / 40 / 15 | was 20 + 5 → 80 | Feasible after the fix; experiment 40 min with a 20-minute cooling run overlapping the sketch | "Go further" optional |
| 3 | 25 / 35 / 15 | was 80 | Feasible after the fix; calculation 12 min and image reading 12 min are tight | Challenge and exercises take-home; Book Club I reading (new) |
| 4 | 15 / 45 / 10 (+ 5) | 75 | **Tight** (P2-1): live exchange, team, research question, roles and Book Club in 45 min | Exercises after the lesson; Exercise 6 optional; the reading (≈60 min) before the lesson |
| 5 | 15 / 50 / 10 | 75 | Feasible if parts are ready; one of three builds | "Go further" optional; Challenge/Exercises not stated (P2-2) |
| 6 | 20 / 45 / 10 | 75 | Feasible; the proposal swap (10) is inside the work part | Check "at home if out of time"; reading II (new) |
| 7 | 10 / 55 / 10 | 75 | Feasible (build 30, check 8, document 12); Book Club 6 min | Exercises after the lesson |
| 8 | 10 / 55 / 10 | 75 | Feasible (five repeats in 25 min depends on the test) | "Go further" optional; partner update inside (10 min) |
| 9 | 20 / 45 / 10 | 75 | Feasible; comparison with partner data optional | Exercises "not part of the 75 minutes"; reading III |
| 11 | 20 / 40 / 15 | 8 + 4 + 3 = 15, 75 | Feasible; pitch practice inside | "Go further" optional |
| 12 | 5 / 60 / 10 | 75 | Feasible (version 2 build 20 + five tries 15) | Challenge and exercises after class; reading IV |
| 13 | 15 / 50 / 10 | 75 | **Tight**: 30 minutes for a labelled section | Exercises after the lesson |

Lessons are achievable in 75 minutes as written; the weak points are lessons 4 and 13 (full) and the lack of a home-or-lesson statement in 2, 5, 8
and 11. **Home load now** (new, from B 364/B 365): reading before lessons 4, 7, 10 and 13, plus the rest of the book between them; the finished
exercises and challenges stay optional. The blueprint's "nothing else compulsory" still holds: no new mandatory task was added.

**Collaboration milestones** (published: 4, 8, 12; 15 and 16 are not published and must meet the same four points):

| Lesson | Purpose | What each school contributes | What is exchanged | Asynchronous alternative | Gap |
|---|---|---|---|---|---|
| 4 | Form international teams; one research question that both schools can test the same way | Both write an introduction card and ask two questions; both propose a question and roles | Introductions, team list, a shared question, editorial roles | Table "Two ways to do the same step": recorded video of about 60 s or a text profile; a shared document with two days of comments | Time is tight (P2-1). No statement of who sets up the shared document ("your teacher tells you") |
| 8 | Test the prototype; send an update that invites a comparison | Each school builds and tests its own prototype; the update is three to five sentences and one picture, ending with a question | The update and one question | "If your teacher has a call … If not, your teacher sends it through the school's channel" | The update has no stated deadline or reply time, so lesson 12's "partner feedback" may not exist. Lesson 12 handles that: "If no reply has arrived, ask a classmate from another team" |
| 12 | Read feedback, change one thing, retest | Each school receives the other's feedback and gives feedback on version 2 | The before-and-after table (short video or picture) and feedback text | Teacher sends a short video or picture, feedback "comes back as text" | Same: nobody is named as the one who makes sure the reply comes before lesson 12 |

The pattern is sound: purpose and fallback are written in every lesson. For lessons 15 and 16 the workers should state the same four things; the
Mission Control sentence "Each has a backup" is true only if each lesson repeats the fallback.

## 3. Course information block for Mission Control (proposal for TSC-1 / C1)

Only facts already recorded as confirmed (brief, application as summarised in the blueprint, B decisions, or the published text); everything else
is labelled. Use the existing `lista` component, or a `taulukko` of two columns. Nothing here names a person or promises funding.

| Item | Text |
|---|---|
| Lessons | 16 lessons of 75 minutes, in four phases |
| When | The first period of 2027–28 (autumn 2027) |
| Language | English: lessons, the book, the magazine and the pitch |
| Where | At school, in the Ahjo makerspace, with a partner class at Pluris Academy in Orlando, Florida |
| You make | A Mission Project (a prototype or simulation, in a team), a book read at home, a shared magazine and a pitch |
| Reading | The whole book is read at home, one reading section before each of four lessons. It is not read in the 75-minute lessons |
| Your writing | Nothing you write on this website is saved or sent; your teacher tells you how to share work with the partner school |
| Trip to Orlando | Planned for December 2027 (six students, two teachers) if funding is granted; the 16 lessons are complete without it |
| Credits | **To be confirmed** (the course is planned at two credits) |
| Assessment | **To be confirmed** (a proposal is with the teacher) |
| Hours outside the lessons | **To be confirmed**; reading at home is the main part |
| What you need to know already | **To be confirmed** |
| Equipment and device | **To be confirmed** (your teacher tells you what is available) |
| Lesson times and live sessions | **To be confirmed** |
| Magazine publication, expert visits, CanSat, Astro Pi | **To be confirmed** (planned, not arranged) |

## 4. Open questions for the teacher (through the coordinator)

1. **Q1, home reading load.** With the whole book at home, how many pages (or minutes) belong to each milestone, and how many hours is the course's out-of-lesson load once the editions are fixed? The blueprint's 24-hour total (§10) assumed 4 hours of reading. Recommendation: fix the pages per milestone when the editions are chosen and state them on the Book Club page.
2. **Q2, cross-book comparison at milestones III and IV.** Keep it (then lesson 10 and 13 need a slot, e.g. 5 more minutes taken from the work part), move it to homework as a written exchange, or soften the page to "when time allows". Recommendation: a short written comparison at home (one paragraph per reader: "what fails, who decides?") shared in the reading group, because lesson time is full.
3. **Q3, lesson 4.** Shorten Book Club I from 15 to 10 minutes (P2-1)?
4. **Q4, Course information block.** Approve the block of §3 for Mission Control, and give the "to be confirmed" items when they are known.
5. **Q5, assessment.** The proposal `ARVIOINTIKEHYS.md` (not published) needs a decision on its seven dimensions, the individual-versus-team rule and who moderates.

## 5. Checks run

`python scripts/test_jaksot.py` passes. The pages were built and checked with `check_layout.py` (see the pull request description for the run);
the three reviews required for changed pages are recorded in the pull request.
