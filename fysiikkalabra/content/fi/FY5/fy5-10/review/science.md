VERDICT: PASS
CONTENT-HASH: 33623055da4607ed

## Blocking

## Polish
- lesson.md:48 — the alt text of figure `birth` says "Rintaman takana naru on levossa", but the sim box and sim-spec say "rintaman edellä väliaine on levossa". Read from the source, "takana" means the part the wave has already passed. — Write "Rintaman edellä naru on vielä levossa".
- inquiry.json:334 (virhe) — the student's "Koska taajuus on 2,0 Hz" comes from nowhere in the prompt. The feedback of one distractor says it is 1/0,50 s. — Either give the frequency in the prompt or have the student write "taajuus on $\tfrac{1}{0{,}50} = 2{,}0\,\text{Hz}$". Optional; the item works as it is.

## Checked
- One isolated script recomputed every number of the lesson and inquiry: kertaus 2,0 Hz; ennuste-2 λ 2,0→1,0 m; example v = s/t = 2,4 m/s, λ = s/(ft) = 0,80 m; siirto 4,0 s, mistakes 25 and 9; tarkistus-2 2,7 m/s, mistakes 1,35, 0,833 and 5,4; tarkistus-1 1,5→0,75 m; exit ticket λ/3. All agree with lesson-answers.py.
- sim.js implements the stated model, y = A sin(2πf(t − x/v)) behind the front and 0 ahead of it. The pulse lasts T/2 (length λ/2). v depends only on tension (2,0 or 1,0 m/s). The λ marker sits on crests (x = vt − λ(¼+k)) or on compressions (largest −ds/dx).
- The spring's coils are drawn at the ruler's scale. The largest strain is 0,79 at 2,5 Hz and low tension, so no coils cross. Compressions are shaded where −ds/dx > 0, which is the correct sign.
- I ran the preview in Playwright with koe-1 settings. Transverse: dyMax 5,0, dxMax 0, xFront 7,6 m. Longitudinal: dyMax 0, dxMax 5,0. Low tension gives v 1,0 and λ 1,0, and the restart resets the maxima. koe-2 and koe-3 lock the right parameters, and simState provides lambda, v and f.
- Sampling: the frame-sampled peak stays at least 4,97 cm even at the fast speed, so the 5,0 cm in the feedback holds.
- Figures: in `birth` the front is at λ/4 per T/4 and the source moves up first. In `graphs` λ = 1,0 m, T = 0,50 s, A = 4 cm, matching the pixel coordinates. `valokuva` has crests at 0,5, 2,0 and 3,5 m. The four option figures match their options.
- Physics statements are properly qualified: energy but not matter in the ideal model (Stokes drift and thermal motion mentioned), v independent of frequency and small amplitude in an ideal string, dispersion and tsunami given as exceptions, f conserved across a boundary.
- Exactly one correct option in each choice item, and every distractor's feedback names the actual error.
- The koe-1/2/3 conclusion model answer, the criteria and the exit ticket agree with the theory and the summary. Model values are labelled as model values.
- Scope matches the slot's täsmennys (transverse and longitudinal waves, v = fλ, no light). Reflection is only pointed to the next chapter.
