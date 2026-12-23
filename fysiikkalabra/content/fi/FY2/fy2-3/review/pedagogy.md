VERDICT: PASS
CONTENT-HASH: a5fe2f9f33c6a811

## Blocking
None.

## Polish
- inquiry.json:442: "1,2 kWh 90 min:n aikana" runs two quantities together. Use "Pesukone kuluttaa $90\,\text{min}$ kestävän pesuohjelman aikana energiaa $1{,}2\,\text{kWh}$. Mikä on sen keskiteho? Vastaa watteina."
- inquiry.json:473: the criterion on standby is not asked. Prompt (468) could end "…anna kaksi keinoa vähentää kulutusta, joista toinen koskee pitkään päällä olevaa pientä laitetta."
- exit-ticket.json:4: the consumer has no subject. "…$= 18{,}25\,\text{h}$. Keitin kuluttaa siis $2{,}0\,\text{kW} \cdot 18{,}25\,\text{h}$…"
- lesson.md:255: "Yksi kilowattitunti riittää $80\,\text{W}$:n televisiolle noin $12\,\text{h}$:ksi."
- inquiry.json:457: mistake value 13.2 should be 13.3 (1200 : 90); it matches now only through the 2 % tolerance.

## Checked
- Read in full (fi): lesson.md (prose in the audit packet, verified byte-identical to disk outside SVGs; SVG texts from disk), inquiry.json and exit-ticket.json (packet copy verified byte-identical), meta.json (disk), packet-pedagogy.md (--audit, full).
- Whole built fi page at 390 and 1280 px (screenshots, closed state); figures, staged example step 1. Outside the lesson: phone self-rating chips show no names before a choice (shared CSS).
- Touch at 390 px: drags landed on 300, 1440, 900 min; arrow key 901; three measurements recorded.
- Reran test_inquiry.py (114 passed) and test_sims.py (pass).
- Prediction precedes evidence; Experiment 1 can refute it; one variable; lesson numbers spot-checked.
- Not checked: exercise set, figures.py, sim physics code, opened solutions/feedback visually, other widths, answers scripts.
