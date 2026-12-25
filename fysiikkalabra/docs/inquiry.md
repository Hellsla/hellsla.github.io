# Inquiry-based lessons: `inquiry.json`

A lesson folder may carry `inquiry.json`. When it does, `scripts/build.py` lays the page out as inquiry stages
and the student acts before being told: a phenomenon, a prediction, an investigation, the model, a transfer task,
three checks. Without the file the lesson renders in the classic layout (theory, simulation, exercises, exit
ticket), byte for byte as before. The lesson's other files are unchanged by the framework: `lesson.md` still holds
the theory, `exercises.json` the 5/4/3 exercises, `exit-ticket.json` one to three quick questions (NOTES.md §11), the simulation the physics.
`inquiry.json` only says where those parts go and adds the activities between them.

The pedagogical brief behind this format is `docs/inquiry-spec.md`. Pilot: `content/fi/FY3/fy3-2/inquiry.json`.

Validate: `python scripts/inquiry.py <id>` (also run by `lint_lesson.py` and refused by `build.py`); errors name
the lesson, the file and the field, e.g. `fy3-2 inquiry.json: activities[2].choices[1].feedback: every choice
needs misconception-specific feedback`. Tests: `python scripts/test_inquiry.py`.

## Format (version 1)

```json
{
  "version": 1,
  "contribution": "One sentence for the reviewers: what this lesson adds that earlier lessons did not (not shown on the page).",
  "learn": ["laskemaan …", "selittämään …", "tunnistamaan …"],
  "prior": ["One fact the student already knows (luku *Chapter title*)", "..."],
  "activities": [ { "id": "pred-1", "stage": "ennusta", "type": "choice", "...": "..." } ]
}
```

Stages, in the order the page shows them (empty stages are not rendered; a stage may hold any number of
activities, so stages repeat, combine or are omitted by what the lesson needs):

| id | heading | typical content |
|---|---|---|
| `herata` | Pohdinta | `hook`, a retrieval `choice` on prior learning |
| `ennusta` | Ennusta (the first prediction in view, the rest in a closed box) | `choice` predictions with `reveal` tied to an experiment; competing explanations (`layout: "models"`) |
| `tutki` | Tutki | `sim`, `experiment` (guided, controlled variables), `interpret` (table, figure, measurements) |
| `selita` | Teoria | `theory` (Ydinajatus, Kaava), `reflect` |
| `sovella` | Esimerkit | `theory` (Esimerkki), error-spotting `choice`, `numeric` transfer task |
| `tarkista` | Testaa ja arvioi | the `exit` (Pohdintatehtävä) first, wherever it stands in the file, then three checks: a conceptual `choice`, a `numeric` or representational task, an `explain` |

The `exercises` activity is rendered in its own section "Tehtävät" after the lesson's stages and before Testaa ja arvioi
(the last stage, which closes the page), whatever its `stage` (human decision 2026-10-26; order changed 2026-11-06). The stage ids are the keys in the file and stay
(`selita`, `sovella` and `tarkista` kept their ids when the headings changed, 2026-11-05); the headings come from `lang/<lang>.json`
`inquiry.stage_<id>` and are what the student sees. The page's own detail is in `fysiikkalabra/CLAUDE.md` "Lesson page".

Every activity has `id` (lowercase, unique, and not one of the page's own ids `sim`, `exercises`, `exit`, `teoria` or a stage id), `stage`, `type`, optional `title` (plain text) and optional `hints`
(at most three strings, shown progressively: a guiding question, the representation or relationship, a worked
intermediate step). `optional: true` puts an activity in a closed box tagged *Optional*; `fold: "<short tag>"` (e.g.
`"Lesson 2"`) puts a required part in the same closed box under its own tag, so that it stays unseen (and its
reveals stay closed) until it is opened. Text fields are markdown with `$…$` LaTeX. Activity types:

| type | fields | renders as |
|---|---|---|
| `hook` | `text`, optional `question` | the phenomenon, in the lesson's voice, and the question it raises |
| `text` | `text` | a paragraph wherever one is needed |
| `choice` | `prompt`, `choices: [{text, correct?, feedback}]`, optional `justify`, `reveal`, `layout`, `solution` | radio buttons; feedback for the chosen option after *Vastaa*. With `reveal: {"after": "<experiment id>", "min": n}` the choice is a **prediction**: it locks on commit and its feedback stays hidden until that experiment has recorded `min` measurements. A prediction the simulation cannot test (which explanation is right, when the sim draws only the model's result) uses `reveal: {"after": "<theory id>"}` instead: its feedback appears once that theory section has been on screen. `reveal.pending` (plain text, no markdown) replaces the waiting message, e.g. where the evidence is ("Feedback opens with the box “After the visit”."). `justify: true` adds an optional written reason. `layout: "models"` presents the options as competing explanations. |
| `experiment` | `intro`, `initial: {param: value}`, `locked: [param]`, `vary: param`, `vary_decimals?` (0–6, the decimals of the varied parameter's column; a count: `0`), `measure: [key or {key, label, decimals?}]`, optional `predict` (below), `units: {param: unit}`, `names: {param: label shown instead of the key}`, `values: {param: {value: words}}` (a select's option named in the *Alkutila* line, e.g. `{"kitka": {"1": "pieni kitka"}}`), `min`, `question` | a guided investigation on the page's simulation: *Aseta alkutila* sets `initial` and locks `locked`, the student changes `vary`, *Kirjaa mittaus* records `vary` and every `measure` key of `simState` into a table, *Nollaa* resets. A linked prediction is revealed at `min` rows (default 2); the optional `question` (a `choice`, `numeric` or `explain`) appears at the same point. |
| `interpret` | `text`, optional `question` | a supplied representation (markdown table, inline SVG, measurements) and a question on it |
| `numeric` | `prompt`, `answer`, `unit`, `tolerance` (relative, default 0.02), optional `mistakes: [{value, feedback}]`, `hints`; `solution` (required: the complete steps of NOTES.md §3 "Complete solutions", shown behind *Näytä ratkaisu*) | the same browser-side check as the exercises (decimal comma or point, empty and non-numeric input asked again, two tries before pointing at the solution) plus feedback for listed common mistakes |
| `explain` | `prompt`, `model`, `criteria: [text]`, optional `pair` | a written explanation; a button shows the model answer and the self-assessment checklist |
| `reflect` | `prompt`, `predictions: [choice ids]` | the student's own predictions beside the evidence verdict, "Muuttaisitko ennustettasi?" and a reason |
| `theory` | `sections: ["Ydinajatus", "Kaava", …]` | those `## ` sections of `lesson.md` by their key (`## Kaava: Lämpömäärä` is the section "Kaava", shown as "Lämpömäärä"; each placed once; sections placed nowhere are appended to Teoria) |
| `sim` | optional `text` (a lead of at most 30 words), `howto`, `model`, `calc` | the free-exploration simulation (at most one; needed before any `experiment`) with closed boxes Käyttöohje, Mallin oletukset and Laskennan selitys under its readout; a longer `text` without them goes behind one box "Käyttöohje ja mallin oletukset" |
| `exercises` | optional `text` | the three exercise levels (at most one) |
| `exit` | (`text` ignored) | the exit ticket (at most one): rendered first in Testaa ja arvioi with the shared lead `inquiry.exit_lead`, no nav link of its own (teacher 2026-11-04) |

A CSV export of an experiment's table (work queue 52.1, teacher 2026-12-05 B 245, B 255, B 276; plan
`docs/audits/2026-12-05-mittausdatan-vienti-suunnitelma.md`; tried with Graphical Analysis Pro 2026-12-05 and 2026-12-13):
`"export": {"columns": [{"key": "h", "name": "h", "unit": "m", "decimals": 1}, {"key": "pTotal", "name": "p", "unit": "kPa", "decimals": 1, "noise": 1.0}]}`.
- One icon button (`.exp-export`, an arrow down into a tray, named by the existing `inquiry.exp_csv`; no visible text, no status
  line) next to *Kopioi taulukko*; off until a row is recorded. It downloads the recorded rows (read from the experiment's rows, not
  from the DOM) as `ruukkilabra-<page>-koe<n>-<tag>.csv`; the tag is the `js` strings `export_tag` (`simuloitu`) or, when a column
  has `noise`, `export_tag_noise` (`simuloitu-hajonta`), in the page's language. The icon shows a tick for 1.5 s; a failure changes nothing.
- The file: UTF-8 without BOM, LF, header `name (unit)` per column (`h (m),p (kPa)`; no `Data Set 1:` prefix, no meta row), comma
  separator, decimal point, each number with the column's `decimals` and without trailing zeros. The first column is the varied
  parameter; the others are `measure` keys. `name` and `unit` are plain ASCII without comma, quote or LaTeX (`m/s2`). A recorded row that lacks a number in some column is left out of the file (never `0`, `NaN` or an empty line).
- `noise` (sigma ≥ 0, never on the varied column) is the built-in scatter (the student does not choose it): the written value is
  `round(true + sigma·z, decimals)` where `z` is a function of the state: FNV-1a (32 bit) of
  `<page>|<experiment id>|<column key>|<locked name=value sorted by name>|<vary>=<value>` seeds mulberry32, whose two numbers go
  through Box–Muller and are clamped to ±2. No clock, no `Math.random`: the same state gives the same file on every device
  (`scripts/export_noise.py` is the Python mirror, `window.flExport` the page's; `test_export_noise.py` compares them on every
  state of fy3-4 and fits lines to 20 000 subsets). An experiment with `export` should have a `noise` column, because analysis of
  data without error teaches no error estimate; the task text says that the data are simulated and have a computed error.
- Nothing is sent and nothing is stored; the file is made in the browser.

A numeric prediction in an experiment (work queue 53.1, teacher 2026-12-05, B 278): `"predict": {"key": "h2", "at": {"F": 200},
"unit": "m", "tolerance": 0.05, "abs": 0.1, "hide": false, "prompt": "…"}`.
- `key` is one of the `measure` keys; `prompt` (Markdown, lesson content) asks for its value. `at` names the value of the
  varied parameter the prediction is made for: *Aseta alkutila* sets it after `initial`, and the *Alkutila* line shows it.
- The student writes one number (decimal comma or point, the same reading as `numeric`) and presses *Lukitse ennuste*. The
  field locks for good, like a committed choice; it is kept in `localStorage` (`fl:<page>:<experiment id>-predict`).
  *Kirjaa mittaus* stays disabled until the prediction is locked, and a measurement whose predicted key has no value yet
  (a sim that measures only after a run) is not recorded.
- Under the table the first measurement made at the `at` setting (without `at`: the first measurement) is compared with
  the prediction: "Ennustit … Simulaatio antaa … Ero …", then whether they are close:
  `|prediction − reading| ≤ max(tolerance · |reading|, abs)` (`tolerance` default 0.05, `abs` default 0, for a reading near
  zero). The prediction is shown as written, the reading as in the table, the difference between those two shown numbers.
  No points, nothing sent; *Nollaa* clears the table and the comparison, never the prediction.
- A `reflect` may list the experiment's id in `predictions`: the prediction and its comparison show there too.
- `hide: true` keeps the reading out of sight until the prediction is locked: the page calls
  `simAdapter.hide([key], true, <lang js.predict_hidden>)` when the adapter is ready and `hide([key], false)` at the lock.
  The sim must give `hide` to `defineSimAdapter()` (below); `test_inquiry.py <id>` fails a `hide: true` on a sim without it.
  Without `hide`, a reading the sim shows at once is in view before the prediction: use it only where the reading does
  not exist before a run, and note that the student can still run the sim before locking.

Force diagrams (teacher 2026-10-29, docs/force-diagrams.md):
- `"fbd": "identify" | "select" | "error" | "draw" | "equations"` on any task names the force-diagram skill it practises; `coverage.py` compares the tags with the lesson's plan in curriculum.json.
- A `choice` option may carry its own `"figure": "<id>"`, and `layout: "figures"` shows the options as figures side by side (every option then has one). The figures' descriptions say what is drawn, never which is right.
- An `explain` with `"draw": true` is a drawing task: the student draws on paper and ticks *Olen piirtänyt voimakuvion paperille* (a notes field is optional), then sees `"model_figure": "<id>"` above the `model` text and the criteria.
- A criterion may be a shared one, `{"key": "fbd_forces", "detail": "…"}` (lang "criteria": `fbd_object`, `fbd_forces`, `fbd_directions`, `fbd_representation`, `fbd_magnitudes`, `fbd_equations`), with the task's specifics in `detail`.

In the `tarkista` stage a wrong `choice` or `numeric` answer also shows where to practise (teacher 2026-10-29): by default the shared sentence `inquiry.check_practice` pointing at the chapter's exercises, or the activity's own optional `"practice"` text (Markdown, e.g. a link to a named exercise level). It is a suggestion only; nothing is graded or stored.

Rules the validator enforces: `version` is 1; `contribution` is non-empty; `learn` holds two or three goals of at most about 20 words each, shown on the page under "Tällä tunnilla opit" and completing that sentence ("laskemaan …", English "calculate …"; `scripts/objectives.py`, teacher 2026-10-29) (teacher 2026-10-27; `prior` shows as the list "Pohjatiedot", its "(luku …)" as a link to that chapter); ids are unique; every choice has
feedback and exactly the correct options marked; `reveal.after` names an experiment or a theory section; `locked` does not contain
`vary`; `theory` sections exist in `lesson.md` and appear once; `reflect.predictions` are activity ids; hints
are at most three. What it cannot check, the reviewers do (below).

Fields any activity may carry (2026-10-26):

| field | on | behaviour |
|---|---|---|
| `optional: true` | any type but `sim` and `exercises` | the activity goes into a closed box "Valinnainen …" (its `title`, or the type's name) and the intro notes how many optional items there are; everything outside these boxes is the lesson's core path. A required `explain.after` or prediction `reveal.after` may not point at an optional experiment. |
| `core: true` | `choice`, `experiment`, `interpret`, `numeric`, `explain` (never with `optional`) | the task is tagged *Ydintehtävä* like a core exercise (teacher 2026-11-05, "ydinpolku"): the reasoning, drawing, graph and investigation products a student should not skip, so the core path is not only the calculations. Mark only what the chapter's goals need; a written or drawn task needs no numeric check. Marks set or removed, nothing else, carry with the category `core-mark`; the module's core path as a whole is reviewed in `docs/core-path/`. |
| `after: [experiment ids]` | `explain` | a conclusion from the student's own measurements: the model answer opens only when each listed experiment has its `min` rows and the student has written something (15 characters). Every `explain` waits for the student's own text; `after` adds a *Kopioi muistiinpanoihin* button that copies the tables and the answer. |
| `source` (+ `source_note`) | `interpret` | what the numbers are: `measured` (`source_note` naming where it was measured is required), `statistics` (official or published statistics; `source_note` naming the source and year is required), `simulated`, `model` or `example` (invented, rounded numbers for a realistic situation; 2026-10-28, FY2). Teacher 2026-11-13: no tag or pill. Under the table or graph a small source line: `measured` and `statistics` show "Lähde: <name year>" (the note's first sentence without parentheses, about 120 characters at most, a link when the note names an address; the whole note in the title attribute, so write the source name first and the method after it), `example` and `simulated` show "Esimerkkiaineisto.", `model` nothing (`inquiry.source_line`). The field stays: invented data is never presented as measured. |

Experiment tables are captioned *Simulaation lukemat*: values read from a model are not measurements.

Guidance, not enforced: a prediction before every investigation; no feedback that answers the opening
question before the student has committed; the varied parameter alone changes in an experiment; model values
from a simulation are called model values, measurements measurements; the three checks in Tarkista cover a
concept, a representation or calculation, and an explanation or transfer; the exercise counts stay 5/4/3 unless the
course's `exercise_levels` says otherwise. The stages are a frame, not a template: what the student does in them
depends on the topic (NOTES.md §5). Options are shown in a seeded shuffle, so no text may refer to an option by its
letter or place (the validator rejects it).


### A measurement that is not made yet

*Kirjaa* refuses a reading that waits for the student's action (existing message `exp_no_value`):

- `simState.pending`: a list of the keys that have no measurement yet (`['aika', 'vLoppu']` before the fall ends). Use it when the
  key holds a number before the run (0) or the sim has no `running`.
- A key that is `null` in a sim with `running`, until `done`.
- Any key while `settling` is true, `arrived` is false, or `done` is false in a sim without `running`.
- `0`, and `null` in a sim without a run (fy7-11: the ray does not leave the prism), are results and are recorded.

`measure: [{key, label, decimals: n}]` fixes the decimals of a column when three significant digits lose the result (fy7-4,
247,75 g). Without it: three significant digits. A value under 10⁻⁶ is written as 0. `scripts/test_inquiry.py` lists the
experiments that start without a measurement (`UNMEASURED`) and tests both directions in every lesson.

## Page behaviour (`templates/inquiry.js`)

Everything runs in the browser; nothing is sent anywhere. A student's choices and written answers are kept in
memory and copied to `localStorage` (per device, wrapped in try/catch) so a reload does not lose a committed
prediction; the page works without storage. Feedback uses text and an `aria-live` output, never colour alone.
Controls are native (`radio`, `textarea`, `button`, `details`), 40 px tap targets, keyboard operable. The first
required prediction of Ennusta is always in view; further predictions wait in one closed `<details>` box "Lisää ennusteita"
(none for a lesson with one prediction; `fysiikkalabra/CLAUDE.md` "Lesson page" 3). Its summary counts the answers
("vastattu 1/2 · palaute 1/2"), closing it keeps them, and a link to a prediction in it (the reflection's
"siirry ennusteeseen") opens it. On a wide screen the simulation stays
in its column beside the experiments and moves level with the one the student starts; on a phone it moves into it. Reduced
motion is respected by the simulation embed. Without JavaScript the page shows every stage, the prompts and the
options; feedback, experiments and the model answers need it.

## Simulation interface

A sim exposes an adapter by calling, once in `setup()`:

```js
if (window.defineSimAdapter) window.defineSimAdapter({
  params: { F: { input: sF.elt, unit: 'N' }, s: { input: sS.elt, unit: 'm' }, t: { input: sT.elt, unit: 's' } },
  reset: () => { sF.value(60); sS.value(10); sT.value(5); u = 0; running = false; },
  step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
});
```

`window.simAdapter` then has `params`, `capabilities` (`set`, `lock`, `reset`, `pause`, `hide`), `get()` (one frame is
drawn, then `window.simState` is returned, so values are fresh even while the sketch is paused off-screen),
`set({name: value})` (writes the control and fires `input` and `change`), `lock(name, on)` (disables the control
and marks its label "(vakio)"), `reset()`, `pause()`, `resume()`. A sim that passes `hide: (keys, on, label) => { … }` gets `hide(keys, on, label)` and `hidden` (`{key: label}`): while a key is hidden the sim draws "?" for that reading in its readout and canvas (it may show `label` in the readout); `window.simState` keeps the value. The physics stays in the sim and
`window.simState` is untouched, so `tests/sims/<id>.json` keeps passing. An `experiment` whose parameters the
adapter does not declare shows its setup and a note instead of the buttons; a sim without an adapter still
offers free exploration.

### Dragging in the picture (`flSimDrag`, work queue 58.1)

A sim whose picture has something the reader moves registers its handles once in `setup()`, after the canvas exists:

```js
if (window.flSimDrag) window.flSimDrag(cv, {
  handles: () => [{ id: 'kompassi', x: cx, y: cy, r: 24 }],          // sketch coordinates (600 wide), read after every frame
  params: { r: slR.elt, phi: slP.elt }, wrap: { phi: true },           // slider mode: the sliders stay the truth
  toParams: (x, y) => ({ r: …, phi: … }),                              // pointer position -> slider values (clamped and snapped by the helper)
  keys: { ArrowUp: { r: 1 }, ArrowDown: { r: -1 }, ArrowLeft: { phi: 1 }, ArrowRight: { phi: -1 } },   // steps of the slider per key (Shift: five)
});
```

`sim-embed.js` puts a focusable element (`.sim-handle`, `role="slider"`) over the canvas at each handle, at least 40 px
across, and keeps it there as the picture changes. The pointer (mouse, touch, pen) and the arrow keys act on that element:
only the handle takes the touch, so the page scrolls from everywhere else on the canvas; a focused handle shows the focus
ring; a screen reader reads its name (`label`, a text the sim has already, or the labels of its sliders) and its value
(`value`, or the sliders' values).

- **Slider mode** (`params`, `toParams`, `keys`): every move is written to the inputs and announced with `input` and
  `change`, so experiments, the adapter, the tests and the readout see it as a slider move. An input an experiment has
  locked is never written (a drag used to bypass the lock: BUG 1 of the 2026-12-05 audit), and a handle whose inputs
  are all locked is `aria-disabled`.
- **Callback mode** (`onDrag(x, y, handle, phase, event)` with phase `start`, `move`, `end`; `onKey(dx, dy, handle,
  event)`): for a handle with no slider behind it (the tip of a force arrow, a probe, a body moved by hand). The sim
  keeps the state itself and shows it in `window.simState`; a value that cannot be repeated is not recorded by an experiment.
- A handle may carry its own `params`, `toParams`, `keys`, `wrap`, `onDrag`, `onKey`, `label`, `value` and `disabled`;
  the ones of the spec are the defaults. A handle that is left out of `handles()` is hidden.

The pilot is fy7-1 (the compass); the sims named in work queue 58 follow. `test_sims.py` checks every handle (size, name,
keys, mouse, touch, scrolling beside it, locks) at 390 and 1280 px.

## Migrating a lesson

1. Read `meta.json` goals and prerequisites and the curriculum slot; write `contribution`, `learn` (2–3 goals, NOTES.md §8) and `prior`.
2. Decide which stages the lesson needs and what the student should do first. Not every lesson needs an
   experiment: a lesson without a sim uses `interpret` on a table or figure, or a competing-models `choice`.
3. Write the predictions so that the investigation can refute them; write every wrong option's feedback as a
   misconception repair, not "väärin".
4. Place the existing theory (`theory`), the sim (`sim`), the exercises and the exit ticket. Keep the worked
   example and the exercises; add one transfer `numeric` with hints and mistakes, one error-spotting `choice`.
5. Add the sim adapter to `sim.js` (parameters that experiments set or lock; reset; step).
6. `python scripts/check_lesson.py <id>` (it runs `test_inquiry.py <id>` and `check_choices.py`), look at the preview at 360 and 1280 px.
7. `inquiry.json` is lesson content: it is in the content hash, so both reviews must pass the lesson again.

## Testing

`scripts/test_inquiry.py <id>` runs on every lesson in `check_lesson.py` and CI: stage order and navigation, every
rendered option with its own correct flag and feedback, right and wrong answers to plain choices, predictions that
commit without feedback and are revealed by their experiment with the committed option's feedback, every
experiment on the adapter (its parameters and measured keys exist, initial state, locks, two measurements, no row when a
locked quantity has moved or another experiment's Alkutila is set, the sim's Alusta keeping the locked quantities, reset;
a sim that measures after a run gets its main button pressed), forms, console errors and the 360 px fit. Without
an id, `scripts/test_inquiry.py` covers validation messages, classic-layout compatibility, every activity type's
rendering, prediction-before-feedback sequencing, initial conditions, locked controls, recording, reset,
numeric handling (comma, invalid, mistake feedback, retries), progressive hints, model answer, reflection,
reload persistence, keyboard commit and the 360 px layout. Part 3 covers `predict`: validation, recording blocked before the lock, comma and invalid input, the comparison on both sides of the margin, `abs` near zero, `hide` on and off, reload, 360 px. These prove the mechanics, not the learning: whether
a sequence teaches is answered in the classroom (see the evaluation plan in the migration pull request).
