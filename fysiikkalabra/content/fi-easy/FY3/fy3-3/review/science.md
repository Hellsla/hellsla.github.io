VERDICT: PASS
CONTENT-HASH: 51b86036523c51e3

## Blocking

## Polish
- content/fi-easy/FY3/fy3-3/inquiry.json:18 — "Ainoa muutos on ilman lämpötila": the pressure has changed too — e.g. "Ilmaa ei ole lisätty. Sen lämpötila on noussut."
- content/fi-easy/FY3/fy3-3/inquiry.json:382 — "$k = …$, Paine on nolla": comma before a new sentence — full stop.
- content/fi-easy/FY3/fy3-3/inquiry.json:225 — "$300\,\text{K}$:stä" — "$300\,\text{K}$:sta", as elsewhere in the file.
- content/fi-easy/FY3/fy3-3/inquiry.json:395 — "kolme merkitsevää numeroa, kuten taulukon lämpötiloissa": 27 °C has two — "asteen tarkkuudella, kuten taulukon lämpötilat".
- lang/fi-easy.json:420 `exp_no_value` (shared) — shown when recording while the pressure settles, without saying that waiting helps — add "vielä. Odota hetki."

## Checked
- One script recomputed the numbers: gas table (100; 107.3; 114.6; 122.0; 129.3; 136.6), k = 0.37, θ₀ = −270.3 °C, −23.15 °C, 1.035, pred-1 2.00 and 1.41, pred-2 50 → 100, virhe 128.2, siirto 121.7, mistakes 404 and 83.8, check-2 −273.
- Every choice item has exactly one correct option; the distractors are wrong and their feedback gives the right reason.
- Theory conditions stated: closed rigid container, dilute gas far from liquefying; limits for liquids and solids; absolute zero is minimum energy, not no motion.
- Sim code read: each speed scales with √T and mean square speed is 1 in model units, so the pressure expectation is T/V; the histogram range holds every particle at 100–600 K.
- Independent port with random seeds, mean (theory): 49.8 (50), 99.5 (100), 198.5 (200); V = 2.0 dm³ 49.8 (50); V = 0.5 dm³, 600 K 395 (400).
- After a change of T or V the sim gives no pRel until its 1.5 s window is full (read in the code; not run in a browser here); the experiment texts tell the student to wait.
- exp-1 locks V and exp-2 locks T; simState gives the measured keys. Translated readout and axis texts say the same as the model text (different speeds, T sets the mean).
- Extrapolation points and the kelvin-scale ticks are to scale; micro-model has equal boxes and particle counts.
