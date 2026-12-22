VERDICT: FAIL
CONTENT-HASH: ffca24b2ba7096c1

## Blocking
- A. inquiry.json:57, 62 and 182 — "suoraan verrannollinen" is used for a field that halves when the distance doubles. That is inverse proportionality. Line 182 is numerically false: "suoraan verrannollisena $2$", but under direct proportionality B(10 cm) : B(20 cm) would be 0,5. Line 57 answers the student who chose "puolet" by rejecting the wrong law, and line 62 has "nopeammin kuin suoraan tai neliöllisesti". — Fix: 57 "Kenttä ei ole kääntäen verrannollinen etäisyyteen."; 62 "paljon nopeammin kuin kääntäen verrannollisena etäisyyteen tai sen neliöön"; 182 "Jos kenttä olisi kääntäen verrannollinen etäisyyden neliöön, suhde olisi $2^2 = 4$, ja kääntäen verrannollisena etäisyyteen $2$."

## Polish
- inquiry.json:349 — "Kulma pohjoisesta on itäkomponentin ja pohjoiskomponentin suhde": the ratio is the tangent of the angle, not the angle — "Kulman tangentti on …".
- inquiry.json:263 — "kokonaiskentän suuntaiseksi eli kenttäviivan suuntaiseksi": with Earth's field on (exp-1) the needle does not follow the drawn lines, which are the magnet's own — "kokonaiskentän kenttäviivan suuntaiseksi".
- lesson-answers.py, exp-1 loop — the comment gives θ as 22,9° at 16 cm and 6,2° at 24 cm; the model gives 22,8° and 6,6°. The page does not show these.

## Checked
- All numbers recomputed with my own two-pole model. Exp-1: B_m 30,0 / 15,5 / 9,15 / 2,87 µT, θ 65,0° / 47,9° / 33,2° / 11,6°; ratio 10,4 (10,3 from the readouts, inside the tolerance).
- Exp-2: θ = 90°, 13°, −90°, 167°, 90° at φ = 0°, 45°, 90°, 135°, 180°. Both setups isolate the varied parameter.
- Worked example 17,9 µT, total 22,7 µT; components 14,3 and 50,0 µT; virhe 22,8 µT, 52°; siirto 37,6° with mistakes 55,0°, 59,0°, 52,4°; exit ticket 5000 µT, ratio 96.
- Sim code: the field, total field, needle direction and simState implement the stated model; limits are stated in the model box. Captures at 1280 px and in exp-2 agree with it.
- Figures: domains, bar field (S to N inside), Earth (S near geographic north), like poles; vector-sum and inclination measured to scale.
- Each choice item has exactly one correct option; apart from the item above, the distractors' feedback is right.
- Pole naming agrees in theory, misconceptions, summary and check-1; para- and diamagnetism stay out.
