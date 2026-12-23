VERDICT: FAIL
CONTENT-HASH: ce1bf2eeeaa0a2c8

## Blocking
- exercises.json:12 — A (mechanism, consistency): L1-01 feedback for 81.1 calls it the part that stops ("pysähtyvä osa"). Gamma photons do not stop as alpha and beta particles do. The 81.1 % is what leaves the narrow beam, absorbed or scattered, and by the lesson's own ranges Compton scattering is the most common interaction in lead at 1.25 MeV, so many of these photons travel on. The lesson and this set's beta/gamma task (line 329) separate stopping from attenuation. — Write e.g. "Tämä on säteestä poistuva osa. Kumpaa kysyttiin?"
- exercises.json:42 — A (mechanism, consistency): L1-04 feedback for 92.33 calls it the part that stays in the water ("veteen jäävä osa"). It is the part removed from the narrow beam. In water most interactions are Compton scattering, and a scattered photon can leave the water in another direction. — Same wording as above.

## Polish

## Checked
- Hash ce1bf2eeeaa0a2c8 at the start and the end. Only the diff since the passed version was judged: nine new `mistakes` in six tasks. Answers, units and tolerances are unchanged.
- All nine values recomputed from the task texts: 100 - 18.896 = 81.104; 18/8 = 2.25; 100 - 7.675 = 92.325; 1215/0.75 = 1620; 1215 - 90 = 1125; 1260/180 = 7.0; lead only 28.358; concrete only 2.859; sum 31.217. All agree.
- The six answers recomputed: 18.9 %, 6.0 mm, 7.67 %, 1530 per min, 6.60 1/s, 0.811 %.
- No 2 % band of a mistake overlaps another mistake or the answer.
- The answer check (`flJudge` in templates/virhe.js) gives "no", not "close", for all nine, so each feedback can show, also 1620 against 1530 and 7 against 6.6.
- L1-03, L1-07 and L2-01 feedback names the error that gives the number.
- L2-02: 28.36 is the lead alone (the concrete still follows), 2.859 the concrete alone (the lead comes first), 31.22 the sum of the shares; each feedback fits its value.
- No feedback gives the answer away.
