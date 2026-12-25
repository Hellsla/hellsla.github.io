VERDICT: FAIL
CONTENT-HASH: 51594afdb1f286d0

## Blocking
- inquiry.json:20 (`hook.question`) — "Mikä muuttuu latauksen aikana niin, että akkuun menevä virta pienenee, vaikka laturi pysyy samana?" tells that the current decreases before `ennuste-1` asks "Miten virta muuttuu, kun lataus jatkuu?"; the options "pysyy" and "kasvaa" are ruled out in advance — fix: "Mikä muuttuu latauksen aikana niin, että lataus hidastuu lopussa, vaikka laturi pysyy samana?"

## Polish
- lesson.md:92 "Miksi lataus hidastuu lopussa" — "Latauksen alussa virta voidaan pitää likimain vakiona." is ungrammatical — fix: "Latauksen alussa virta voi olla likimain vakio."
- lesson.md "Energia latauksessa" — "Todellisissa laitteissa se jää usein alle 100 %, koska osa otetusta energiasta ei päädy hyötykäyttöön. Latauksessa näin käy aina" confuses "usein" and "aina" — fix: "Latauksessa hyötysuhde on aina alle 100 %, koska virta lämmittää resistansseja R ja Rs."
- inquiry.json `koe-2` — on a phone it sits in the closed box "Lisää tutkittavaa" (contact-2, #16), although `ennuste-2` is revealed only by it — fix: `"core": true`.

## Checked
- Packet read in full (two reads): path, slot goals, predictions with per-option feedback, experiments, explain tasks, worked example (7 stages), checks, exit ticket.
- Selkeä suomi: short sentences; lähdejännite, napajännite and yläraja explained; meta.json has 4 key concepts.
- Captures opened (fi-easy): contact-1 and -2, lab-1280-1, theory-1280-1; figures legible.
- Not checked: the packet says check_lesson.py had not been run; I did not run it or drive the simulation; contact-3 and the other 1280 px captures were not opened; exercise set not reviewed.
