VERDICT: PASS

Delta science review of the FY1 language edit, `git diff f127a512 HEAD -- content lessons`. All of `vanha-uusi.md` read; source files opened where the pair alone did not settle it.

## Pairs checked (600)
fy1-1 110, fy1-2 52, fy1-3 50, fy1-4 67, fy1-5 50, fy1-6 44, fy1-7 62, fy1-8 55, example exam 19, Sovella 8, routine exercises 8, shared `reason_prompt` 1, easy Finnish 67, English 7.

## Script
- Coverage: every VANHA string is in the base version and every UUSI string is in HEAD. The changed lines not explained by a pair are figure label and alt-text lines following the `figures.py` rows; one English alt text ("At every arrow the factor grows a thousandfold") also changed, correctly.
- All changed JSON files, every field compared: no id, `correct`, `answer`, `tolerance`, `unit`, mistake value, table datum, key order or list length changed. The only non-text differences are Finnish source strings used as keys in `figures.json` and `kalvot_figures.json`, same count and order.
- Numbers and `$...$` formulas in every changed string or line: all equal except (1) fy1-1 lesson.md:157, Finnish and easy Finnish, label box x 80 to 74 and width 440 to 452, following the longer label; (2) words inside `\text{}` in the fy1-1 and fy1-2 figure labels; (3) fy1-2/44, "1000" written "tuhat". All explained.
- Recomputed for the reworded ratios: 6.5e4, 400 and 100 (Sun and Moon), 70, 445, 674, 40 (1 mg / 25 ug), 40 000, 250, 0.24 (Jupiter/Earth), 4.3 (sound), 2.1 uncertainties (fy1-8/47), 2.2 (exam k2). All agree.

## Findings
None of class A or B.
- Inverse ratios (fy1-3/36, 49, 50, 59; fy1-7/25, 54, 59; fy1-6/28, 29) keep the right direction and agree with task, answer and solution. fy1-3-L1-08 now asks for ruler / calliper = 100, matching its formula line.
- Multiple choice: the same option is correct in every changed item, the others stay wrong, and no new wording gives the answer away.
- Conditions kept: air resistance (fy1-6/18, 23), extrapolation (fy1-4/18, 45, 47, 56), comparison at equal volume (fy1-7/23, 44).
- fy1-5/39 corrects a real slip: VANHA said neither motion may be neglected.

## Not physics, for the author
`content/fi/FY1/fy1-7/review/checks.txt` changed in this diff from `ok build`, `ok inquiry (59 passed, 0 failed)` to `FAIL build`, `FAIL inquiry`. I did not investigate the cause; rerun the checks before merging.

## Second batch
VERDICT: PASS

Range `git diff 499d09f4 HEAD -- content lessons`, HEAD d1f0595d. A script listed 117 distinct changed passages (identical Finnish and easy Finnish ones merged); all read, with the source opened where needed.

**Script**
- oppilas to opiskelija: 163 replacements, every one the same word in the same case and number. On 134 changed lines this is the only change; every other changed line is in the passages read.
- JSON: no id, `correct`, answer, tolerance, unit, mistake value, table datum, order or list length changed. The only key change is in `en/FY1/fy1-3/kalvot_figures.json` (7 old label words out, 6 new in; "neither" has no successor because D now uses "both" / "poor").
- Numbers and formulas: only `$\text{A}$` added to the fy1-1 check-c2 prompt in three languages, and "250. osa" written "1/250" (500 % / 250 = 2 %, correct).

**fy1-3 slide figure.** Mean offset and largest distance from the mean, computed from the drawn hits of `targets_row` (bull radius 46): A 1 and 12, B 67 and 12, C 6 and 63, D 50 and 63. So A both good, B accuracy poor, C repeatability poor, D both poor: all four labels are right in both languages. They agree with the slide's definitions, the notes (answer B) and lesson.md:103-108.

**Content**
- fy1-1 check-c2: 10^8 / 10^3 = 10^5; the same option is correct, the other three stay wrong, and the feedback fits the new option texts.
- fy1-6 exit ticket: 9.81 : 1.62 = 6.06 times the speed on the Moon, correct.
- fy1-2 heading "Yksikkö kertoo, voiko kaava olla oikein" is better physics than before: a unit check cannot prove a formula.
- The 80 criteria changed tense only; none asks for more or less than before.

**Findings:** none of class A or B.

**Optional**
1. `content/fi/FY1/sovella/solutions.md:81` (sovella/3): "viimeinen desimaali (tarkkuus $0{,}1\,\text{mm}$)" calls the display step "tarkkuus" in the sentence that says the digit tells nothing about "mittauksen tarkkuudesta". Not false, since the task also says the app reports to 0.1 mm, but it blurs the point of part c). Replace "Sovelluksen näyttämän luvun viimeinen desimaali (tarkkuus $0{,}1\,\text{mm}$) syntyy laskennasta" with "Sovelluksen näyttämän luvun viimeinen desimaali, joka kertoo millimetrin kymmenesosat, syntyy laskennasta".

The fy1-7 `checks.txt` remark of the first batch is resolved: build and inquiry are `ok` again.

## Third batch
VERDICT: FAIL (one class B wording, in two files; a two-line fix, no other change needed)

Ranges `git diff b8f21bb1 HEAD -- content` (19 changed lines, HEAD 9f201546) and `git diff d1f0595d b8f21bb1 -- content` (48 changed strings or lines). All read. By script: no number, formula, id, answer, key, order or list length changed in either range.

**Finding**
1. **B**, fy1-8 inquiry.json:99, choice 3 feedback, Finnish and easy Finnish. VANHA "Puolet vaihteluvälistä $\Delta t$ kertoo, kuinka paljon tulos voi heittää"; UUSI "... kuinka paljon tulos voi vaihdella". "Heittää" meant how far a result can be off; "vaihdella" means the whole variation, which is the full range, 2Δt, not half of it (fy1-3 example: 4,2-4,6 s varies by 0,4 s, Δt = 0,2 s). The reference point, the mean, is missing.
   - fi: replace "kertoo, kuinka paljon tulos voi vaihdella, ja sen perusteella" with "kertoo likimain, kuinka paljon tulos voi poiketa keskiarvosta, ja sen perusteella".
   - fi-easy: replace "kertoo, kuinka paljon tulos voi vaihdella." with "kertoo likimain, kuinka paljon tulos voi poiketa keskiarvosta."

**Asked about, no finding**
- fy1-2 "kuinka moninkertaisella nopeudella aika kuluu": the subject is time, and the simulation's model text says *Nopeus* changes only the pace of the animation, not the elapsed time or the distance.
- fy1-3 "Mihin keskiarvo asettuu oikeaan aikaan nähden": fits all four options; the same one is correct and nothing is revealed.
- fy1-6 "jonka aikana muutos tapahtuu": correct definition; the new $v_\text{B}$ feedback says the same as before.
- fy1-8 "mittaustulosten satunnaiselta vaihtelulta": consistent with 0,03 m/s being below ±0,05 m/s. "Mitattavan ajan pitää vähintään olla": still 0,2 s / 0,020 = 10 s.
- Sovella "voi poiketa todellisesta kuvapisteen tai kaksi": 2,5-5 mm, consistent with the answer, about 3 mm.
- fy1-1 "suuruusluokkien ero, joka on eksponenttien erotus": more exact than before.
- Fixes after the second batch: all correct, including easy Finnish check-c2 (same correct option) and "näytön askel $0{,}1\,\text{mm}$", which settles my optional remark.

**Outside this delta:** the English feedback of the same fy1-8 choice has always said "how much the result can vary". Same fix if wanted: "tells roughly how far a result can be from the mean, and you can use it".

### Re-check of the third batch
VERDICT: PASS

fy1-8 inquiry.json:99 is fixed as proposed in Finnish, easy Finnish and English (commit 863fd26d). These are the only changes under `content` and `lessons` since 9f201546, and all three files parse. No finding is open; line 1 (PASS) is the overall verdict for all three batches.
