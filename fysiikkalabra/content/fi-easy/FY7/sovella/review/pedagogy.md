VERDICT: PASS
CONTENT-HASH: 1be560d98ac4a7fc

## Blocking
None.

## Polish
- fy7-s5 d, criterion 3 is hard to parse. NYT: "Ehdotin parannuksen, joka erottaa maksimit: toisen kertaluvun ja lisäksi tarkemman goniometrin tai tiheämmän hilan, goniometrin, jonka tarkkuus on $0{,}01^\circ$, tai selvästi tiheämmän hilan. Kirjoitin kulmaeron näkyviin." -> UUSI: "Ehdotin parannuksen, joka erottaa maksimit. Sellainen on tarkempi goniometri (esimerkiksi $0{,}01^\circ$) tai selvästi tiheämpi hila. Myös toinen kertaluku auttaa, mutta se ei yksin riitä. Kirjoitin viivojen kulmaeron näkyviin."
- fy7-s4 e calls the slab "levy". NYT: "levyn spektrin huipun aallonpituudella (a-kohta)" -> UUSI: "aihion spektrin huipun aallonpituudella (a-kohta)".
- fy7-s3 e: the rubric expects a comparison with the weight. NYT: "Onko voimalla merkitystä?" -> UUSI: "Onko voimalla merkitystä? Vertaa sitä johonkin sopivaan voimaan."
- fy7-s2: the statement already explains "14 jaksoa jokaista pyörän kierrosta kohti", so part b needs less modelling. Consider leaving that sentence for the student to infer from the 28 poles.
- fy7-s1 d: "Oletetaan, että valitsimen läpi pääsisi samalla nopeudella myös boori-10-ioneja" hints at the verdict of e.
- Coverage (scripts/coverage.py FY7): graph construction from data is thin, carried by fy7-s5 a alone.

## Checked
Full read (earlier round) plus the delta since f60eb315eb: s2 c (answer 12, tolerance, rounding up, accepted range), s4 e statement (2,0 µm no longer given away) and "Annettu", s3 e sentence, rephrased answer lines in s1–s5. No blocking error found.

Earlier round: Read in full (from the packet): intro; fy7-s1–s5, every part and criterion; all solutions, accepted alternatives and common mistakes; answers.py; figures.py. Task figures viewed at 360 px: s1 implanter, s2 signal, s4 spectrum; each is needed or useful, legible and gives no answer. Solution figures (s1 forces, s4 fibre, s5 graph) read as source only; full page states not viewed. docs/coverage/FY7.md did not exist; I generated it, read it and removed it.

Recomputed: s1 b–e; s2 a, b, c, e; s3 a–e; s4 a, c, d, e; s5 a (sines, slope), b, c, d (angles, uncertainty).

All five tasks use unfamiliar, authentic situations with source material, rising connected parts and no named model in the demanding steps; they vary (forces and judgement, signal reading, engineering decision, spectrum and optics, data graph). Rubrics are specific, mistakes realistic, solutions complete. Workload fits a module set.
