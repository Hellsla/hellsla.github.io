VERDICT: PASS
Unit fy9-sahkokentta, English kalvot.json (15 slides), science review.

## Blocking
None (no A or B findings).

## Recomputed
- Flash: Q = 150e-6 F * 300 V = 0.045 C = 45 mC; W = 6.75 J (shown 6.8 J); P = 6.75 J / 1.5e-3 s = 4.5 kW. All match.
- Spark: U = 3 MV/m * 3 mm = 9 kV; Q = 100 pF * 9 kV = 0.9 uC; W = 4.05 mJ (shown 4 mJ). All match, also unit.md and teacher.md.
- Inverse square: tripled distance 1/9, doubled 1/4; graph points (1, 1) and (2, 0.25) correct.

## Checked
- Prediction: only "Zero" is correct. Force directions correct in kalvo/voima, voima-q, levyt (200 V plate on top, field down, proton down, electron up).
- Conditions present: U = Ed uniform field; 1/2 mv^2 = |Q|U from rest; uniform-field estimate for the spark.
- Capacitor: connected U / disconnected Q constant; energy triangle; other half to internal energy of the wires.
- LED series resistor, fuse / residual current device, I = U/R agree with unit.md.
- Recognition chart: order "disconnected or connected?" matches "Q or U".
- Sim fy6-13 (code read and default-state screenshot; not operated in a browser): it has the plate distance (1.0-10.0 mm) and the Source select connected/disconnected. From the defaults, disconnecting keeps Q = 88.5 nC, and 2.0 -> 10.0 mm raises U from 1.00 to 5.00 kV with E = 0.50 MV/m, so no breakdown. Connected, U stays 1.00 kV. Title and notes match.
- Translation compared slide by slide with the Finnish, notes and figure labels included: same meaning, decimal points correct.

## Polish (optional, none changes the physics)
- polish | kondensaattori | "**Connected** to the source: the voltage stays." | "**Connected** to the source: the voltage stays the same."
- polish | kondensaattori | "**Disconnected:** the charge stays." | "**Disconnected:** the charge stays the same."
- polish | kooste | "**Capacitor:** connected $U$, disconnected $Q$ stays." | "**Capacitor:** connected, $U$ stays the same; disconnected, $Q$ does."
