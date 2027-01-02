# KE1-rutiinit: pedagoginen katselmus, 2. kierros (ehdotus, ei sivua)

VERDICT: FAIL (valinta, vaikeustaso ja palautteet ovat hyvät; kolme rajattua korjausta ennen pohjia)

## Ensimmäisen kierroksen pakolliset
Kaikki viisi on korjattu: helium-tapaus (pohja 4 viittaa lähimpään jalokaasuun, vihjeet poistettu), pohja jaettu kahtia (3 ja 4), kidevesikerroin on $x$, laimennus on siirretty ideoihin ja suomen korjaukset on tehty.

## Pakko korjata
1. **Pohja 7 A: vastausta ei voi kirjoittaa puhelimella.** `templates/rutiini.js` antaa kentälle `inputmode="decimal"`, jonka näppäimistössä ei ole merkkiä e, ^ eikä ·. Ehdotettu ohje ”Voit kirjoittaa esimerkiksi 2,71e23” ei siis auta. Lisää yhteiseen muutokseen tekstinäppäimistö näille pohjille (tai kenttä, jossa $\cdot10^{23}$ on valmiina yksikön paikalla) ja kirjoita syöttöohje tehtävään varmana, ei muodossa ”voi sanoa”.
2. **Pohja 8, esimerkki 2: välivaihe puuttuu.** Rivi $n(\ce{MgSO4.7H2O}) = 18{,}5\,\text{g} / 246{,}482\,\text{g/mol}$ päättyy ilman tulosta, ja seuraavalle riville ilmestyy $0{,}07506\,\text{mol}$. Lisää $\approx 0{,}07506\,\text{mol}$ ja tarkista `laske.py`.
3. **Pohja 3: vastaus on useimmiten 10.** Viidellä ionilla kahdeksasta ($\ce{O^2-}$, $\ce{F-}$, $\ce{Na+}$, $\ce{Mg^2+}$, $\ce{Al^3+}$) vastaus on 10, joten opiskelija voi arvata laskematta. Lisää ioneja, joilla vastaus on muu, esim. $\ce{Ca^2+}$, $\ce{Br-}$, $\ce{Ba^2+}$, $\ce{Fe^2+}$, $\ce{Fe^3+}$, $\ce{Zn^2+}$.

## Suositukset
- Pohja 10 B: ”Liuokseen on liuotettu” → ”Veteen on liuotettu $m$ g ainetta X, ja liuosta on $V$ l.”
- Pohja 11: nimeä aine kysymyksessä (”Kuinka monta grammaa natriumkloridia tarvitaan?”) ja poista toisto ”Ilmoita vastaus grammoina”.
- Pohja 12 B: ”liuotin on kulkenut $s_\text{l}$ cm” → ”liuotinrintama on kulkenut lähtöviivalta …”.
- Pohja 6: järkevyyslause sopii vain A:han; B:lle oma (alle 1 mol → massa pienempi kuin moolimassan lukuarvo grammoina).
- Pohja 8: luku ke1-7 sanoo ”kidevettä sisältävä aine”; käytä samaa ilmausta kuin ”kidevedellinen” tai selitä se kerran.
- Pohjat 5–8 ja 10–11: atomimassat haetaan jaksollisesta järjestelmästä, kuten luvun tehtävissä. Varmista, että se on sivulta helposti saatavilla.

## Tarkistettu
Kaikkien 12 pohjan tehtävänannot, esimerkit, mallirungot ja virhepalautteet; vertailu luvun ke1-7 moolimassojen esitykseen; vastauskentän toteutus. Opiskelija harjoittelee oikeita kertaustaitoja, ja palautteet nimeävät virheen ja seuraavan askeleen ilman vihjelaatikkoakin.

---

## Uusintatarkistus (sama kierros)

VERDICT: FAIL (yksi yhden rivin korjaus; muu on kunnossa)

### Korjattu
- Pohja 7 A: syöttöohje on aina tehtävässä, ja tekstinäppäimistö on lisätty README:n yhteiseen muutokseen.
- Pohja 8, esimerkki 2: välitulos $\approx 0{,}07506\,\text{mol}$ on lisätty.
- Pohja 3: 14 ionia, vastaus 10 enää viidessä. Uudet virhearvot erottuvat vastauksista.
- Suositukset pohjiin 6, 8, 10, 11 ja 12 on tehty.

### Pakko korjata
1. **Pohja 7 A: syöttöohje paljastaa vastauksen.** Ohjeen malliluku 2,71e23 on täsmälleen esimerkin 1 vastaus ($0{,}450\,\text{mol}$ vettä), ja arvottuna sama käy riveillä, joilla $n \approx 0{,}45\,\text{mol}$. Vaihda malliluku vastausalueen ulkopuolelle: ”Kirjoita vastaus muodossa 4,5e30, missä e30 tarkoittaa $\cdot 10^{30}$.” Tee muutos tiedoston `ehdotukset.md` riville ”Vastaus”, esimerkkeihin 1 ja 2, `laske.py`-tiedostoon ja README:n näppäimistökohtaan. Kun tämä on tehty, arvioni on PASS.

---

## Nykyisen version tarkistus

VERDICT: PASS

- Pohja 7 A: syöttöohjeen malliluku $4{,}50\cdot 10^{20}$ on vastausalueen ulkopuolella, joten ohje ei enää paljasta vastausta. Ohje on selvä, ja se on sama ehdotuksessa, esimerkeissä ja `laske.py`-tiedostossa; README kuvaa näppäimistömuutoksen.
- Pohja 3: $\ce{Ca^2+}$ on poistettu. Ioneja on 13, ja vastaus on 10 viidessä, joten arvaaminen ei riitä.

Avoimia pakollisia korjauksia ei ole.
