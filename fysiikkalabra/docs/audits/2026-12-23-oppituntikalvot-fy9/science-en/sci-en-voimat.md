# Science review: fy9-voimat, English slide deck

VERDICT: PASS on physics and numbers (0 blocking). 4 minor items, 1 optional.

## Recomputed
| quantity | mine | slide |
|---|---|---|
| G = 12 * 9.81 | 117.72 N | 118 N (notes) |
| F_mu = 0.25 G | 29.43 N | 29.4 N |
| F - F_mu | 15.57 N | about 16 N (notes) |
| a | 1.2975 m/s^2 | 1.3; 1.298 as intermediate |
| s = a * 9 / 2 | 5.839 m | 5.8 m |
friction-box arrows 68 : 44 : 177 = 45 : 29.4 : 118 N, to scale.
Simulation fy4-6: slides when tan(alpha) > mu0: wood 27, plastic 17, rubber 39 degrees, all inside the 0-45 slider; independent of mass.

## Checked
All 14 slides, notes, figure labels, figure code and screenshots. Third-law pairs, inclined-plane components, lift, terminal velocity,
friction conditions and the single correct option are right. No decimal commas; the meaning matches the Finnish.
Kokeile: angle, mass, surfaces and "Show the components of the weight" all exist; title and notes match.

## Findings
1. MINOR, virhe-liike / virhe-vastavoima / virhe-tuki: the Finnish deck's "f": "v" is missing on the first answer line, so the
   figure's forces (group data-f="v") are not in the same step as the answer. Fixed in Finnish in d568ed9e64, not carried to English.
2. MINOR, tunnista: "diagram and equation for each" runs to/over the right border of its box (screenshot 07).
3. MINOR, ennuste: options A and B fill or overflow their boxes (screenshot 02); B's first and last lines lie on the border.
4. MINOR, otsikko: "force diagram"; unit.md, inquiry, teacher.md, the kalteva figure and the simulation all say "free-body diagram".
5. OPTIONAL, ratk notes: 0.25 * 118 N = 29.5 N, which rounds to 30 N, not 29 N (same in Finnish).
Exact replacements are in the hand-back list.
