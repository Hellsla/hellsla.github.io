VERDICT: FAIL
CONTENT-HASH: 964dc23168f0ac56

## Blocking
- inquiry.json:437-462 (koe-2) — On a phone, koe-2 is inside the closed box "Lisää tutkittavaa" (only the first task stays in view; 390 px preview: box holds koe-2, voyager-malli, johtopaatos). Ennuste 1, the only prediction shown at once, is revealed only by koe-2. After committing, the student reads "Saat palautteen, kun olet tehnyt mittaukset", with no link; the visible Koe 1 tests Ennuste 2, which starts in a closed box. A student who does the visible work never gets feedback on the first prediction, and the key Voyager investigation looks optional. — Add "core": true to koe-2 so that both experiments stay in view (same change in the Finnish inquiry.json if it also lacks it).

## Polish
- inquiry.json:390 (koe-1) — "täsmälleen ... n = 8,00" is fiddly to hit by dragging on a narrow slider (500 steps). Lisää: "Pieni poikkeama, esimerkiksi 8,01, ei haittaa." Better still, make the slider snap to whole numbers.
- inquiry.json:390 (koe-1) — the table holds AU and seconds but no kilometres, although the three units are compared. Lisää: "Kirjoita myös luku kilometreinä: 10^n km."
- lesson.md:161 — "loppunollat voivat olla merkitseviä tai vain paikanvaraajia" is abstract. Add: "Esimerkiksi luvussa 1200 voi olla kaksi, kolme tai neljä merkitsevää numeroa."
- inquiry.json:470 (voyager-malli) — the table uses 5 November, but koe-2 uses 1 January. Say: "Kokeessa 2 päivä on eri, joten luvut ovat hieman erilaiset."

## Checked
- Learning path: hook, retrieval, predictions, experiments, theory, example; slot goals only.
- Both experiments can refute their predictions (3340 s and 6,68 AU; 19,7 h).
- Wrong-option feedback repairs the misconceptions; no answer shown before commitment.
- Figures sit after their paragraphs and are legible at 390 and 1280 px; example staged in seven steps.
- Simulation: controls and readout unclipped; values labelled as model values; explanations in closed boxes.
- Transfer task has three hints, mistake feedback and a full solution; checks and exit ticket test the core.
- Exercise set not judged. Hash unchanged from start to end.
