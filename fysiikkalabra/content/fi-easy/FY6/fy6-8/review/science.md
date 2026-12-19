VERDICT: PASS
CONTENT-HASH: 2579438e22a86fc5

## Blocking

## Polish
- inquiry.json ennuste-1, figure fy6-8/opt-line-down — the correct option's figure is called "uuden AA-pariston" graph, but its points run from about 1,45 V to about 0,9 V (slope about −0,3 V/A, intercept about 1,5 V). The feedback and the sim give E = 1,60 V and 0,20 V per ampere. It is an illustration, not an error — draw it with 1,60 − 0,20·I, or drop "uuden AA-pariston" from its alt text.
- assets/sims/fy6/fy6-8/sim.js graph() / inquiry.json simulaatio.howto — the howto says the fitted line "on jatkettu akseleille", but Imax = 4 A. For the new cell (I_k = 8 A), two new cells in parallel (16 A) and two in series (8 A), the line stops at the right edge and never meets the I axis. Say "jatkettu kohti akseleita", or say that I_k is calculated as E : R_s when the line leaves the plot.
- inquiry.json koe-1 solution "Vastaus" — "kaksi merkitsevää numeroa, koska jännitteiden erotuksessa 0,19 V on kaksi". The readings have three decimals, so the difference is 0,191 V. Give another reason for the rounding.
- inquiry.json siirto solution "Järkevyys" — "kuten käynnistysmoottorilla kuuluukin olla" checks nothing. Compare instead with the text's "satojen ampeerien".
- inquiry.json tarkistus-3 model — "Kumpaankin sisäiseen resistanssiin jää siksi vain puolet jännitteestä" leaves out what it is half of. Add "kuin yhdellä paristolla samalla virralla".

## Checked
- I recomputed every number in one script: koe-1/2/3 values for R = 1, 2, 4, 8 Ω; R_s = 0,2006 Ω and the mistake values 1,0 and 1,2; parallel 1,455 V and series 2,286 V; worked example 0,3625 A, 0,3586 Ω, 4,406 A; virhe 0,667 A, 8,0 V; siirto 10,44 V, ratio 0,69, 1050 A; kertaus 4,58 A; exit ticket 5,0 A; pysähdy 0,20 V and 12 A. All agree.
- The least-squares fit of the check-graph points is exactly U = 9,0 V − 2,0 Ω·I; (1,5 A; 6,0 V) lies on the line.
- The ui-graph figure, said to be to scale: pixel coordinates check E = 1,50 V, I_k = 5,0 A and ΔU = 0,60 V over ΔI = 2,0 A.
- Model diagram: current goes − to + inside the cell and + to − outside, and the plate polarities are right. The potential diagram and the series/parallel figure (2E, 2R_s; E, R_s/2) match the text.
- sim.js implements I = E/(R+R_s), U = E − R_s I and the cell groups, with the glow per cell at I/2 in parallel. The voltmeter is on the battery side of the switch, so an open switch gives U = E. The model box states the limits.
- Each experiment locks everything except its varied parameter. The R values are on the 0,5 Ω slider grid, and simState gives I and U.
- Each prediction, check and error-spotting item has exactly one correct option, and each distractor's feedback names the right physics.
- Physics checked: reversed cell (a 2E reduction); unequal cells in parallel; energy goes "sisäenergiaksi"; 21700 and 18650 sizes; magnitudes for the car battery and the AA cell.
- Scope: terminal voltage, short circuit, and series and parallel cells are all in the slot's täsmennys. There is no later-course physics.
- Hash 2579438e22a86fc5 was the same at the start and the end.
