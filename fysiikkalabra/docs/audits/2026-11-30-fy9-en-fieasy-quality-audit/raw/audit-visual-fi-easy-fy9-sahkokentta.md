VERDICT: FAIL
CONTENT-HASH: d9905d1974ec269d

## Blocking
- [Major] unit.md `## Ydinajatus` (capture stage-selita-390-1/contact-1 #12) — "Kondensaattori varastoi energiaa levyjensä väliseen kenttään. Puolijohdekomponentit ja sähköturvallisuus liittyvät samoihin suureisiin: jännitteeseen, virtaan ja kenttään, jonka eriste kestää." Kondensaattori, potentiaalienergia, puolijohdekomponentti and eriste are not explained at first appearance, and the last sentence is abstract. Why it matters: NOTES §12 (difficult words explained the first time) fails in the chapter's opening paragraph. Fix: short sentences with a gloss each ("Kondensaattori on komponentti, joka varastoi sähköenergiaa kahden metallilevyn väliin"; "Eriste on aine, joka ei johda sähköä"), and drop or move "Puolijohdekomponentit…" to the section where diodes are met.
- [Major] unit.md `## Yleisiä virheitä` — bold lead-ins are fragments that do not state the mistake: "**Energia $QU$.**", "**Etäisyys ilman neliötä.**", "**Eriste irrotetussa kondensaattorissa.**", "**Etuvastus ilman LEDin jännitettä.**". Why it matters: an S2 reader cannot tell what the error is until reading the next sentence, and may take "Energia $QU$." as a rule. Fix: complete sentences marked as errors, e.g. "**Virhe: kondensaattorin energia on $QU$.** Oikein on $\tfrac12 QU$. …".

## Polish
- [Minor] `### Varaus, voima ja kenttä` "missä …" paragraph (selita-390-3): 14 symbols and 6 conditions in one 110-word block; for S2 a short list of symbols plus a separate "Muista" sentence on validity would read better.
- [Minor] Tutki graph (tutki-390-1): axis tick labels render at about 11 px on a phone; the potential line has no "esimerkkiaineisto" label, unlike the Liike unit's graph. Enlarge tick type or add the label.
- [Minor] Etuvastus circuit (selita-390-7): "LED", "$U_\text{D}$" and "+" are small (≈12 px at 390); the source $U$ has no voltage arrow although $U_\text{D}$ has one. Add one for consistency.
- [Minor] Hint 2 of the Tutki task (tutki-390-1): "Sano ensin sanoin, mikä energia säilyy. Sano myös, miksi energiaksi potentiaalienergian väheneminen muuttuu." is awkward. Fix: "Kerro ensin sanoin, mikä energia säilyy. Kerro sitten, miksi potentiaalienergian väheneminen muuttuu liike-energiaksi."
- [Minor] Pohdinta uses "$3\,\text{mm}$:n kipinä" while the Pysähdy task uses $2\,\text{mm}$ without saying it is a new example; fine, but one sentence ("Kokeillaan toista välimatkaa") would help.

## Checked
- contact-1; top via contact, selita-390-2, -3, -7; tutki-390-1; tarkista-1280-1.
- Figures: hero (contact), kartta (contact + selita-390-2), kipina (clear, field arrows toward finger, positive plate, spark; legible), levyt (force red, field green, protoni/elektroni forces correct direction; labels legible), etuvastus (current arrows consistent, purple I; small labels).
- Not individually opened: sovella and teacher captures, 1280 parts.

## Scores
illustrations 4 · typography 4 · Finnish 3 · accessibility 4
