VERDICT: PASS
CONTENT-HASH: 1eb737de74e10c91

## Blocking

## Polish
- inquiry.json ennuste-1 — the correct option is the only one that states the criterion ("lähellä kaikkia pisteitä, molemmin puolin pisteitä") and is the longest, so it can be picked without the data. The prompt also says "liikkui tasaisesti", which rules out the polyline at once. Fix: give the distractors equal wording ("origon kautta, jyrkkyys valittu silmämääräisesti") and drop "tasaisesti" or ask for the slope instead.
- inquiry.json koe-1 and koe-2 — the checkbox "Näytä laskettu paras suora" is open from the start and shows k, b and d, so the student can read off the minimum instead of finding it. Fix: say in the intro "Käytä valintaruutua vasta, kun olet kirjannut kolme mittausta", or lock it in these two experiments.
- inquiry.json koe-3 — b is locked at 80 °C, but the first point is about 90 °C. Part of the 5,8 °C deviation therefore comes from the locked b, not only from the curve, and the question does not say so. Fix: the model answer or the feedback should say that the pattern (ends above, middle below) also shows in the calculated best line, which the student can tick on.
- lesson.md pysahdy "Jännite U … kuormituksen x arvoilla": the context is abstract and the term "kuormitus" is unexplained for a S2 reader. Fix: use a concrete case, for example "Jousen venymä mitattiin painon massoilla 2…10 dl-pulloa", or just "x = 2…10 yksikköä".
- lesson.md (fi-easy) "murtoviiva" is used without an explanation. Fix: first time, "murtoviiva eli viiva, joka koostuu pisteitä yhdistävistä suorista pätkistä".

## Checked
- Path: hook, retrieval, two predictions, three experiments, theory, staged kettle example, error-spotting, graph reading, transfer, three checks, exit ticket. It fits one lesson, and all slot goals are covered with nothing beyond them (interpolation and extrapolation are in FY1 scope).
- Predictions can be refuted: koe-1 and koe-2 vary one parameter with the rest locked; the d minimum supports or refutes the prediction; each wrong option's feedback repairs its misconception with numbers from the data.
- I recomputed the figures against the data. Consecutive slopes 0,2, 0,8, 0,5, 0,3 and 0,5 are right. The kettle line T = 8t + 20 deviates at most 0,8 °C. The tarkistus-2 mistakes 8,3 and 5,5 are right. The cyclist graph reads 15 km/h and its aria-label gives the data without the answer.
- Worked example: seven stages, one step each, the formula first and then substitution, and a reasonableness check against the table.
- Checks: concept item with a misconception distractor ("suora kuvaaja = suoraan verrannollinen"), a calculation item, and an explain item with observable criteria.
- Exit ticket tests the core idea: equation from two points, and the meaning of b and proportionality.
- Phone captures (koe-3 at 390 px, ennusta stage): the sim, sliders and readout are legible, nothing clipped, and the figures in the options are legible. The sim text sits behind Käyttöohje, Mallin oletukset and Laskennan selitys. The 1280 px lab has the sim beside the experiments.
- Finnish reads clearly; terms are explained on first use (kvantitatiivinen, systemaattisesti, kaareutua), and units are in LaTeX.
- Workload is on the heavy side (three experiments), but the predictions, the experiments and the checks that follow are each short.
