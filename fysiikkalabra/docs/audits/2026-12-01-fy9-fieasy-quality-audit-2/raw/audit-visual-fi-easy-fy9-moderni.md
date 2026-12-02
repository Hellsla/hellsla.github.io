VERDICT: FAIL
CONTENT-HASH: 3636de61f06855aa

Audit (not a gate report). Captures were current (stamp = hash). Solutions: the stock sovella and tarkista captures already show the worked solutions open, so those I read. I could NOT see the two graphs in sovella/solutions.md (fy9-moderni-s3-p, s3-fit; 6.1-3 solution): they sit in the exercise-stage solutions, which are closed. Playwright has no browser installed here (chromium missing), so I could not render ?ratkaisut=1. I also did not see the "Luvun tärkeät käsitteet" panel: it is not in any capture (the intro capture ends at Pohjatiedot).

## Blocking
- [Major] content/fi-easy/units/fy9-moderni/inquiry.json:163 (Tutki, "Kolme tuntematonta lähdettä") — the order of work is one run-in paragraph, "Tee näin: 1. Päättele … 2. Määritä … 3. Vertaa … 4. Vastaa …", rendered as plain text (tutki-390-1). NOTES §12 req. 6 asks for instructions that say what to do in order, one action per sentence. Fix: four list items, one action each, and the question as a separate sentence.
- [Major] unit.md:~118–125 and ~150–165, the "Kaavoissa …" paragraphs (selita-390-2…-5) — each is about 110–130 words and holds 8–10 ideas (symbols, conditions, conversions, extra formulas). Fragments: "Vedyllä $E_n = …$. LEDin kynnysjännitteellä $eU_k \approx hf$. Muunnokset: …" have no verb. An S2 reader cannot tell which part is a definition and which an extra. Fix: split into symbol sentences and a short "Hyödyllisiä muunnoksia" list; write whole sentences ("Vedyn energiatasot ovat $E_n = …$").

## Polish
- [Minor] unit.md Säteily ja annos paragraph: "Galaksien etääntymisnopeus on v = H_0 d …" sits inside the radiation paragraph; it belongs under a cosmology heading or beside the Hubble law.
- [Minor] unit.md Ydinajatus: "kvantittunut energia" and "nukleonit" are not explained in-sentence (req. 3); "Elektronien tasojen erot ovat elektronivoltteja" should read "ovat suuruusluokaltaan elektronivoltteja".
- [Minor] sovella solutions (sovella-390-6, tarkista-390-3): the unit $1/\text{s}$ is a stacked \frac{1}{s} in calculations and renders tiny; use $\text{s}^{-1}$. "ln(1 : 0,720)" reads oddly: write $\ln\tfrac{1}{0{,}720}$.
- [Minor] tarkista-390-4 graph E_B/A: the x axis starts at 40 and the y axis at 7,0 (broken-axis mark present, not said in the text); the A axis has no quantity name. Fotonit figure (selita-390-2): the "näkyvä valo 1,7–3,3 eV" and "logaritminen asteikko" labels are very small and grey at 390 px.
- [Minor] inquiry.json:163 "Esimerkkiaineisto." is an unclear label above the answer field; "Kaavat" box mixes named and unnamed rows (hf = W + E_k,max unnamed).

## Checked
top-390, intro-390-1/2, intro-1280, herata-390, selita-390-1…6, tutki-390-1, sovella-390-1/2/6, tarkista-390-3/4; contact sheets 1, 2, 3. Figures seen: hero, kartta, fotonit, puolitus, pallo, binding-energy graphs. Not opened: 1280 captures except intro, teacher view, exercises stage, s3 graphs.

## Scores
illustrations 4 · typography 4 · Finnish 3 · accessibility 4
