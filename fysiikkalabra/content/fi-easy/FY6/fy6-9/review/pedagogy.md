VERDICT: PASS
CONTENT-HASH: 2594c60d5ab9214c

## Blocking
(none)

## Polish
- inquiry.json ennuste-1 — the student has no basis to choose between "lähdejännite kasvaa" and "sisäinen resistanssi kasvaa" before the experiment: the hook and prior do not say that E changes with charge, and koe-1 does not measure R_s. Add a line to the koe-1 intro or to the option-4 feedback that the sim readout shows R_s constant, or add R_s to the table, so the experiment visibly refutes option 4.
- inquiry.json hook — the question already says "akkuun menevä virta pienenee", which gives away half the phenomenon. Fix: "Mikä latauksen aikana muuttuu, kun laturi pysyy samana ja viimeiset prosentit silti kestävät pitkään?"
- lesson.md "## Kaava" — the section carries capacity, energy, the charging circuit, the potential graph and efficiency. It is dense for one lesson (about 5 figures). Split it with a short subheading ("Latauksen energia" is already there); the sentence "Hyötysuhde on enintään 100 %. Todellisissa laitteissa …" can be cut to one sentence.
- lesson.md kaavat fence — the name "sähkökentän tekemä työ :: W = U Q" is MAFY's, but here W is the energy stored in a battery. Add one sentence saying that the same relation is called the work done by the electric field, so a student does not look for it.
- inquiry.json siirto — the 10 000 mAh and 3,7 V power bank case is almost the same as the one in "Yleinen virhekäsitys". The task is not a real transfer, because the student has seen the comparison. Change the numbers (or the device) in the task.

## Checked
- Path: the opening question about slow final percentages is answered by the model (E rises, so the current falls) and by the real charge control. The slot goals (Ah, Wh, charging circuit) are covered and nothing is added beyond them.
- Predictions 1 and 2 can be refuted. koe-1 locks U_lat, R and the start level and varies t, with min 3. koe-2 locks t, R and the start level and varies U_lat, with min 2. The distractor feedback repairs the misconceptions (a constant current, a growing R_s, "no current", "charges anyway").
- Verified the numbers: the example (2,0 A, 3,90 V, 16,8 A), 4,17 V and 0,66 A after 1,5 h, 84 % efficiency, 1,68 for the transfer, and the error-spotting item (4,0 A).
- The example has seven stages, one step each, symbolic first. The error-spotting item has misconception-based options and the exit ticket tests capacity and the battery/cell difference.
- Figures (captures 2, 5 and the sim at 390 px): legible, colour paired with symbols and arrows, descriptions give the data without the answer. The potential graph matches the text. The sim at 390 px is readable and its text sits behind the named boxes.
- The model-versus-reality limits are named where they apply (the sim's model text and theory), and the numbers are called model values.
- Workload: optional tasks (retrieval, koe-3, reflection, tarkistus-3) are marked, so the core path is about one lesson. Finnish and terms (akku, paristo, latauspiiri, akun kapasiteetti) are consistent with the glossary.
- Not opened: the 1280 px captures and the exercises; the exercises are reviewed separately.
