VERDICT: FAIL
CONTENT-HASH: see `python3 scripts/practice.py hash fy9-magnetismi-valo` (not run: round 1, scope s10–s16 only)

## Blocking
1. s13 solutions.md "Hyväksytään myös", d-part: "tulos $0{,}20\,\text{T}$, kun $k = 0{,}91\,\text{g/A}$ pyöristetään ensin" is wrong. $0{,}91\cdot10^{-3}\cdot9{,}81/0{,}046 = 0{,}194\,\text{T}$, which is $0{,}19\,\text{T}$. A marker would accept a false value. Fix it in fi, fi-easy and en (the same row is in all three). Delete the row or write "$0{,}19\,\text{T}$".

## Polish
- s11 c: the rubric says $8{,}0\,\mu\text{Wb}$ (k = 0,40), the solution says $8{,}1\,\mu\text{Wb}$ (k = 0,403) and the answer field has 8,06. Make them agree, for example "$8{,}0$–$8{,}1\,\mu\text{Wb}$ depending on rounding of $k$".
- s11 d gives away the finding ("suhde pienenee hieman"). The student cannot discover it. Better: "Tutki suhteita $U_i/v_i$. Mitä huomaat?" The data's scatter is real: the ratios 0,42, 0,41, 0,42, 0,41, 0,40, 0,39 are not monotone, so the "systematic" claim fits as a trend.
- s11 and s13 carry the `graph` tag (graph_read) but nobody draws or reads a graph. Add "piirrä kuvaaja" to one part, or change the tag.
- s12 text is one paragraph of about 150 words (the limit is 120). Split it, e.g. the selector, the second field and the constants. The selector condition ("yhtä suurina ja vastakkaissuuntaisina") is already given in the situation, so a is less independent. d hint 1 is ungrammatical: "Mitä radan säde riippuu" should be "Mistä radan säde riippuu massan lisäksi?". The task text does not name $B_1$ and $B_2$ but the hints and solutions do.
- s13 c hint 2 names only the thumb and the index finger. The solution also needs the middle finger (force). Say so.
- s14: the text says "oskilloskoopin kuvasta" but there is no figure. Say "Oskilloskoopista luetaan" or add the screen figure. The solution says "taajuudessa kaksi merkitsevää numeroa" while it gives $125\,\text{Hz}$ (three digits), so write $1{,}3\cdot10^{2}$ or fix the sentence. The wording of d, "sen jälkeen, kun jännite on nousussa nollan kohdalla", is clumsy: "kun jännite ohittaa nollan nousten".
- s15 a hint 1 is garbled ("Mikä suure on muuntajassa kierrosten suhteen mukainen?"): "Minkä suureen suhde on sama kuin kierrosten suhde?". d "Osoita" is an identity check and easy.
- s16 d hint 2 says "Mikä kuvassa vaihtuu", but there is no figure: "Mikä muuttuu". The d `experiment` criterion (one point for "voi testata mittaamalla") is cheap. Ask for what to measure and the expected sign of the difference instead.
- en: the subscripts $P_\text{mek}$, $P_\text{sähkö}$ and $P_\text{anto}$ stay in Finnish (s10, s15). Fi-easy: "sovitus", "origon kautta" and "sinimuotoinen" are not explained for S2 learners.

## Checked
- Read the s10–s16 tasks, solutions, hints and rubric in fi, fi-easy (full) and en (skim). Recomputed every key number. All are correct apart from the one item under Blocking: s10 0,16 V / 0,32 A / 32 mN / 51 mW and clockwise; s11 Σ = 9,49 and 23,54 give k = 0,403 and 1,8 V; s12 45 kV/m, 150 km/s, 62 mm and 12,4 mm; s13 k = 0,914 and B = 0,179 T, and the direction in c is correct; s14 12 W and 24 W, 191 V; s15 100 turns and η = 83,6 %; s16 0,452 s and 17 mW.
- Wording: the situation comes first and the questions are in the parts. Each part has 2 hints (the first a question, the second the formula). The solutions follow the 7-step form, and the word answers are justified. "Yleisiä virheitä" are real, typical slips (a missing conversion, a free intercept, a calculator mode, hyötysuhde as a ratio of currents, "lämmöksi").
- The data tasks are credible. s11 (6 points, a trend that falls at high speed, extrapolation to 1 m) and s13 (ratios 0,90–0,92 g/A, a length-of-field uncertainty) have small, believable scatter, and the extrapolation and error-source questions are good exam practice.
- Spread: s14 and s15 are the easy and medium tasks (mostly textbook, with low transfer). s10, s12 and s16 are medium. s11 (20 p) and s13 are the hardest. This is acceptable. Overlap: s10 d and s16 c both treat Lenz and the energy conversion; they are still different situations.
- S2 versions are clearer: shorter sentences, and "isotoopit", "vastajännite" and "ekstrapolaatio" explained. They match the Finnish numbers, including the s11 8,0 versus 8,1 mismatch.
