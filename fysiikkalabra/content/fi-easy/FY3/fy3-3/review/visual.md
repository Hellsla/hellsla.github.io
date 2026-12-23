VERDICT: PASS
CONTENT-HASH: 51b86036523c51e3

## Blocking
(none)

## Polish
- [Minor] content/fi-easy/FY3/fy3-3/inquiry.json, ennusteen 2 väärän vastauksen palaute — "hiukkaset liikkuvat samalla nopeudella" voi nyt tarkoittaa, että kaikilla on sama nopeus, vaikka mallin oletusten mukaan nopeudet ovat eri suuret. Korjaus: "Pienemmässä astiassa hiukkaset liikkuvat yhtä nopeasti kuin ennen."
- [Minor] sim canvas at 360 and 390 px — the thermometer's value ("300 K") drops into the histogram panel, far from the bulb, and reads as a histogram caption. Fix: keep it above the panel, directly under the bulb.
- [Minor] sim histogram — y-akselin otsikko "lukumäärä" ei sano, minkä lukumäärä. Korjaus: "hiukkasten lukumäärä".
- [Minor] sim canvas — the histogram has no text equivalent (the readout gives only the mean speed). Korjaus: yksi virke mallin oletuksiin tai kankaan kuvaukseen: "Kun lämpötila nousee, jakauma levenee ja siirtyy oikealle."

## Checked
- Delta: histogram, mean-speed mark, different particle speeds, model text.
- Own captures of #sim at 360, 390 and 1280 px in five states (300 K/1,0; 100 K/0,5; 600 K/2,0; 600 K/0,5; 100 K/2,0 dm³): bars stay under 30, axes, ticks and Finnish labels read, nothing clipped or overlapping, no page errors or horizontal overflow.
- The mean mark agrees with the readout and moves with T; the shape does not change with V.
- Opened "Mallin oletukset", lab-1280 and exp-exp-2-390-1.
- Not opened: theory, figures, example, exercises (untouched by the diff).

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 4
