VERDICT: FAIL
CONTENT-HASH: 0b78dae6d5061818

Full review, round 1, of the fi-easy unit and its task set. The hash was the same at the start and the end.

## Blocking
- **B, unit.md "Vastauksen tarkkuus":** "Tarkkoja ovat esimerkiksi kokonaisluvut, lasketut lukumäärät ja muunnoskertoimet". As written, "kokonaisluvut" says that any whole number is exact. That is false for measured or given whole-number values, and the unit's own solutions treat them as limiting: $18\,\text{N}$ sets two figures in s1 c and d, $145\,\text{kg}$ sets three in the Esimerkki, and $120\,\Omega$ and $315\,\text{kPa}$ set three in the kertaustesti. A student who follows the sentence gets the s1 c precision point wrong. Fix it in a few words, for example "kaavan kokonaislukukertoimet (kuten $2$ kaavassa $a = \tfrac{2s}{t^2}$), lasketut lukumäärät ja muunnoskertoimet".

## Polish
- These items from the earlier report are still open:
  - s1 c and s3 c "Hyväksytään myös" still give credit for a justification that is wrong.
  - s3 c Vastaus says "ajassa $6{,}0\,\text{h}$", but the task sets the time, so it does not limit the answer.
  - s4 a heats the water to $90\,{}^\circ\text{C}$ but reads the end temperature "kun keitin on sammunut". The group has to switch the kettle off itself.
  - s2 d: the setup does not say where the voltmeter is connected.
- testi-16, feedback of option 4: "Virtamittari on sarjassa ja jännitemittari rinnan. Juuri siksi kumpikin muuttaa piiriä vain vähän." The real reason is the meters' resistances (very small for the ammeter, very large for the voltmeter), not where they are connected.
- pred-2: $mgh = \tfrac{1}{2}mv^2$ also assumes the sled starts from rest. The prompt does not say this (C, but it could be stated).

## Checked
- I recomputed every number with my own formulas in one script and compared them side by side. Everything agrees within rounding:
  - the fall example ($9{,}9\,\text{m/s}$, about $36\,\text{km/h}$), the bath ($4{,}73\,\text{kWh}$) and the time budget ($310\,\text{min}$);
  - the graph figure: a slope of $0{,}62\,\text{m/s}$, both read points on the drawn line and to scale;
  - the hook and Tutki A/B ($71\,\text{N}$, $0{,}11\,\text{m/s}^2$) and pred-6 (about $5\,\text{MJ}$);
  - all 12 numeric answers of the kertaustesti, every `mistakes` value and every reasonableness figure;
  - check-2;
  - Sovella s1–s4: $36{,}2\,\text{kJ}$, $134\,\text{W}$, $214\,\text{W}$, $263\,\text{kJ}$, $12\,\%$, $k = 2{,}49\,\Omega/\text{m}$, $b = 0{,}41\,\Omega$, $\rho = 4{,}89\cdot10^{-7}\,\Omega\,\text{m}$, single point $8{,}9\cdot10^{-7}$, copper $0{,}02$–$0{,}1\,\Omega$, $1{,}45\,\text{W}$, $86\,\%$, $97\,\text{s}$ and the $1{,}9\,\%$ meter step.
  - answers.py and figures.py match the task data.
- All 24 choice items (6 Ennusta, 12 kertaustesti, check-1 and others) have exactly one correct option, and every distractor's feedback is right. The ice–water, induction, photoelectric, line-spectrum and 3 dB items follow the guardrails.
- The rubrics add up to 15, 16, 14 and 16 points, and every criterion asks only for what its task gives.
- The phrasing follows the guardrails: "sisäenergiaksi", net transfer, a fit not forced through the origin, and "yleensä" for scatter.
- No data shown as measured is invented: every Sovella data set is marked "source: example".
- The new sections (Tyypit, Sanallinen, Aineisto, Tehtäväsanat) are physically correct: $h = \tfrac12 gt^2$ gives slope $\tfrac12 g$, and in the $(x,F)$ graph the slope is $k$ and the area is the work.
