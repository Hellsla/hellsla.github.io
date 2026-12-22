VERDICT: PASS
CONTENT-HASH: 5218d1d40f22f48b

## Blocking
(none)

## Polish
- lesson.md:142 (europe-at-night photo) — the photo is not explained by the paragraph it follows (biomass, fossil carbon) and teaches nothing the lesson uses; a picture for show — drop it, or tie it to a point (where the electricity demand is) in the caption.
- inquiry.json `muut-perusteet` (stage Tutki, not optional) — asks about waste, safety and land use before Teoria introduces them; the correct option is guessable from its wording, so the feedback carries the learning — mark it `optional`, or move it after the Teoria stage.
- inquiry.json `ennuste-2` — the prompt asks for a ratio with no basis to argue from (the table comes later), and the correct option's feedback adds a heavy claim about biomass versus coal; keep the feedback to the table's evidence and the "polton hiilidioksidi nolla" convention in one sentence.
- inquiry.json `koe-1` — the readout already shows "asettuu arvoon +16 °C" at the start state, before the student has varied anything; harmless, but the experiment's model values come from sources, not from the simulation. The model note says this; keep it in the conclusion's wording too.
- Workload — hook, 2 predictions, sim, experiment, data task, 2 non-optional choices, example, `kuljetus`, `perustele`, exercises and 4 checks plus exit ticket is at the top of one hour; consider making `kuljetus` optional.

## Checked
- Path from the opening question (small CO2 share, why the production method matters) to the slot's goals: greenhouse effect, fuels, life-cycle emission factors, other criteria; nothing beyond FY2 scope (FY3 deferred by chapter name).
- Predictions can be refuted: the experiment's 0 ppm row gives -18 C against +15 C; ennuste-2 is settled by the table; each wrong option's feedback repairs its misconception.
- Simulation (390 and 1280 px captures): legible, text behind Käyttöohje, Mallin oletukset and Laskennan selitys; model and calc state it shows source values, not computed ones.
- Emissions bar chart: scale shared, dark and light bars plus labels (colour not alone), values written; description gives the data without the answer.
- Worked example has seven stages, units carried, sanity check included.
- `perustele` has observable criteria that match the prompt; the model answer states the objection and a reply.
- Tarkista checks: concept, misconception-based distractors (biomass, per-kWh comparison); calculation check is a different unit (g/MJ).
- Exit ticket tests the core idea (m = e·E, not zero for wind, ~70 times coal).
- Finnish reads well; units in LaTeX; glossary terms used.
- Hash unchanged at the end of the review.
