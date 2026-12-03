VERDICT: FAIL
CONTENT-HASH: 4612c17ebdb6e5fc

## Blocking
1. [Major] inquiry.json hook vs ennuste-huone / ennuste-huippu — the hook states the answers before the student commits: "Huoneenlämpöinen tanko ei hehku, mutta lämpökamera näkee sen ja sinut pilkkopimeässäkin" (the answer of Ennuste 2: radiates infrared, no glow) and "tummanpunaisena, ... oranssiksi, keltaiseksi ja lähes valkoiseksi" (the direction of the shift in Ennuste 1) — fix: end the hook at the glow colours and the question; move the thermal-camera sentence to the Johtopäätös or the reflect.
2. [Major] lesson.md basalt-lava-flow caption — "Jäähtynyt pinta näyttää harmaalta, koska se säteilee lähes pelkästään infrapunaa": a body's own infrared is invisible; the grey is reflected daylight. This teaches emission and reflection as one cause, contradicting the lesson's own point that cool bodies are not seen by their own radiation — fix: "Jäähtynyt pinta näyttää harmaalta, koska se heijastaa päivänvaloa; sen oma säteily on lähes pelkästään infrapunaa, jota silmä ei näe."

## Polish
1. [Minor] lesson.md "Säteilyn vaikutukset" and "Lähteenä kiihtyvässä liikkeessä oleva varaus" — each paragraph holds three or four ideas and runs over about 120 words (non-ionising, ionising, UV skin damage, X-ray tube, absorption) — fix: split by idea under short subheadings.
2. [Minor] lesson.md "Säteilyn vaikutukset"/"Säteilyteho kasvaa jyrkästi" — Stefan–Boltzmann law and "lämmittää kasvoja jo metrien päästä" (a non sequitur) go beyond the slot ("spektri riippuu vain pintalämpötilasta") and workload is high for an hour (7 theory parts, two predictions, two experiments) — fix: cut or move the T⁴ paragraph to an optional box.
3. [Minor] inquiry.json — "spektri riippuu vain pintalämpötilasta, ei aineesta" (slot refinement) is never investigated (the sim has only T) or checked; the optional explain check is the only place it appears — fix: one check option or the Lisää tutkittavaa task comparing two materials.
4. [Minor] inquiry.json virhe — the 900 °C example is already worked in the text's Yleinen virhekäsitys, so the answer is known; the item is also optional — fix: use another temperature (e.g. 1500 °C).
5. [Minor] inquiry.json kertaus-aalto uses 700/400 nm while the text gives 750/380 nm; exit ticket tests no source of radiation (a goal) — fix: align the values; replace exit question 1 with an accelerating-charge case.

## Checked
- Recomputed: 966/483 nm, 9659 nm, 5773 K, 1072 nm, 1380 K = 1106,85 °C, mistake values 1192,59 and 1,07208: all correct.
- Staged example has seven stages, one step each; solutions symbolic before substitution.
- Sim 1280 px: peak found from Planck curve, not Wien; koe-1 locks the range, three temperatures give the constant product.
- Option feedback names the misconception; no letter references.
- Finnish terms and cases correct.

## Scores
- 2 Learning design: 3 — good experiment (emergent λmax), but the hook gives the predictions away.
- 3 Lesson form: 3 — figures good; a misleading caption; dense paragraphs.
- 4 Exercises/checks: 4 — realistic mistakes; exit ticket skips sources.
- 5 Finnish: 5 — no errors found.
- 6 Phone/interaction: 4 — sim and table fine at 390 px; the visible-share and colour evidence in koe-2 is not recorded in the table.

Findings: Critical 0, Major 2, Minor 5.
