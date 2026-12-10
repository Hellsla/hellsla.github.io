# TSC lesson file: template and rules (work queue 71.10a, B 357)

One lesson page is one file: `jaksot/transatlantic/lessons/lesson-NN.json` (two digits: `lesson-01.json`, `lesson-03.json` …
`lesson-16.json`). The file holds **one page object**, the same shape as an entry of `pages` in `jakso.json`, and
`scripts/jaksot.py` appends it after `jakso.json`'s own pages in the order of NN. Copy `lesson-02.json` (the model, Lesson 2
moved there word for word) and change it; never edit `jakso.json` for a lesson page, so lesson pull requests never touch the
same file. The Flight Plan page's list of lessons and the menu are `jakso.json`'s and are changed in their own pull request.

## The file
```
{ "file": "transatlantic-lesson-N.html",      N = the number of the file name, no leading zero (checked)
  "nav": "Lesson N",
  "title": "Lesson N · <name from the blueprint, section 3>",
  "lead": "<one or two sentences: the essential question and what the student does>",
  "blocks": [ ... ],                           blocks as in Lesson 2 (teksti, lista, taulukko, kuva, kortit, simulaatio, avattava, linkit, vertailu, kappale), each with a unique "id"
  "stages": [ ... ] }                          exactly as in Lesson 2 (71.8b)
```
Every block id is in exactly one stage; `python scripts/jaksot.py` and `python scripts/test_jaksot.py` check it.

## The nine sections of every lesson (as Lesson 2 carries them; the core activity first)
1. **Essential question** (the brief's, with a picture of it beside the objectives)
2. **Learning objectives** (what the student can do at the end; a few lines)
3. **Key concepts and vocabulary** (closed box where it is reference)
4. **Today's activities** (the minutes input / work / wrap-up of blueprint section 3, visible at once)
5. **Input**: the reading, simulation or short demonstration (Learn)
6. **Work**: the experiment, build or team task, with prediction, fair test or plan, safety, steps, the reading of the result (Investigate)
7. **Challenge**: one engineering or design task with a criteria table (Challenge)
8. **Exercises** with a model solution behind each task's own button, levels 1–3 (Exercises)
9. **Wrap-up**: Mission Log entry, a check-yourself exit ticket with its solution, how the lesson feeds the Mission Project, Book Club and magazine, next steps, sources (Wrap-up)

A section that the blueprint's row for the lesson does not call for stays short; never pad. Lesson 2 is the upper bound, not the length to reach.

## Stages (in this order, ids as in Lesson 2)
`start` Start · `learn` Learn · `investigate` Investigate · `challenge` Challenge · `exercises` Exercises · `wrap-up` Wrap-up.
Start holds sections 1–4, Learn section 5, Investigate section 6, Challenge section 7, Exercises section 8, Wrap-up section 9. Optional
material ("Go further", vocabulary, sources) is a closed box (`"open": false`). Solutions are `avattava` blocks inside the task, not
in the page's flow.

## Rules
- **English only.** Clear English for 16–19-year-olds who are not native speakers; short sentences, the course's scientific expressions explained once in an "English for …" table.
- **No promises.** Nothing is "planned", "coming" or "will be". The page says what the student does today. Where the blueprint marks a thing as conditional or not built (CanSat, publication), the page says nothing about it, or says what is done.
- **No names, logos or identifiable people**: no student, teacher, staff or partner-school names, no school or company logos, no photograph of a recognisable person. Space agencies' own names in a credit line are fine.
- **Values**: a constant or material value is MAFY's first; otherwise the value with its source behind a link. SI units, every number with its unit in LaTeX (`$9{,}81\,\text{m/s}^2$` style rules of `CLAUDE.md`, decimal point in English text).
- **Pictures**: NASA or ESA images only with a credit line in the caption ("Source: NASA …") and a link to the source page, or a drawn SVG in the figure palette; alt text on every picture; colour never alone.
- **Sources** are read before they are cited (a page opened, not remembered); a claim without a checked source is left out. A `linkit` block "Sources" closes the page.
- **No data collection.** No form, no account, no upload, no storage on a server. The Mission Log entry is a text the student writes in the browser and downloads (blueprint section 8); the surveys are the school's own form, linked, never built here.
- **Safety** lists stay short and are on the page before the step that needs them; warm water only, no mains electricity, no heating of anything but water.
- Limits as Lesson 2: no paragraph over about 120 words, a figure right after what it explains, one idea per paragraph, a model solution for every exercise.
- A lesson pull request changes its own `lesson-NN.json` and nothing shared; a shared change it needs goes to the coordinator first. It passes the three reviews (science, pedagogy, visual) before it is merged.
