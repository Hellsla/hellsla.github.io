VERDICT: PASS
CONTENT-HASH: c641fe89404db8e9

## Blocking

## Polish
- lesson.md:106 (and inquiry.json "pohdi" prompt) — "LED syttyy vain toisin päin kytkettynä" can be read as "lights only when reversed", the opposite of the hero picture — "Miksi LED syttyy vain yhteen suuntaan kytkettynä, ja miksi LEDin virtaa pitää rajoittaa, vaikka hehkulampun voi kytkeä paristoon suoraan?"
- lesson.md:145 — "Hehkulampun langan resistanssi kasvaa, kun lanka kuumenee. Siksi lamppu rajoittaa itse virtaansa." repeats line 120 word for word, and in the etuvastus section it interrupts the thread about constant-current sources — delete it here (tarkistus-3 still covers the bulb) or keep it in only one place.
- lesson.md:145 — the paragraph is long (about 12 sentences) — split it at "Yksinkertainen LED-piiri voidaan kytkeä…" so the etuvastus definition stands alone.
- inquiry.json "kertaus" — an optional retrieval item with correct answer 200 Ω, fine, but its feedback "Tänään vastus rajoittaa LEDin virtaa" gives away the lesson's finding before the predictions; reword to "Tässä luvussa vastus liitetään LEDin kanssa sarjaan."

## Checked
- Round-1 changes: the reworded LED-straight-to-battery sentences (line 145, tarkistus-3 model) say the extra voltage is across the battery's internal resistance and wires. Physically right, readable, and they match criterion 2 of tarkistus-3. 2.5 A is about 125 times 20 mA, so "yli sata kertaa" holds.
- Sim arrowheads (before/after composite and sim-390 capture): the current arrows are now full-colour and clearly visible at 360, 390 and 1280 px. This is a drawing change only; no teaching effect to object to.
- Sim at 390 px: controls and readout are legible, nothing is clipped, and the operating point and I-U curve read well.
- Path: the prerequisites (Ohm, Kirchhoff, P = UI) are enough. The opening question is answered by the diodi, etuvastus and kenno sections, and the content stays within the slot's goals (components, not materials physics).
- Predictions: both can be refuted. Ennuste 1 is tested by koe-1 (min 3) and ennuste 2 by koe-3 (min 5). Each distractor feedback repairs a misconception and cites model values.
- Variable control: one varied parameter per experiment and the others locked. Koe-5 is optional, so the workload fits one lesson.
- Example is staged one step per stage, with a sanity check including the 220 Ω case. Etsi virhe (R = U/I) targets the common misconception; the transfer task has three hints and real mistake values.
- Figures: the descriptions give the data but not the answers. The kenno and teho figures sit beside the explaining text. The tarkistus-2 figure is needed to answer.
- Finnish: case endings after number+unit are correct (4,5 V:n, 330 Ω:n), and the glossary terms are used consistently.
- Exit ticket tests the core ideas (estosuunta, why P is not I_k * U_t); both answers are sound.
