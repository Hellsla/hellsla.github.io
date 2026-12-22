VERDICT: PASS
CONTENT-HASH: 91b63e01183b460b

## Blocking

## Polish
- inquiry.json:114,119,123 — pred-3 feedback says "Teoriatiivistelmä"/"Teoriatiivistelmässä", but the stage is named Teoria. — Use "Teoria johtaa tämän ..." and "Teoriassa näet ...".
- inquiry.json check-c2 — repeats pred-3 (narrow pipe and pool, only 2,0 m changed to 1,0 m), already answered with feedback, so it tests recall. — Use a new context, e.g. equal depth at a diver in a small pool and in a lake.
- lessons/FY3/fy3-4/figures.py:56 — "paine pohjalla" marks the column's base, which is above the pool floor, and writes p = ρgh although p later means total pressure. — "veden aiheuttama paine patsaan pohjalla", Δp = G/A = ρgh.
- lesson.md:139 — the Kaava step of the example starts from F = ρghA, not from the basic equation. — Start with p = F/A, so F = pA = ρgh·A.
- inquiry.json (johtopaatos) — prompt says "mittaustesi perusteella" although the values are model values, and criterion "Erotin mallin laskemat arvot mittauksista" is not asked. — "Kirjoita mallin arvojen perusteella ..." and drop that criterion or ask for it in the prompt.

## Checked
- Path: prerequisites suffice; column derivation is stepwise; the dam question is answered; scope matches the slot.
- Predictions come before evidence; exp-1 and exp-2 vary one quantity with the other locked and can contradict the distractors (model values, stated as such).
- pred-3 is settled by the column derivation, not the sim.
- Feedback addresses the specific misconceptions; no answer disclosed before commitment.
- Worked example staged in seven steps with principle and reasonableness check.
- Siirto, Etsi virhe, checks and exit ticket test the core idea; hints are progressive.
- Figures sit by their paragraphs and are legible at 390 and 1280 px.
- Simulation readout and controls usable at 390 and 1280 px.
- Workload fits one lesson; extra investigations are optional.
