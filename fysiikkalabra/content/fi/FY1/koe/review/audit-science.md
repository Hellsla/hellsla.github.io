VERDICT: FAIL
CONTENT-HASH: 7fc2701040caaff2

## Blocking
1. **B (arvioinnin oikeellisuus), fy1-k7 a, 4. kriteeri (tasks.json) ja sen mallivastaus.** Tehtävä pyytää suunnittelemaan mittauksen "niin, että poikkeava tulos huomataan". Kriteeri antaa pisteen vain, jos mitataan usealla arkkimäärällä ja käytetään kuvaajan kulmakerrointa. Saman pinon paksuuden toistaminen esimerkiksi viisi kertaa ja tulosten vertaaminen täyttää pyynnön yhtä hyvin (näin tehdään itse kokeen tehtävässä fy1-k4), mutta oikea vastaus menettää pisteen. Tehtävällä ei ole kohtaa "Hyväksytään myös". Korjaus: lisää kriteeriin esimerkiksi "Myös saman pinon mittaaminen useita kertoja ja tulosten vertaaminen hyväksytään" ja sama ratkaisuun kohtaan `### Hyväksytään myös`.

## Polish
- fy1-k2 b, Kuvaajan lukeminen: "Ne ovat suoran pisteitä, eivät mittauspisteitä" ei pidä paikkaansa pisteestä (0 min; 15,0 cm), joka on myös taulukon ensimmäinen mittaus. Esimerkiksi: "Pisteet luetaan suoralta, ei taulukosta."
- fy1-k2 d: "yli kaksi kertaa mittausaikaa pidemmälle" on monitulkintainen. Ennuste on hetkellä 110 min eli noin 2,2-kertaisen mittausajan kohdalla, 60 min mittausalueen ulkopuolella.
- fy1-k4 a, 2. kriteeri: tehtävä ei pyydä erikseen virheen todennäköistä syytä. Lisää tehtävään esimerkiksi "Mistä poikkeama voi johtua?"
- fy1-k7 d, viimeinen kriteeri: tehtävä pyytää vain vertaamaan, mutta tarkenne sisältää myös syyn (ilma kuitujen välissä).

## Checked
- Luettu kokonaan packet-science.md, rivit 1–350, 351–750, 751–1150 ja 1151–1580 (loppuun), sekä docs/physics-guardrails.md. Tiiviste sama alussa ja lopussa.
- Kaikki vastaukset laskettu omalla skriptillä tehtävien tiedoista: k1 f–j; k2 0,118 cm/min ja 110 min (sovitus 0,1174); k3 642,9 s, 2057 m, ääriarvot 1800 m ja 2354 m, 13,5 %; k4 14,22 s, (1,42 ± 0,03) s, 11,8 heilahdusta; k5 7,68 sekä 7,11–8,35 g/cm³; k6 9,68 ja 9,71 m/s², 42 km/h; k7 (102 ± 2) µm, 784 kg/m³. Kaikki täsmäävät.
- k1: jokaisessa kohdassa täsmälleen yksi oikea vaihtoehto, lausekkeiden yksiköt ja väärien vaihtoehtojen perustelut oikein.
- Mallit ja ehdot (tasainen liike, v = gt ilman ilmanvastusta, ekstrapolointi, origon kautta kulkeva suora), virhelajit ja poikkeavan tuloksen käsittely ohjeiden mukaiset. Suodattimen aineisto on fysikaalisesti uskottava.
- Pistesummat 20 + 4·15 + 2·20, kriteerien summat, merkitsevät numerot, laajuus (ei myöhempien kurssien fysiikkaa) ja keksittyjen aineistojen merkinnät kunnossa.
- Kuvaajien luvut tarkistettu figures.py:n koodista, ei kuvakaappauksista.
