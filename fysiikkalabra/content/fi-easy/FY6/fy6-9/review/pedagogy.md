VERDICT: PASS
CONTENT-HASH: 8bb8813963e0bdbe

## Blocking
None.

## Polish
- lesson.md "Miksi lataus hidastuu lopussa": "Latauksen alussa virta voidaan pitää likimain vakiona." — "Latauksen alussa virtaa voidaan pitää likimain vakiona."
- lesson.md "Energia latauksessa": "Todellisissa laitteissa se jää usein alle $100\,\%$, koska osa otetusta energiasta ei päädy hyötykäyttöön. Latauksessa näin käy aina" mixes "usein" and "aina" — "Latauksessa hyötysuhde on aina alle $100\,\%$, koska virta lämmittää resistansseja $R$ ja $R_\text{s}$."
- inquiry.json `learn`: "laskemaan akun varauksen ja energian akun kapasiteetista" is circular for this reader, since the capacity is the charge — "laskemaan akun varauksen (kapasiteetin) ja energian".
- simulation graph (lab-1280-1): the faint curve shows the whole falling current at $t=0$, so Koe 1's outcome is visible before any reading — draw it only up to the present instant (the prediction comes earlier, so not blocking).

## Checked
- Packet read in full: path, slot goals, predictions with option feedback, experiments, explain tasks, 7-stage example, checks, exit ticket.
- Previous Blocking fixed: the hook no longer says the current falls; koe-2 is now a core task.
- Selkeä suomi: short sentences; lähdejännite, napajännite and yläraja are explained.
- Captures opened (fi-easy): contact-1, -2, -4 and lab-1280-1; figures legible, no clipping seen in them.
- Not checked: the packet says check_lesson.py had not been run; I did not run it or drive the simulation; contact-3, tarkista and exercise captures not opened; exercise set not reviewed.
