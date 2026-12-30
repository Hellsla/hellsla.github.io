# Science review: 13 draft theory figures (FY1, FY2, FY3)

Date 2026-12-23. Permission: `docs/hyvaksynnat.md` row 723. Drafts only, so no VERDICT/CONTENT-HASH lines: this is not a lesson review.
Severity: **Blocking A** = physics error, **Blocking B** = true only under a condition not stated, **Polish** = optional.
Line numbers refer to the lesson files as they are today.

| Figure | Verdict | Blocking |
|---|---|---|
| FY1 km2 | PASS | – |
| FY1 magnitude | PASS | – |
| FY1 three-lines | PASS | – |
| FY2 wind | FIX | reveals the worked example's answer; invented data not marked in the picture |
| FY2 lines | FIX | conductor thickness varies together with the current |
| FY2 week | PASS | – |
| FY2 kwh | FIX (lead sentence only) | lead sentence states a special case as a rule |
| FY2 co2 | PASS | – (source line needed) |
| FY3 saturation | PASS | – |
| FY3 cycle | FIX | heating shown only in step 4, cooling only in step 2 |
| FY3 states | FIX | ice lies under water; the lower limits do not always exist |
| FY3 manometer | PASS | – |
| FY3 balance | FIX | sunlight starts inside the atmosphere |

## FY1

**km2: PASS.** 1000 · 1000 = 10⁶; the alt text and the lead sentence are true; the dots and the alt text show it is schematic.

**magnitude: PASS.** Recomputed: the midpoint is √10 = 3,16 ≈ 3,2; log₁₀ 8,8 = 0,944, and the ticks and the point are on the logarithmic scale. Agrees with the rule in `lesson.md` and does not show the answer of the following Pysähdy (4,2 · 10⁵).
- Polish: the tick labels 2, 3, 4, 5, 7 stand between 10³ and 10⁴ without a unit of scale. Add "· 10³" once beside them, or say in the lead sentence that they are coefficients.

**three-lines: PASS.** Recomputed: least-squares slope 0,510 m/s, intercept 0,273 m; steep line 2,90/5,0 = 0,58 m/s; shallow line 2,10/5,0 = 0,42 m/s. Points lie on both sides of each (steep: one below, five above; shallow: two below, four above). All agree with the solution of L3-05.
- Condition: solution only. It shows the answer's two slopes.

## FY2

**wind: FIX.** Recomputed: mean 1,600 MW; area above the mean 0,491 and below 0,491 (MW · year), so "yhtä suuri ala" is true. 14 GWh : 8760 h = 1,598 MW.
1. **Blocking (assessment).** 5 MW and 1,6 MW are the data and the answer of the worked example (`lesson.md:234`–276), and the figure would stand before it at line 163. Fix: `P_AVE = 1.5` and the labels and alt text to 1,5 MW. That is the value *given* in the Pysähdy right after the figure, whose answer (0,30) the figure does not show.
2. **Blocking B.** The picture does not say that the curve is invented; only the alt text does. Fix: add "keksitty esimerkki" under the axis or in the lead sentence.
3. Polish: the power is exactly zero for 16 % of the year in one stretch, about two months. No real year looks like that. Use more, shorter variations.

**lines: FIX.** The directions and the message agree with `lesson.md:31`.
1. **Blocking B.** The low-voltage conductor is drawn about twice as thick (`max(6, wid / 4)`: 11,5 and 6). The text compares the same conductor with two currents. A thicker conductor has a smaller resistance and would heat less, so the picture changes two things at once. Fix: the same line width in both (for example 8), and "samanlainen johdin" in the alt text.
2. Polish: "ei mittakaavassa" is only in the alt text. The arrows and heat waves are not in proportion, so say it in a lead sentence too.
3. Note: the Pysähdy later in the section asks what the figure shows. The paragraph above already says it, so this is not a new disclosure.

**week: PASS.** Recomputed: 0,6 · 2,5 · 6,1 · 8,4 · 7,3 · 3,5 · 0,7 GW; bars, labels and alt text agree with the table.
- Condition: only inside the `data-viikko` solution. The bar label 8,4 is that task's answer.
- Polish: say in the alt text that the values are daily means and the week is invented ("keksitty esimerkkiviikko, vuorokauden keskiarvot").

**kwh: FIX (lead sentence only).** Both rectangles are 1 kWh and drawn on the same scale.
1. **Blocking B.** "pienikin teho kuluttaa pitkässä ajassa yhtä paljon kuin suuri lyhyessä" is true only for matching times, and a power does not consume energy. Fix: "Kuvassa suorakulmion pinta-ala on energia: pienitehoinen laite voi pitkässä ajassa käyttää yhtä paljon energiaa kuin suuritehoinen lyhyessä."

**co2: PASS.** The values for 1960, 1980, 2000, 2005, 2010, 2015 and 2020 match the tables of L2-05 and L3-04. 1965, 1970, 1975, 1985, 1990 and 1995 fit the series and match the NOAA annual means as I remember them; I did not check them against a source.
- Needed before publication: a source line (NOAA, Mauna Loa) and a check of those six values against NOAA's own table.
- Polish: "yhä nopeammin" holds for the 20-year periods (22, 31, 44 ppm) but not for every 5-year step (3, 6, 5, 8, 7, 8, 7, 9, 10, 10, 11, 13). It is also the conclusion asked in L3-04. Fix the alt text: "Pitoisuus kasvaa 317 ppm:stä 414 ppm:ään."
- Polish: the axis starts at 260 ppm and only the alt text says so. Add a break mark or mention it in the lead sentence.
- Polish: 280 ppm is not a Mauna Loa measurement (the station's record starts in 1958). Lead sentence: "Kuvaaja näyttää Mauna Loan mittausaseman vuosikeskiarvoja viiden vuoden välein; katkoviiva on esiteollinen taso."

## FY3

**saturation: PASS.** The curve gives 1,228 · 2,338 · 4,245 · 101,31 kPa; MAFY has 1,227 · 2,339 · 4,246 · 101,325 kPa. Relative humidity 2,339 : 4,246 = 55 %. Dew point 20 °C, direction of cooling and the constant partial pressure are right. No task of the chapter mentions the dew point or humidity, so nothing is disclosed.
- Polish: the vertical axis of the lower graph means two things, the saturation pressure (curve) and the partial pressure in air (black point). Change "ilma nyt" to "ilman vesihöyry" or explain it in the lead sentence.
- Polish: the chapter's phase diagram names the same region "kaasu" and its axis $T$; here they are "höyry" and $t$. Use one form.

**cycle: FIX.** Order, directions, the area as net work and "laajenemisen työ − paluun työ" are right and match `exp-2`.
1. **Blocking A.** "lämmitys" stands only at step 4 and "jäähdytys" only at step 2, so the figure says that heat enters and leaves only there. At constant pressure the gas must also be heated while it expands (1) and cooled while it is compressed (3). In the chapter's own simulation (`exp-2`, way B) $Q_1$ = 650 J, of which 500 J enters in step 1 and only 150 J in step 4. $Q_2$ = 550 J: 300 J in step 2 and, from the same ideal-gas model, 250 J in step 3. Fix: labels "1. lämmitys, kaasu laajenee", "2. jäähdytys", "3. jäähdytys, kaasu puristuu", "4. lämmitys"; the same in the alt text.
2. Polish: say in the lead sentence that this is a simplified cycle like way B in Koe 2. The paragraph before the figure also describes a steam power plant, whose cycle is not this rectangle.

**states: FIX.** The limits and the four outcomes agree with the list at `lesson.md:78`–85. The lowest limit is right: all the water freezes when $Q_\text{v} + s m_\text{v} < Q_\text{j,läm}$. Checked with L3-03: 4,19 kJ < 42,0 − 33,4 = 8,6 kJ, so only ice.
1. **Blocking A.** In the second beaker the ice cubes lie wholly under water near the bottom. Ice floats, with about a tenth above the surface. Fix: move the cubes up (`dy` about 32 at water level 55). In the third beaker, raise the lower cubes too or let the pile clearly rest on the bottom.
2. **Blocking B.** The axis shows all three limits as if they always existed. $Q_\text{v}$ is never negative. With 0 °C ice $Q_\text{j,läm} = 0$ and the two lower regions vanish. In the chapter's bar figure (0,30 kg water, 0,10 kg ice at −10 °C) the lowest limit is 2,1 − 100 kJ < 0. Only the alt text mentions this. Fix: a visible line or lead sentence: "Alin alue on mahdollinen vain, kun hyvin kylmää jäätä on paljon veteen verrattuna." The alt text also needs "kylmää".
3. Polish: $Q_\text{j,läm} - s m_\text{v}$ is nowhere in the text. Add to list item 4: "eli $Q_\text{v} + s m_\text{v} < Q_\text{j,läm}$".
4. Polish: the chapter uses $T$ for temperature; change $t$ to $T$.
5. Polish: the alt text calls $Q_\text{v}$ "veden luovuttama lämpö". The text defines it as the heat given off when the water cools to 0 °C; add "jäähtyessään 0 °C:seen".

**manometer: PASS.** The gas side is lower, so $p > p_0$; Δh is measured between the two surfaces; the reference level passes through the gas-side surface. The task text already says which side is lower. No numbers or answers are shown.
- Polish: the reference level is a step of the solution. Leave it out if the student should find it; this is a pedagogical choice.

**balance: FIX.** 240 = 240 and 240 + 150 = 390; the arrow widths are in scale (48, 30, 78 units). σT⁴ gives 240 W/m² at −18 °C and 391 W/m² at +15 °C. The power leaving to space (140 W/m² from the atmosphere, asked later in the inquiry) is not shown.
1. **Blocking A.** With the atmosphere, the Sun's arrow starts inside the atmosphere box (y = 384, the box starts at 380), as if the atmosphere were its source. Fix: start it clearly above the box, which needs the box and the heading moved, for example the box top about 30 units lower.
2. **Placement condition.** 150 is the answer of `tase-ennusta`. The figure may stand only inside the `tase` task, where the table already gives 150, never in or before the prediction.
3. Polish: the 390 arrow ends inside the atmosphere, but a later task says that 100 W/m² of it goes straight through. Add to the alt text or a lead sentence that only the surface's own flows are shown.
4. Polish: say that the numbers are example values of a simple model, as the task text does.

## Checked
Every value recomputed from the task and lesson data in one script; all 13 figures looked at on the contact sheets, and eight 360 px captures separately (magnitude, wind, lines, saturation, cycle, states, manometer, balance); alt texts, lead sentences and intended places compared with the lesson, exercise and inquiry texts.
