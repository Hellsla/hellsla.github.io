VERDICT: PASS (quality audit, not a gate review; no Critical, 2 Major, 4 Minor)
CONTENT-HASH: 61fb826064c6ce4b

Scope: investigation.json, investigation.md, teacher.md; captures contact-1 and fig-3/fig-4 at 390 px, plus the alt texts of all four figures. Standard dims 2, 3, 5, 6, 10. No figure redraw proposals (FY10 limit). Nothing edited.

## Critical
None. A 16-19-year-old with FY1/FY4 can follow the path Ennusta, Teoria, Suunnittele, Mittaa, Käsittele, Epävarmuus, Johtopäätökset, Raportoi. The figures' alt texts give the same information without the answer, the model graphs sit inside the OO support box (lines 74-149), and so the I-mode student does not see them before working them out.

## Major
1. **"Last value of s" overstates the distance (investigation.md l. 48, 98, 191).** l. 48 tells students to record several seconds of rest after the stop. l. 98 says "Matkasarakkeen viimeinen arvo on hissin kulkema matka". l. 191 uses the whole `t_loppu` for the error. A residual velocity then keeps adding "distance" during the final rest, and the student's result is inflated by the extra seconds they were told to record. Nothing says to read s at the moment the lift stops (end of the deceleration bump). Evidence: the text itself, and fig 4 (the dashed s curve keeps rising after the motion). Fix (text only): in l. 98 say that s is read at the stopping instant, and in l. 191 say which `t_loppu` is meant (to the stop, or to the end of the data) and use it consistently. The science reviewer should confirm.
2. **No way to check the spreadsheet or to practise without a lift (l. 74-98, teacher.md).** A first-time user of `integral("a","t")` and of the strip sums gets no tiny worked dataset (5 rows with the answers), so they cannot tell whether a wrong column is a formula error or a measurement error. Where lift permission is missing, or a measurement is ruined by tilt, there is no fallback dataset. Fix: add a 5-6 row practice data table under the OO support, with expected v and s, or a link to teacher-supplied data in teacher.md. Concrete numbers help, so no figure is needed.

## Minor
1. l. 38: "kun hissin kiihtyvyys muuttuu, lukema muuttuu" is loose. The reading follows the acceleration, not its change; a student could read it as "only a change in acceleration shows". Suggest "kun hissi kiihtyy, lukema poikkeaa levossa mitatusta".
2. Ennusta Q2 (l. 26) is answered about ten lines later in Teoria (l. 38, "Levossakaan ... ei nolla"). The prediction is only paper-committed; acceptable for an investigation, but moving the sensor paragraph after Suunnittele or ending Ennusta with an explicit "älä lue vielä" would protect it.
3. l. 59 (measurement hints) is one paragraph of about 130 words with several separate actions (axis test, unit test, tilt, stance). It is the box a student reads in the lift on a phone. Split into a short list (the 120-word rule, readability).
4. I-mode gets none of the pitfalls that teacher.md names (g-unit, axis sign, tilt). It is deliberate by design, but the Ennusta/Johtopäätökset questions do not prompt them either; one question in Epävarmuus ("mikä voi olla pielessä, jos nopeus ei palaa nollaan?") would act as a nudge without disclosing anything.

## What works
Open question with its own prediction, including prediction 3 (error growth); the uncertainty stage is explicitly tied to the systematic/random distinction and "päällekkäiset välit eivät todista samaksi" (l. 218); safety is concrete; Laajennus really tests the constant-error assumption (l. 216, 221). Figure 4 separates the curves by line style and legend as well as colour. At 390 px the table and the formulas wrap (contact sheet #9-#11), with no clipping visible. The page is 14 screens long but staged by headings, plausible for a multi-session investigation.

## Scores
- Dim 2 Conceptual clarity: 4 (Major 1 blurs one key step)
- Dim 3 Pedagogical effectiveness: 4
- Dim 5 YO/exam readiness: 3 (uncertainty and graph-area reasoning are practised; no short exam-style item, which is not this item's job)
- Dim 6 Experimental reasoning and data analysis: 4 (5 once the stopping-time ambiguity and practice data are fixed)
- Dim 10 Accessibility and phone use: 4 (hint paragraph, Minor 3)
