VERDICT: FAIL
CONTENT-HASH: 02a114085dad4f89

## Blocking
- `content/fi/FY7/fy7-15/inquiry.json` (koe-kalvo, koe-1, johtopaatos) — Tutki shows only Koe 1 (records θ₁ and I₁) and then the core Johtopäätös, which asks from "taulukkosi" how the analyser intensity depends on the angle. That table is produced by "Koe 2" (id koe-1), folded below the question in "Lisää tutkittavaa", and the model answer stays locked until it is done (captures stage-tutki-390-2, lab-1280). A student cannot answer from what is in front of them, and the key investigation reads as extra. — Put koe-1 before koe-kalvo in `activities` (it then shows with the conclusion), make ennuste-kierto the first prediction and ennuste-yksi a further one, and renumber Koe 1/2 and Ennuste 1/2. ennuste-yksi may still be revealed by the folded, non-optional koe-kalvo.
- `content/fi/FY7/fy7-15/inquiry.json` (tarkistus-3) — The core Selitystehtävä asks for the transmitted share at 60° and its criterion says "Lasken Malusin lailla", but Malus's law is syventävä here (slot, `contribution`, the closed theory box). A core-path student cannot meet it. — Delete the 60° question, its two calculation sentences in the model answer and the calculation criteria (keep "first film halves" only if the question still asks it), or ask what changes at 0° and 90°, which the core text covers.

## Polish
- `lesson.md` (second pysahdy) and `inquiry.json` (esimerkki-lasit) — Both ask the tilted-head glare question, so Esimerkki 1 is mostly recall. — Change the pysahdy situation, e.g. to glare from a vertical window.
- `inquiry.json` (koe-2) — The three-film experiment is folded although `contribution` calls it core. — Correct `contribution` or bring it onto the visible path.
- `inquiry.json` (koe-1 `locked`) — The unused "P₂ (pois)" slider stays active. — Add `theta2` to `locked`.
- `lesson.md` (Polarisaattori, Näytöt ja 3D-elokuvat) — Paragraphs exceed about 120 words. — Split; in the latter start a new paragraph at "3D-elokuvassa".
- `lesson.md` (Yleinen virhekäsitys) — "Siksi kulmalla ei ole merkitystä ensimmäisessä polarisaattorissa." repeats the preceding sentences. — Delete it.

## Checked
- Round 1 fixes: koe-kalvo varies θ₁ and can refute ennuste-yksi; tarkistus-3 is a new situation.
- Slot goals covered; Malus and Brewster marked syventävä elsewhere.
- Opening question answered in theory and revisited.
- Predictions 2 and 3 can be refuted by their experiments.
- Worked example staged, symbolic before numbers.
- Figures and sim legible at 390 px.
- Phone-screen data task reasoning sensible.
- Exit ticket tests core ideas.
