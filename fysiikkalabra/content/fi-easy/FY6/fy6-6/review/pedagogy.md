VERDICT: PASS
CONTENT-HASH: b66689648294bf3f

## Blocking
(none)

## Polish
- lesson.md "Joulen laki" — "verrannollinen resistanssiin ja virran neliöön" is not explained in plain words on first use — fix: "… teho on verrannollinen resistanssiin ja virran neliöön. Siis: kaksinkertainen resistanssi antaa kaksinkertaisen tehon, ja kaksinkertainen virta nelinkertaisen."
- inquiry.json `koe-2` — on a phone it and `johtopaatos` sit in the closed box "Lisää tutkittavaa" (capture stage-tutki-390-2), although `ennuste-2` is revealed only by `koe-2` — fix: `"core": true`.
- inquiry.json `koe-1` intro — at speed "normaali" the glasses differ by only 0,6 °C after 61 s (contact-1, #4) — fix: "Valitse nopeus nopea, käynnistä kello ja katso, kumpi lasi lämpenee nopeammin."
- lesson.md "Yleinen virhekäsitys" — "Toiset ajattelevat päinvastoin, että pienempi resistanssi lämpenee" mixes resistance and resistor — fix: "… että pienemmän resistanssin vastus lämpenee aina enemmän, koska sen läpi kulkee suurempi virta."
- lesson.md `### Vastuksen lämpeneminen tasaantuu` — at 1280 px the photo leaves a blank gap between heading and paragraph (theory-1280-2) — fix in the shared float layout or move the photo earlier.

## Checked
- Packet read in full: path, slot goals, predictions with per-option feedback, experiments varying only R2, worked example in 7 stages, checks, exit ticket.
- Selkeä suomi: short sentences; sisäenergia and nimellisjännite explained; meta.json has 3 key concepts.
- Captures opened (fi-easy): contact-1 to 3, lab-1280, theory-1280-2; figures legible, nothing clipped in them.
- Not checked: the packet says check_lesson.py had not been run; I did not run it, drive the simulation, or open the other 1280 px captures (tarkista, ennusta, theory-1, -3).
- Exercise set not reviewed.
