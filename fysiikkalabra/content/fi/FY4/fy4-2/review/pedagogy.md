VERDICT: PASS
CONTENT-HASH: a93411d4035748e5

## Blocking

## Polish
- inquiry.json exp-3 question.prompt — "Piirrä kuvaajasta lukemillasi pisteillä tangentin kulmakerroin" is clumsy Finnish, and the points are given in the prompt, so the student does not read them off. Fix: "Laske annetuilla pisteillä tangentin kulmakerroin ja vastaa, mikä on kärryn hetkellinen nopeus tällä hetkellä."
- inquiry.json simulaatio.howto — "sininen katkoviiva" is the tangent. At 360 px in the before/after picture the tangent looks nearly solid. Check that the dash is visible at that width, or say "sininen viiva".
- lesson.md "Kolmas virhe": the misconception text is correct but long (about 110 words). It is closed by default, so this is only a note.

## Checked
- Read the whole packet: course goals and slot, lesson.md with the stage example, inquiry.json (hook, retrieval, both predictions, sim text, experiments 1–3, conclusion, interpret task, reflection, Etsi virhe, transfer task, three checks), exit-ticket.json, sim-spec.md, the capture list and the judging questions. The figure bodies are omitted in the packet, so I did not judge them.
- Compared fy4-2-ennen-jalkeen.png and fy4-2-koko-360.png (the 390 and 1280 px states are in the first). The change is only in the drawing: a richer scene (sky, hills, road), a clearer car, and the current-point marker with a halo on both graphs. Texts, controls and tasks are unchanged.
- The sim still teaches what the inquiry needs. The pale strobe cars, the blue v arrow and the orange a arrow stay distinct and are not colour-only (labelled with LaTeX $\overline{v}$ and $\overline{a}$). The tangent, the shaded area, and the darker negative area (v<0, exp-2) remain visible in all states.
- Experiments can still refute their predictions. Exp-1 gives 1,0, 3,0 and 5,0 m, exp-2 gives v = 2, 0, −2 m/s with a = −2 m/s² constant, and exp-3 gives a tangent slope of 6 m/s. The exp-3 prompt endpoints (1,8 s; 1,8 m) and (4,2 s; 16,2 m) are consistent with x = t² at t = 3 s.
- Predictions: each wrong option carries feedback that repairs its misconception, and no answer is given before commitment (tested). The workload is one lesson: three experiments, one interpret task and one transfer task.
- Phone: at 360 px the readout and sliders are legible and nothing is clipped; the readout shows only labels and values. The decorative circle clipped in the top-right corner of the canvas is the same before and after, and it is not content.
- Finnish and terms (kiihtyvyys, hetkellinen nopeus, tasaisesti kiihtyvä liike) match the glossary. I found no wrong term.
- Not opened: the captured lesson pages, because the change is limited to the simulation drawing. The exercise set is reviewed apart.
