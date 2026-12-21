VERDICT: PASS
CONTENT-HASH: 65e3434853ddde8b

Mode: full review of the English translation (task 88.4b, round 1) against the approved Finnish exam.

## Blocking
None.

## Polish
- fy3-k7 (table, solution a): "roof space" for "yläpohja" names a volume, but a U-value belongs to a structure; the chapters say "roof".
- fy3-k5 (statement; solution a "temperature coefficient"): "temperature coefficient of length" is used nowhere else in the English course; fy3-8 says "coefficient of linear thermal expansion".
- fy3-k3: "The total mass of the piston and the mass", "the weight of the piston and the mass": "mass" is both the object (punnus) and the quantity. Naming the object "metal block" or "load" would be unambiguous.
- fy3-k4, fy3-k7: "in frost" for "pakkasessa": "in freezing weather".
- fy3-k1 c, option 1: "has cooled down colder than": "has cooled to a lower temperature than".
- fy3-k4 a (same in the Finnish original): "about 920 kJ ... three significant figures"; three figures give 922 kJ.

## Checked
- Structure: a script walked fi and en tasks.json key by key: no difference in structure, points, `correct` indices, answers, tolerances or any number.
- solutions.md: 418 non-empty lines in both, numbers agree line by line. Figures were judged from the source, not from a rendered page.
- `\text{}` subscripts: c_i, c_w and m_ice are the same in tasks.json and solutions.md and match the chapters. Those only in solutions.md (m_g, E_useful, p_b, p_h, h_max, Q_vent, U_old/U_new, η_c, η_o, E_f, m_pump, m_oil) are each used consistently.
- Own recomputation: k1 4.05 N, 160 J, 10.3 m, 1.11/2.60/7.69 K, ratio 6.8, 1.068. k2 fit 0.2124 mm/°C; -273 and -282 °C. k3 130.4 kPa, 0.0535 mol, 5.12 cm, 26.7 J (6.0 + 20.7), 66 J. k4 922 kJ, 47.7 % (45.6-50.1), 252 kJ. k5 15.1 cm, 325 kPa, 51.8 m. k6 7.6 min, 277 W, 316 kJ/kg; 7-8 min gives 290-332. k7 2420 W, 20.3 and 6.8 MWh, 748 kWh, 112 €, 80 years, 284 and 296 kg. All match.
- Physics wording, read against the Finnish: sign conventions of W (on the gas in k1 e, by the gas in k3 d), constant-pressure condition, ideal-gas assumption, latent heat, greenhouse mechanism, heat pump and error directions keep their meaning. One correct option per item, and every distractor stays wrong. Rubrics ask only what the tasks give.
- Hash 65e3434853ddde8b at start and end; `practice.py check` OK.
