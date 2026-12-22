VERDICT: PASS
CONTENT-HASH: 5fe321420028213a

## Blocking
None.

## Polish
- exercises.json fy3-14-L3-04: toleranssin muutos ei vaikuta. templates/virhe.js judgeNumber hyväksyy suurimman arvoista 2 %, tehtävän toleranssi ja puoli yksikköä, joten 331 (a-kohdan mittaus 1) kelpaa yhä c-kohdan vastaukseksi (ajettu flJudge). Hylkäys vaatii mittausaineiston muutoksen, esim. mittauksen 1 loppulämpötila 8,4 °C antaa noin 327 kJ/kg ("Lähellä"); päivitä ratkaisu ja answers.py kaikissa kolmessa kielessä. Varsinainen virhearvo 373 hylätään jo.
- solutions.md fy3-14-L3-03 Kaava: lämpömääriä selittävä kappale on johdon jälkeen ja päättyy ilman pistettä; siirrä se ennen kaavaa ja lisää piste.

## Checked
- Delta: tolerance 0.005; effective acceptance unchanged (335, 340 accepted; 373 rejected), so no student is newly rejected.
- L3-04 solution gives 331, 373 and 335 consistently.
- Captures not opened.
