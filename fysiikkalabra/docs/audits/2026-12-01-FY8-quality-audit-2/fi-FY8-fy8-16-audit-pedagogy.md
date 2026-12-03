# Audit (pedagogy): fi FY8 fy8-16 Maailmankaikkeuden kehitys, lesson and exercise set, round 1
CONTENT-HASH-START: 654af870bbc83a6b
CONTENT-HASH-END: 654af870bbc83a6b
Basis: the packet (lesson, inquiry, exercises, solutions, exit ticket) plus captures lab-1280 and fig-4-390. Earlier PASS reports not relied on.

## Findings

### Major
1. **Same photon, two energies** (lesson.md, first `pysahdy` in "Kosminen taustasäteily": "tyypillinen fotoni, jonka energia oli noin $0{,}7\,\text{eV}$" → $6\cdot10^{-4}\,\text{eV}$ now). Recomputed: the lesson's typical wavelength $1{,}06\,\text{mm}$ gives $1{,}17\cdot10^{-3}\,\text{eV}$ now (exercises L1-05) and $1{,}29\,\text{eV}$ at release (L2-03). A student doing both sees 0,7 vs 1,29 eV for the "typical photon at 3000 K" (2,7 kT vs the wavelength peak) with no explanation. Fix: make the pysähdy use the wavelength peak, $964\,\text{nm}$ → $1{,}3\,\text{eV}$ → $1{,}2\cdot10^{-3}\,\text{eV}$, or say which "typical" is meant.
2. **Doppler mixed message** (lesson.md "Punasiirtymä syntyy…kuten ääntä, jonka lähde loittonee" vs exercises L1-06 distractor "Galaksit liikkuvat avaruudessa poispäin (Doppler-ilmiö)" marked wrong). A student following the lesson's analogy is told it is wrong. Fix: add one sentence that the analogy holds only for small $z$ and the cause is expansion; make the L1-06 feedback say the same.
3. **Slot goals unevenly served.** The only Tutki is the Hubble fit. Nucleosynthesis, CMB, dark matter and energy (half the slot's täsmennys) are theory text only; the third learn goal (where H, He, heavier elements formed) has only the optional tarkistus-3 and the exit ticket. Fix: make a short non-optional task of one (e.g. read the He fraction from the neutron:proton ratio, or tarkistus-3 non-optional); move one of the six redshift-chain exercises' weight to DM or DE.
4. **Ydinajatus uses undefined terms.** The `pysahdy` "Hubblen vakio on $70\,\tfrac{\text{km/s}}{\text{Mpc}}$…" sits in Ydinajatus, but $H_0$, $v=H_0d$ and the Mpc unit are first defined in "Kaava". Fix: move this pysähdy under "Hubblen ja Lemaîtren laki", or state the law in one sentence in Ydinajatus.

### Minor
5. **Ennuste 2 cannot be refuted by the experiment** (inquiry.json `ennuste-2`, reveal after reading theory). The lab capture shows the Milky Way in the corner with galaxies fanning out, which looks like the centre-of-explosion picture the prediction should repair. Fix: a line in the sim caption "kartta näyttää vain meidän näkökulmamme" or a view from galaxy 5.
6. **Ennuste 2 distractors weak**: "painovoima hylkii" is eliminated by any student; the correct option echoes the lesson term. Fix: use "galaksit lentävät räjähdyksen keskipisteestä, mutta Linnunrata ei ole siinä" or "valo väsyy".
7. **Mistake value inside tolerance** (inquiry.json `siirto`: answer 86,0, tolerance 0,02, mistake 84,3). Recomputed 84,31; the lower bound is 84,28, so the wrong answer is accepted as correct and its feedback is unreachable. Fix: tolerance 0,01 or drop that mistake.
8. **Level 3 thin** (exercises L3-02 is one mass-difference step, L3-03 only matches three obviously ordered lines; both are level 2 work). Fix: L3-03 with a mixed line list including one other element, L3-02 as a reasoning task (does the reaction release energy for Fe?).
9. **Redundant chains**: example, siirto, L2-01, L2-06, L2-09 and L3-03 all run z→v→d; tarkistus-2, L2-09 and L3-06 read the same figure at the same point (250 Mpc, 18 000 km/s).
10. **Wording**: inquiry.json `ennuste-2.reveal.pending` says "Teoriatiivistelmän kohdan" (house name: Teoria). Exit ticket: "minuuteista $3$ minuuttiin $20$" → "noin kolmesta minuutista noin $20$ minuuttiin"; "varatut ytimet" → "sähköisesti varatut ytimet". Exit ticket does not test the lesson's core (Hubble law); the second question could. The lesson's reason "He-4: sidosenergia nukleonia kohti kevyistä suurin" ignores no-stable-A=5,8 and time; the exit ticket repeats it.

## Checked and fine
Hook numbers ($669{,}4$, $495{,}8$, 2,0 %) recomputed. Predicted-model values ($z=0{,}0060$, $0{,}0635$; 19 030:275=69,2). Example 70,04 and 10 506 km/s; Hubble time 1,4·10¹⁰ a. L1-01, 02, 05, L2-01, 02, 03, 04, 06, 08, L3-01, 02, 05 answers; L2-05 sums 11 439 330 / 167 127 = 68,45. Hubble fit task: initial H0 50 (not the answer), good mistakes. Workload fits one lesson plus exercises. Exercise count 23 (8/9/6). Figures legible (timeline capture). Esimerkki staged in seven steps.

## Scores
- 2 Learning path / goals: 3. Hubble thread clear; early-universe and dark sector under-practised, forward reference (1, 3, 4).
- 3 Activities and inquiry: 4. Real fit-to-data task and refutable ennuste 1; ennuste 2 not testable, sim picture suggests a centre (5, 6, 7).
- 4 Lesson form / exercises: 4. Staged example, figures right; level 3 and repeats (8, 9).
- 5 Finnish: 4. Minor wording (10).
- 6 Phone/usability: 4. Only the 390 px figure and 1280 px lab seen; no clipping there.
