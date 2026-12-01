VERDICT: FAIL
CONTENT-HASH: 0f4b3b36503527e7

Audit (full) of fy2-4 Hyötysuhde, lesson, inquiry, exit ticket. Read from the packet with the 390 px simulation capture.

## Critical
None.

## Major
1. **ennuste-2 / koe-2 cannot refute the prediction.** The sim fixes η per device (its `model`: "Kullakin laitteella on mallissa vakio hyötysuhde"), so the table must show a constant ratio whatever the student predicted. The inquiry says so itself in feedback: "simulaation malli olettaa hyötysuhteen vakioksi, joten se vain toistaa oletuksen". "Hyötysuhde pienenee, koska lamppu kuumenee" is then unrefutable by the evidence. The only required prediction in the core path (ennuste-1 and koe-1 are `optional`) therefore has no evidence behind it. Fix: make the required prediction one the model can test, e.g. the useful share of a device read from the Sankey (an ennuste on "kuinka suuri osa hehkulampun sähköstä muuttuu valoksi") and keep the time-independence as a derivation (it already is one in the Kaava section), or give real noisy measurement data (as in exercise L2-06).

## Minor
1. **koe-1 varies the wrong variable.** The prediction is the value of η; the experiment holds P_o fixed and varies t, which cannot change η. The question asks the loss share (75 %) while the prediction asked the useful share, and the prompt hands the step over ("Hyötysuhde saadaan tästä, kun muistat ...").
2. **Pysähdy and check-patteri overlap.** The pysähdy "Sähkölämmittimen tarkoitus on lämmittää huonetta. Onko sen tuottama lämpö hyötyä vai häviötä?" gives the idea that check 2 (patteri, η) tests.
3. **Table values have no named source** ("tyypillisiä pyöristettyjä arvoja"); FY2 scope asks real values with a source (Motiva or similar). The glossary entry for hyötysuhde includes "lämpövoimakoneella η = W/Q₁", out of FY2 scope (FY3 does heat engines), if shown to students.
4. **Exit ticket question 3** reuses the lesson's own "100 W / 60 W hehkulamppu" example from "Yleinen virhekäsitys"; it tests recall, not transfer. Use another pair (two motors).
5. **Workload.** Two predictions, sim, two experiments, explain, reflect, example, error item, transfer, 23 exercises, four checks and a three-question exit ticket; keep the optional flags, and drop `koe-1` if the prediction is reshaped.

## Checked (evidence)
- Path and scope: slot goal η = E_a/E_o = P_a/P_o met; no chain of efficiencies; time cancels derived step by step; E_o = E_a + E_h tied to energy conservation.
- Worked example has seven stages, symbols first, with a check; paragraphs under 120 words (longest 97).
- Misconceptions met: "häviö = energia katoaa", "suuri teho = hyvä hyötysuhde", "lämpö on aina häviö" (check-patteri, with a distractor from each).
- Etsi virhe feedback names the error (330 %), repairs it and tests a plausible second slip (including heat).
- Recomputed: 360 kJ / 324 kJ / 36 kJ; 250 W; 80 %; 54 W.
- Phone: sim capture at 390 px readable, controls complete.

## Scores (1-5)
2 Conceptual clarity: 4
3 Pedagogical effectiveness: 2 (the required prediction's evidence cannot refute it; transfer, checks and feedback are strong)
4 Exercise quality: 4 (see exercise audit)
5 YO readiness: 4
6 Experimental reasoning and data: 3 (sim values computed from the given η; data only in exercises)
10 Phone use of tasks: 4
