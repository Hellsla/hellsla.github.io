VERDICT: FAIL
CONTENT-HASH: 86c2ba6195a89f39
## Blocking
- content/fi/FY7/fy7-13/inquiry.json:114, 171, 232 (with assets/sims/fy7/fy7-13/sim.js, adapter and `Raot`) — The experiments neither set nor lock `raot`, which the howto invites the student to change. Tested in Koe 1: with "kaksi rakoa" selected, Alkutila does not restore the grating, the N slider stays hidden, and Kirjaa records a row "300 1/mm | null | null" and reports "Mittaus 1 kirjattu". In Koe 2 (vary λ, by the code) three such rows can be recorded, so the prediction is revealed with no evidence that could refute it. — Add `"raot": "hila"` to every experiment's `initial` and `raot` to `locked` (with its name), and check Alkutila from both slit modes; or have the sim return to the grating and record no null readings.

## Polish
- inquiry.json:104 — The howto names only N, λ, L, and no task uses the slit modes. Add: "Kahden raon ja yhden raon tiloissa voit säätää raon leveyttä $b$ (ja rakojen väliä $d$). Kavenna yhtä rakoa ja seuraa keskialueen leveyttä." The visible lead also speaks only of the hila.
- inquiry.json:204 — "Laske hilayhtälöstä" comes before Teoria introduces the name. Suggested: "Koe 1 näytti, että maksimissa $d\sin\theta_1 = \lambda$ (hilayhtälö). Laske sen avulla, …".
- lesson.md:20/29 — The sentence "keskialue levenee eikä kapene" answers the Pysähdy question that follows. Move that clause into the answer.
- lesson.md:14 — The ring photo does not say what setup made it, while the text around it speaks of slits and stripes. Name the setup in the caption or say that the shape depends on the arrangement.

## Checked
- Learning path from the prerequisites; the opening question is answered under Hila.
- Both predictions are arguable before evidence; in grating mode each experiment locks two parameters and can refute them; option feedback repairs the misconceptions.
- Workload: core is two predictions, two experiments, a conclusion, a measurement and two checks; fits one lesson.
- Figures sit beside their paragraphs and are legible at 390 and 1280 px; the worked example is staged one step per stage.
- Slit modes at 390 px: picture, intensity curve and controls fit and behave sensibly.
- Exit ticket tests the grating constant and coherence.
- Thin films (in the slot's täsmennys) are not here; assumed to be covered by their own chapter per the FY7 scope plan.
- Exercise set not judged (reviewed apart).
