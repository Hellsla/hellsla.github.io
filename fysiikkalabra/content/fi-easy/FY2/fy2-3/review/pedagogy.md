VERDICT: PASS
CONTENT-HASH: f6d1402fe3e5ea86

## Blocking
None.

## Polish
- lesson.md:196: "valmiustila" is only explained implicitly. Add first: "Silloin laite on valmiustilassa: se näyttää sammutetulta, mutta käyttää vähän sähköä."
- lesson.md:184: hard sentence "Ne on pyöristetty … tyyppiarvoista." Use "Valmistajat ilmoittavat, mikä teho laitteilla yleensä on. Luvut on pyöristetty." Explain "arvokilpi (laitteessa oleva merkintä, jossa teho lukee)".
- lesson.md:255: "Yhdellä kilowattitunnilla $80\,\text{W}$:n televisio on päällä noin $12\,\text{h}$."
- inquiry.json:468: "koskea" can read as "touch". Use "Toisen keinon pitää liittyä pieneen laitteeseen, joka on päällä pitkään."
- inquiry.json:457: mistake value 13.2 should be 13.3 (1200 : 90).

## Checked
- Delta (B 936), re-read now (fi-easy): the whole explain task tarkistus-3 (prompt, criteria, model). The new requirement matches the standby criterion and the standby examples in the model.
- Carried over from the earlier full review, not redone now:
  - Read in full (fi-easy): lesson.md (prose in the audit packet, verified byte-identical to disk outside SVGs; SVG texts from disk), inquiry.json and exit-ticket.json (packet copy verified byte-identical), meta.json (disk), packet-pedagogy.md (--audit, full).
  - Whole built fi-easy page at 390 and 1280 px (screenshots, closed state); figures, staged example step 1. Outside the lesson: phone self-rating chips show no names before a choice (shared CSS).
  - Touch at 390 px: drags landed on 300, 1440, 900 min; arrow key 901; three measurements recorded.
  - Reran test_inquiry.py (114 passed) and test_sims.py (pass).
  - Prediction precedes evidence; Experiment 1 can refute it; one variable; lesson numbers spot-checked.
  - Three key_concepts present.
  - Not checked: exercise set, figures.py, sim physics code, opened solutions/feedback visually, other widths, answers scripts.
