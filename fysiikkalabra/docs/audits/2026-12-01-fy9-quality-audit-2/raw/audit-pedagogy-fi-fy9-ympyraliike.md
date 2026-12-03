VERDICT: PASS
CONTENT-HASH: 8a4e6da4539fdb91

Audit, full, round 1: fy9-ympyraliike (unit, fi), pedagogy. No Critical finding. Judged from the packet: unit.md, inquiry.json, teacher.md, the nine Sovella tasks, tasks.json and solutions.md. Figure bodies, exit-ticket.json and answers.py were not in the packet, so I judged no figure and no exit-ticket content. I did not open any capture. I recomputed the numeric answers of the numeric activities and of s1–s9 as far as the packet allowed (poljin, lumilapio, puhelin, tiedesatelliitti, tarkistus-2, s1, s2, s3, s4, s6, s7, s8, s9) and found no error. The point total of 142 and the 15/15/20/15/15/15/15/15/17 split match teacher.md.

## Critical
None.

## Major

1. **The only reasoning question of Tutki is never answered or assessed** (target: inquiry.json `aineisto`).
   Evidence: text "Mieti ensin, miksi käyrä laskee: miksi kauempana kiertävä satelliitti liikkuu hitaammin, vaikka sen rata on pidempi?" The question is only the numeric "Kuinka pitkä on GPS-satelliitin kiertoaika?". The solution's Järkevyys says only "kauempana rata on pidempi ja vauhti pienempi", which restates the pattern and does not give the mechanism (weaker gravity, so a smaller $v^2/r$ is enough).
   Fix: add a choice or explain item before the number. Distractors: "ilmanvastus pienenee", "gravitaatio ei vaikuta enää", "kauempana on vähemmän painovoimaa, joten satelliitin täytyy kulkea nopeammin". The feedback should name the mechanism. Otherwise the stage tests graph reading plus $T = 2\pi r/v$, which is lt-3 level.

2. **The hook question is never worked by the student** (target: `hook`, `aineisto`, `teoriatiivistelma`).
   Evidence: the hook asks "Mikä määrää, kuinka kaukana Maasta sen on kierrettävä?". The answer ($r \approx 42\,200\,\text{km}$) is stated in the Ydinajatus paragraph without a derivation ($r^3 = \gamma M T^2 / 4\pi^2$ appears nowhere). The aineisto graph has a geostationary point, but only GPS is asked about.
   Fix: ask in the aineisto for the geostationary point's $T$ (about $24\,\text{h}$) as part b, or add a Sovella part where the student solves $r$ from $T = 23\,\text{h}\;56\,\text{min}$.

3. **The 75-minute plan does not fit** (target: teacher.md "35–55 min, Sovella").
   Evidence: "Neljä monivalintaa pareittain (noin 6 min), sitten neljä laskua yksin" in 20 minutes. The four numbers are poljin, lumilapio, puhelin and tiedesatelliitti. Each of those has its own sub-steps, conversions and constants, so there are about 3 minutes per calculation. Before that come 6 prediction items (10 min), aineisto, theory and the exit ticket. Nine long tasks (36 parts) then follow as homework.
   Fix: halve the on-lesson Sovella items. Name a minimum (puhelin plus one MC) and move the rest to home work. Alternatively, drop one of the near-duplicates (see Minor 1).

## Minor

1. **Cross-layer duplicates reduce variety and independence** (target: Sovella s8, s2a, s1a against the lesson layer).
   Evidence: "$v \le \sqrt{\mu_0 g r}$" is derived in unit.md. lt-4, `puhelin`, s8c and s8d repeat it. `tiedesatelliitti` (h = 690 km, minutes) is the same calculation as s2a (h = 830 km, minutes). `tarkistus-2` and `lumilapio` have the same structure as s1a. The weightlessness misconception appears in lt-6, `satelliitin-voimat`, s4a and s7c, and in unit.md Virheet.
   Fix: change a setting or twist per pair (for example a banked curve or a different unknown), or drop the weaker twin.

2. **s8 asks for little independent application** (target: s8).
   Evidence: the graph point is marked ("Kuvaajalle merkitty piste luetaan apuviivoilta"). Hint 3 of c gives the whole method: "Massa supistuu, ... $N = mg$ ... rajatilanteessa". Part c is the lesson's own derivation.
   Fix: leave the point unmarked, or let the student pick the point and compare two points. Ask which of two values fits the road conditions.

3. **s7 d and e are off the unit's theme and depend on an external site** (target: s7).
   Evidence: d is $P = E/t$ with $735\,000\,\text{kWh}$ read from nasa.gov (competency tag fy6-7). Part a is a lookup whose answer ($370$–$460\,\text{km}$) is a date-stamped range ("tarkistettu 16.11.2026"). If the page changes or there is no network, parts a and d fail.
   Fix: put the two needed values in a quoted source box in the task or the solution. Consider swapping d for a circular-motion question, for example the orbital energy per orbit or the share of the orbit in shadow.

4. **s2 d prompt gives away both reasons** (target: s2 d).
   Evidence: "Geostationaarinen rata on $35\,800\,\text{km}$:n korkeudella päiväntasaajan yläpuolella" supplies the height argument and the equatorial plane argument. Hint 3 repeats it ("Laske, kuinka moninkertainen ...").
   Fix: remove the height and the plane from the prompt. Keep the hint ladder for that information.

5. **Carry-forward without a fallback** (target: s1b, s2c, s6b, s7b, s8b).
   Evidence: each part uses the previous part's answer (for example "Käytä a-kohdassa luettua normaalikiihtyvyyttä"). A wrong a stops the later parts.
   Fix: in the model solution, give an "if you did not solve a" value, as in exams.

6. **Inconsistent quantities and terms**:
   - The period of the ISS is "$92\,\text{min}$" in s7 and "noin $93\,\text{min}$" in the solutions of `tiedesatelliitti` and s2a.
   - Hint 3 of `aineisto` uses $v = 3{,}9\,\text{km/s}$, the solution $3{,}87$.
   - The same quantity is called kierrosaika (unit.md Kaava, lt-3, s3), kiertoaika (hook paragraph, aineisto, s2) and, in the chapter title, jaksonaika. Choose the glossary term for $T$.
   - s8 text "ajaa tasaisella nopeudella" ympyrässä: velocity is not constant. Use "vauhdilla" as the lesson itself does ("vauhti on vakio").
   - The phrase "Etenemisen suhteen" (maalari feedback, s1b) is unusual for "pystysuunnassa" or "voimien summa".

7. **`lue-kuvaaja` does not need its figure** (target: `lue-kuvaaja`). The correct option follows from $a_\text{n} = v^2/r$ in the theory. Fix: ask for a value that can only be read from the graph, or compare two readings.

## What works
- The six prior-knowledge items map one to one onto the FY5 chapters. Each distractor has a real misconception (centrifugal force, no gravity, linear instead of square law). The feedback repairs the reasoning and links the chapter.
- The Sovella set has varied kinds: a calculation chain, a graph with linearisation and extrapolation (s3), a report review and experiment design (s5), a rescue of the weightlessness idea (s4), integration with FY4 energy (s6), a real source (s7), a graph read (s8) and a statics task with a figure (s9). The rubrics use the shared keys, the points are fair and the model solutions follow rule 7. The "Yleisiä virheitä" are real: for example 88 %, 24 h, $10T$ on the axis, and the distractor values in `lumilapio`.
- The 15/20 point split is the YO split, and teacher.md has a usable differentiation, pair work and assessment guide.

## Scores
2. Conceptual clarity: 4 (the geostationary radius is asserted without derivation, Major 2)
3. Pedagogical effectiveness: 3 (Tutki is mechanical, Major 1; the hook is not closed, Major 2; workload, Major 3)
4. Exercise quality and variety: 4 (Minor 1–3)
5. YO examination readiness: 4 (s8 and s2a–b are thinner; the other tasks are independent)
6. Experimental reasoning and data analysis: 5 (s3 linearisation with uncertainty and extrapolation, s5 report critique and design; data labelled as invented)
10. Accessibility and phone use of tasks (pedagogy part): not judged (no captures in the packet).
