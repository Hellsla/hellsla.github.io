VERDICT: PASS
CONTENT-HASH: c439c9ef5780f5c4

## Blocking
None.

## Polish
- lessons/FY6/fy6-12/lesson-answers.py:790 — stale comment "the kertaus item is qualitative … no numbers"; the item is now W = Fs (computed at the end of the file) — drop the comment.
- assets/sims/fy6/fy6-12/sim.js:1013 (packet line) — comment says "E_p green", the bar is drawn in ink (INKC) as the lesson and the figure say — correct the comment.

## Checked
- This round's diff (b8e9eea, sim.js): only the vignette, field-line glow, plate gradient and shadow, strobe-dot halo, particle shading, bar gradient and shadow, and the arrow head shape changed. model(), advance(), PART, E0, the xneg/V/Ep/Ek formulas, the readout, the simState keys and the adapter are unchanged. The arrow tip is still at the end point, so the force and velocity directions and their lengths are the same; bar heights still use val·bs/(2U).
- All numbers recomputed in one script with my own formulas, side by side with lesson-answers.py: figures (E = 5000 V/m, 50 V/cm, ±200 eV bars, V–x slope 100 V / 2,0 cm), pysähdy W = 1,0·10⁻⁷ J, worked example 4,806·10⁻¹⁶ J, 3,248·10⁷ m/s, 11 % of c; 5 keV gives about 42 000 km/s.
- koe-1: 20 000 / 10 000 / 5000 V/m; 161,6 / 323,2 / 646,4 ns; 500 eV. koe-2: 500 / 500 / 1000 eV; 309 / 13 262 / 220 km/s; ratio ≈ 43. These match the feedback and the model answer.
- siirto 42,0 km/s; the mistake values 1,33 / 29,7 / 41 996 and the check 4,5·10⁴ m/s; mass ratio 2,4·10⁵. tarkistus-2 300 eV (mistakes 30 000 eV and 4,806·10⁻¹⁷ J); virhe −4,8·10⁻¹⁷ J; exit −50 eV and 4,8·10⁻¹⁶ J; kertaus 1,0·10⁻¹⁵ J and its distractor 4,0·10⁻¹⁵ J.
- Model box limits: v ≤ 6,25 % of c; weight : electric force ≥ 4,9·10⁹ (alpha, 100 V over 10 cm); in the figure's field the ratio is 4,9·10¹⁰ ("kymmeniä miljardeja").
- Experiments isolate the varied parameter (U and particle locked; U and d locked). simState gives E, tns, EkeV, EpeV and vkms at the initial values (screenshots for koe-2 at 390 px and the sim at 1280 px agree: 10 000 V/m, 1,60·10⁻¹⁵ N, E_p 500 eV).
- Predictions, Etsi virhe and tarkistus-1: exactly one correct option each, and every distractor's feedback names the right mechanism (qEd = qU; the charge sets the energy and the mass the speed; the electron moves toward higher potential while its E_p = −eV falls).
- Definitions agree with the glossary and the circuit chapter: potential = E_p/q, potential difference = voltage, the field points from higher to lower potential, no work along an equipotential surface.
- Captions follow the guardrails: lightning's energy goes to light and sound, and the air's internal energy rises and is transferred as heat; the cloud base is negative.
