# Viimeistelylistan erillinen tarkistus (2026-12-22)

Tarkistajan raportti työntekijälle. Opettaja ei ole hyväksynyt näitä tekstejä.

**Counts (81 items):** 52 stand as listed (including 7 and 18, which propose no edit), 22 need a change, 7 I would drop. Every quoted old string exists at the stated line (source 3af5b7bc). The type counts 41/21/14/5 are right. #1756 does fix item 24 and #1766 does fix item 37. Nothing was changed. Inside .json files, double the backslashes.

**Drop**

| # | Why |
|---|---|
| 8 | **New text is physically wrong.** It calls the weight difference "noste/buoyancy". Buoyancy is the weight of the displaced outside air, about 3360 kg·g, not 720 kg·g. The original is correct. |
| 27 | The requirement is 0.51 against "noin 0,5", so "pito on rajoilla" is accurate. |
| 30 | **The claimed fault is false.** 2.010/2.006 = +0.199 % (exact model +0.19 %), so "alle 0,2 %" is right. |
| 36 | "Yläpäästään suljettu" is fine, and fi uses it too. Changing only fi-easy would split them. |
| 46 | "Kummankin varauksen kaksinkertaistaminen" is correct Finnish. |
| 70 | "Vain jos the energy equals a level difference" is a correct necessary condition. The proposed text does not add the "perustilasta" the fault mentions. |
| 78 | "Teoriatiivistelmä" (en "Theory summary", 83 uses) is used throughout the courses (over 100 uses in fi). Changing one breaks consistency. |

**Change**

| # | Problem | Exact replacement |
|---|---|---|
| 9 | **New text is false.** Koe 2 in this lesson calculates the stages (Q₁, Q₂, W; 200 J and 100 J). | fi: `Kiertoprosesseja ei tällä kurssilla lasketa; simulaatio näyttää vain,` → `Kiertoprosessien teoriaa ei tällä kurssilla käsitellä; simulaatio näyttää esimerkin avulla,`. en: `Cyclic processes are not calculated in this course; the simulation only shows` → `The theory of cyclic processes is not covered in this course; the simulation uses an example to show`. fi-easy: `Kiertoprosesseja ei tällä kurssilla lasketa. Simulaatio näyttää vain,` → `Kiertoprosessien teoriaa ei tällä kurssilla käsitellä. Simulaatio näyttää esimerkin avulla,` |
| 13 | en and fi-easy are missing (inquiry.json:111). | en: `Right: the free-body diagram` → `Right (below on a phone): the free-body diagram`. fi-easy: `Oikealla on laatikon voimakuvio` → `Oikealla (puhelimella alla) on laatikon voimakuvio` |
| 14 | fi-easy is missing (inquiry.json:130). | `Oikealla ovat vaunun energiat` → `Oikealla (puhelimella alla) ovat vaunun energiat` |
| 16 | **Notation is wrong.** This course uses μ for kinetic friction and μ₀ for static (fy4-6, fy5-4, glossary). The proposal calls μ the static coefficient. | Keep the proposed wording but write `$F_{\mu 0} = \mu_0 N$` and `$\mu_0$`. Also change μ → μ₀ in the following `a = \mu g`, "missä $\mu$…" and summary lines: fi and fi-easy lesson.md 223, 225, 344; en 225, 227, 344. "Kitkakerroin" there becomes "lepokitkakerroin" (en "coefficient of static friction"). Also kortit/fy4.json:675–676 (`a = \mu_0 g`, "a on myy nolla kertaa g") and its en card. |
| 22 | en has the same fault (lesson.md:193), and the list omits it. | en: `a lighter one rises` → `a less dense one rises`. fi and fi-easy as listed. |
| 29 | **The substitution breaks the sentence** in fi ("Kolmion jonka kanta…"). In fi-easy "Sen kanta" would refer to the area. | fi: `väliin jäävä kolmio, jonka kanta` → `väliin jäävän kolmion pinta-ala. Kolmion kanta`. fi-easy: `välissä oleva kolmio. Sen kanta` → `välisen kolmion pinta-ala. Kolmion kanta`. en as listed. |
| 45 | The opening question repeats the phrase in inquiry.json:19, which the list omits. | fi and fi-easy: `seinään, jossa ei ole sähkövarausta?` → `seinään, joka ei ole varautunut?`. en: `a wall that has no electric charge?` → `a wall that is not charged?`. lesson.md:3 as listed. |
| 50 | "Siirtyy 2 W" is wrong: power is not transferred. The proposal keeps it. | fi: `Jos kondensaattoriin siirtyy noin $2\,\text{W}$,` → `Jos kondensaattoria ladataan enintään noin $2\,\text{W}$:n teholla,`. fi-easy: `Oletetaan, että kondensaattoriin siirtyy noin $2\,\text{W}$.` → `Oletetaan, että kondensaattoria ladataan enintään noin $2\,\text{W}$:n teholla.` en: `If about $2\,\text{W}$ is transferred to the capacitor,` → `If the capacitor is charged with a power of at most about $2\,\text{W}$,` |
| 53 | FY7 uses "kokonaisvoima" (14 uses, "nettovoima" none). | fi: `kela ei liikkuisi` → `kelaan ei kohdistuisi kokonaisvoimaa`. en and fi-easy as listed. |
| 55 | Line 218 is a generic gradient helper, not the field. | Flatten only sim.js:106 (vertical) and 108 (edge shading). |
| 58 | inquiry.json:58 has the same fault in all three languages. | fi and fi-easy: `putken seinän läpi kulkevaa vuota` → `putken poikkileikkauksen läpi kulkevaa vuota`. en: `the flux through the wall of the tube` → `the flux through the cross-section of the tube`. lesson.md as listed. |
| 61 | fi and en have the same stray `$$.`. | Remove the period at inquiry.json:293, 368, 426 in **all three** languages. |
| 65 | No replacement text is given. | sim.js:82: `const al = I < 0.05 ? 0 : 60 + 195 * Math.min(1, I / 50);` (cos² 90° is not exactly 0; `wave()` already skips I ≈ 0). |
| 67 | "Lämpönä" / "as heat" also occurs elsewhere. | Delete it at lesson.md:108 **and** 110 (aria) and inquiry.json:347 in all three languages, and in fi-easy figures.json:11. In en delete ` as heat` with its leading space. |
| 69 | **New text is wrong.** It follows "dark lines at 122 nm, 103 nm", which are UV, so "other visible wavelengths" makes no sense. | fi: `Muut aallonpituudet kulkevat` → `Muut ionisaatiorajaa ($91\,\text{nm}$) pidemmät aallonpituudet kulkevat`. en: `The other wavelengths pass` → `The other wavelengths longer than the ionisation limit ($91\,\text{nm}$) pass`. fi-easy: `Muut aallonpituudet kulkevat` → `Muut aallonpituudet, jotka ovat pidempiä kuin ionisaatioraja $91\,\text{nm}$, kulkevat` |
| 71 | No direction is given. The course uses 380–750 nm (fy7-9). | Keep 750. In sim.js ZONES (line 23) change `b: 700` → `b: 750`. |
| 72 | fi has the same wording as en (fi-easy is already right). | fi inquiry.json:169: `kaksi ruutua alas ja vasemmalle` → `kaksi ruutua alas ja kaksi vasemmalle`. en as listed. |
| 73 | It would still be inconsistent. | `elektronisieppau…` → `elektroninsieppau…` also at fi lesson.md:276, fi-easy :278, both exercises/solutions.md:177 and kortit/fy8.json:802 (check the en card file's Finnish term too). |
| 74 | It gives "käytännössä … käytännössä" in one sentence. | fi and fi-easy: `aktiivisuus on pudonnut nollaan` → `aktiivisuus on häviävän pieni`. en: `the activity has dropped to zero` → `the activity is negligibly small` |
| 76 | fi has the same raw `{,}`. Line 181 is a KaTeX label and must stay. | In the aria-labels at lesson.md:147 and 179, **fi and fi-easy**, replace `{,}` with `,`. |
| 80 | **Would break correct values.** 3,156·10⁷ s is the Julian year, used in sim.js, answers.py and lesson.md:366. | Keep lines 119 and 259. Only at inquiry.json:260: `365 \cdot 24 \cdot 3600` → `365{,}25 \cdot 24 \cdot 3600` (en `365.25`). |
| 81 | The longer label overruns its declared box (estimate, not rendered). | Text as listed. Also widen the foreignObject at lesson.md:219: fi and fi-easy 183 → about 300, en 195 → about 290. |

**Not verified**
- The MAFY value behind item 7.
- Graphics items were checked from code only; I ran no simulation and viewed no screenshots. 19, 23, 32, 33, 51, 52 and 75 hold in the code.
- I did not check the "Jo korjattu" section or the PR-jako totals.

**Open questions**
1. fy7-15: draw no ray at zero intensity.
2. fy7-5: yes, flatten both gradients.
3. fy7-5: yes, the proposed wording is fine.
4. 10 °C: only lesson.md:89 (all languages) uses it, citing MAFY, and nothing else in the lesson depends on it. From memory, IAPWS gives 1.228, but check the table before changing.
5. fy4-1: yes.
6. Do fy2-1, leave "41 km/h", drop fy5-13.
7. fy4-12: yes, draw the bus and runner.
