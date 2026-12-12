VERDICT: FAIL
CONTENT-HASH: 79ac950819660a4c

## Blocking
- Variant `kmh-ms`, error `kmh-ms-jaettu-1000` (fi, fi-easy, en): the formula is `v / 1000` (packet: 5.00 km/h gives 0.00500), but the feedback says "Kilometrit on muutettu metreiksi, mutta tunnit ovat vielä mukana". That mistake (km to m, hours forgotten) gives `v * 1000` (5000). So the feedback does not fit the value it is shown for, and the real typical wrong answer 5000 gets no feedback. Fix: formula `v * 1000` (check it never ties with another error or the answer) and keep the text. Compare `ms-kmh-vain-metrit`, where `v / 1000` is correct.

## Polish
- Step 5 "Sijoitus" attaches the new unit to the old number: "v = 1/3,6 · 72,0 m/s", "t = 60 · 1,69 s", "A = 0,0001 · 123 cm²→m²" style. 72,0 is in km/h. The lesson (Kaava: Yksikkömuunnokset) teaches replacing the old unit with its value in the new one ("4,2 km = 4,2·1000 m"). Show it that way, e.g. "v = 72,0 · 1/3,6 m/s" or "72,0 km/h = 72,0 · (1/3,6) m/s". Better still: one line with the unit relation substituted, so units visibly cancel. Same in etuliitteet.
- `gcm3-kgm3-lineaarinen` (r·100) is a mixed error: mass is also unconverted, but the feedback names only the volume. A student who fixes only the volume lands on `vain-tilavuus` (r·10^6). The more typical linear-volume error (mass converted, 10^-2 volume: r/10) has no feedback. Consider r/10 and a text that says what was done.
- `min-s` is `tarkka`: t = 1,69 min gives 101 s (rounded), and a student who types 101,4 is marked wrong with no message. The question never says "kolmella merkitsevällä numerolla". Consider `tavallinen`, or add the s.f. reminder to the question line.
- Reading: min-s contexts "Kierroksen aika mitataan kellolla: 16 min." and "Kokeessa ajanotto näyttää ajaksi 5 min." are stilted. Simpler: "Juoksukierroksen aika on 5,20 min." / "Kokeen kesto on 5,20 min." (en: "A lap is timed with a clock: ..." likewise).
- fi-easy: only the solution is simplified. Words left hard: "muunnoskerroin" (explained in step 2, good), "merkitsevää numeroa", and the feedback "kuutioitu", "neliöidään", "suhde" (identical to fi). Give easy wordings, e.g. "Pinta-alassa kerrotaan kaksi pituutta, joten myös kerroin kerrotaan kahdesti itsellään."
- Directions: only km/h and m/s are practised both ways; the other four go one way. Acceptable for one skill, but cm²→m² and cm³→L never show the reverse.
- Prerequisites: the lesson never meets L = dm³, 3,6 or g/cm³. The solutions derive them, so it is not blocking, but cm³→L and g/cm³ are mildly beyond the chapter text (a stretch, with a feedback line that teaches 1 L = 1000 cm³).

## Checked
One skill (unit conversion with a derived factor); ranges and contexts are plausible (card 10 to 99,9 cm², lap 1 to 16 min, train 40 to 250 km/h); one 4 s.f. variant is explained. The surface varies and the structure stays. Feedback is blame-free, comes after an attempt, and names direction or factor without giving the answer (apart from the one error above). Solution has all seven steps in fi, fi-easy and en; en matches fi. Sample renderings and 360 px captures read cleanly; no timer or points, pressure low. pedagogiikka §20 used as an aid only.
