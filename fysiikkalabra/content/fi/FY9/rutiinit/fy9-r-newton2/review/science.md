VERDICT: FAIL
CONTENT-HASH: 938051f8f438a327

## Blocking
1. **(B, en and fi-easy) n2-f step 7 makes a claim that is false for the juoksija context.** en says "The net force is small compared with the weight of the same mass, because the acceleration is much smaller than $g$", and fi-easy says "…koska kiihtyvyys on paljon pienempi kuin $g$". In juoksija rows ak goes up to 4.00 m/s² (0.41 g), so ΣF is about 40 % of the weight. That is neither "small" nor "much smaller than g". fi says it conditionally ("kun …"), so the three languages also disagree. Fix: either remove the sentence or make it true for every context, e.g. "Kokonaisvoima on pienempi kuin saman massan paino, koska kiihtyvyys on pienempi kuin $g$" (as n2-kn does), in all three languages.

## Polish
- fi n2-f and n2-kn step 2: "kappaleen kokonaisvoima" reads better as "kappaleeseen vaikuttava kokonaisvoima" (en already says "net force on an object").
- fi-easy step 7 heading `**Onko järkevä?.**` has a stray full stop.

## Checked
- I recomputed all 27 hand-computed tests with my own script (t→kg, kN = N/1000, round half up to 3 sn): all agree, including the boundaries 73.0·1.45 → 106 N, 0.900 t·1.10 → 0.990 kN, 131 t·0.270 → 35.4 kN and 95.0/1.30 → 73.1 kg.
- All 1200 packet rows: the answers agree with ΣF = ma, a = ΣF/m, m = ΣF/a. Every error value agrees with its formula on the shown numbers (within 0.6 %). The kN errors are right: ei-kn = N value, t-kg = tonne taken as kg. Each feedback names its mistake and none gives the number.
- Newton's II law is stated with the net force (ΣF), "kaikkien kappaleeseen vaikuttavien voimien summa", and the contexts give the net force "liikkeen suuntaan". The direction is clear.
- Realism: trolley 12–40 kg at 0.2–1.5 m/s² (n2-a up to 4.0 m/s²: brisk but possible), cyclist 60–100 kg at 0.3–2.0 m/s², sprinter 50–90 kg at 1–4 m/s², car 0.9–2 t at 1–4 m/s², lorry 10–30 t at 0.5–1.5 m/s², train 100–400 t at 0.1–0.5 m/s². All plausible. n2-a "Arkipäivän kiihtyvyys on selvästi pienempi kuin g" holds (max 3.99 m/s²), and n2-kn "pienempi kuin paino" holds (max 4 m/s²).
- Texts: seven steps, the same contexts and placeholders in fi, en and fi-easy, numbers with units in LaTeX, the situation first and the question last. `rutiini_sivu.py check` is ok.
