VERDICT: PASS
CONTENT-HASH: e58b44db72323e98

## Blocking

## Polish
- `inquiry.json` (tarkistus-3, fourth criterion) — "Luen kokeen 1 taulukosta…" scores where the value came from, not the answer; a correct 12,5 % reached otherwise would fail it. — "Kerron, että $60^\circ$:n kulmalla läpi pääsee $12{,}5\,\%$ (kokeen 1 taulukko)."
- `lesson.md` (second pysahdy) and `inquiry.json` (esimerkki-lasit) — Both ask the tilted-head glare question, so Esimerkki 1 is mostly recall. — Change the pysahdy situation, e.g. to glare from a vertical window.
- `inquiry.json` (koe-2) — The three-film experiment is folded although `contribution` calls it core. — Correct `contribution` or bring it onto the visible path.
- `inquiry.json` (koe-1 `locked`) — The unused "P₂ (pois)" slider stays active. — Add `theta2` to `locked`.
- `lesson.md` (Polarisaattori, Näytöt ja 3D-elokuvat) — Paragraphs exceed about 120 words. — Split; in the latter at "3D-elokuvassa".
- `lesson.md` (Yleinen virhekäsitys) — "Siksi kulmalla ei ole merkitystä ensimmäisessä polarisaattorissa." repeats the preceding sentences. — Delete it.

## Checked
- Delta 31e413f714.
- Blocking 1 fixed: koe-1 (analyser angle) is the first investigation, so it stays in view with the core Johtopäätös that uses its table (`tutki_split`; inquiry tests pass). ennuste-kierto is the first prediction; koe-kalvo, folded, reveals ennuste-yksi; numbering and cross-references agree.
- Blocking 2 fixed: tarkistus-3 needs no Malus's law; 60° is a required row of the core koe-1 table.
- The new first prediction discloses nothing about the one-film prediction (graphs are relative to I₁).
- malus-koe and pohdi follow the new order.
- Ennusta captures predate the commit; order was judged from the JSON.
