VERDICT: FAIL

# Science review: slide deck fy1-6

## Blocking
1. **A, slide 6 (`massa`), figure `same_fall` in `kalvot_figures.py`: the ball positions do not fit free fall.** The lines for 0, 1 and 2 s are at y = 90, 200 and 420, so the drops are 110 and 330 px, ratio 3. From rest the drops are 4,9 m and 19,6 m, ratio 4, as in the chapter's figure and on slide 3. Fix: keep 90 and 420 and move the 1 s line to y = 172,5 (the balls still clear each other: the 5 kg circles have r = 34). The same figure is the poster of slide 10.
2. **B, slide 9 (`kuvaaja`): "Putoavan kappaleen (t, v)-kuvaaja on origon kautta kulkeva suora" lacks its conditions.** It holds only for a body that starts from rest, without air resistance. Slide 11 has a falling body whose line does not pass through the origin, and the simulation in "ilma" draws a curve. The chapter's sentence follows directly from v = gt and its summary says "Levosta lähteneen", but the slide is a note copied on its own. Fix: "Levosta vapaasti putoavan kappaleen (t, v)-kuvaaja on origon kautta kulkeva suora."

## Polish
- Slide 5 (`kiihtyvyys`): g = 9,81 m/s² is given without "Maan pinnalla", although the deck opens on the Moon. Add it.
- Slide 3, figure `free_fall`: the label text says "Nopeusnuolet ovat", but no arrows are drawn, only values. Say "Nopeudet ovat", or draw the arrows to scale.
- Slide 10 (`simulaatio`): both masses start at 1,0 kg, so the first drop compares nothing. Add to the notes: set for example m_A = 1,0 kg and m_B = 5,0 kg. The simulation's balls are equally big, unlike the poster's.
- Slide 2, notes: "kahden kalvon kuluttua" is wrong; the answer is on slide 7, five slides later.
- Slide 15 (`virhekasitys`): the title question has no condition, and in air the heavier of two equally big balls does fall faster. Add "ilman ilmanvastusta" to the question.
- Slide 13: the solution is split into a) and b), but the example has no such parts.
- Slide 1 (layout, seen in the screenshot): the title runs under the picture and "v = g t" is not visible.

## Checked
- Recomputed: v = 9,81; 19,62; 29,43; 39,24 m/s at 1–4 s; drops 4,905; 19,62; 44,145 m; 5,0 + 19,62 = 24,62 → 25 m/s; 9,81 · 1,5 = 14,715 m/s = 52,974 km/h → 15 m/s and 53 km/h; 19,6/2,0 = 9,8 m/s².
- `free_fall` is to scale (9,4 px/m). `vt`: axes, units, points, line and the triangle (1 s to 3 s) are right.
- Definitions, a = Δv/Δt, v = gt with its conditions, the mass and air-resistance statements and the strobe photo text agree with the chapter.
- Slide 10 against sim.js: two balls, vacuum v = gt, air with quadratic drag, masses 0,1–10 kg, 0–4 s; the notes' vacuum and air settings exist. Code and opening view only; the simulation was not run.
- The example is the chapter's worked example, and the questions are its Pysähdy questions. None is a chapter exercise: L2-03 is the same type as slide 11 with other data, and L1-06 uses the chapter's opening hammer and feather situation.
