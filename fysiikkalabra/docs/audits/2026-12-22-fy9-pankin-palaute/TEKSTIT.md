# 88.2, vaihe 1: FY9:n tehtäväpankin virhepalaute, ehdotettavat tekstit (2026-12-22)

Vain ehdotus: mitään sisältöä tai sivua ei ole muutettu. Tekstit hyväksyy opettaja.

## Lähtötilanne (`main`)

- Pankin **kaikilla 237 numerotehtävällä on jo virhepalaute** kolmella kielellä (`mistakes`): 213:lla kaksi, 3:lla kolme ja **21:llä vain yksi**.
- Tämä ehdotus lisää toisen (joissakin kolmannen) vihjeen noihin yhden vihjeen tehtäviin: **24 uutta virhearvoa 20 tehtävään**, aihejaksot energia, kaasut, kokeellisuus, lämpö ja mittaaminen.
- Pois jäi `fy9-energia p-2`: selvää toista tyypillistä virhettä ei ole.
- Kahden tai kolmen vihjeen tehtäviä (216) ei käyty läpi.
- Suunnitelman kohdan 88.2 varsinainen työ (pankin palautteen näyttäminen FY1–FY8:n tehtävissä **viittauksena**, ilman uutta tekstiä; kohta 2.2) on **tekemättä** eikä kuulu tähän.

## Miten arvot on tarkistettu

Arvot on laskettu koodilla. Jokainen on ajettu sivun tarkistimen (`templates/virhe.js` `flJudge`) läpi: tulos on "väärin" (ei "oikein" eikä "lähellä"), joten vihje voi näkyä. Arvo ei myöskään osu saman tehtävän toisen virhearvon ikkunaan (`inquiry.js`: tehtävän suhteellinen toleranssi). Arvot on näytetty enintään neljällä merkitsevällä numerolla. Selaimessa ei ole ajettu, eikä tieteellistä tai pedagogista katselmointia ole tehty.

## Vihjeet

| Tehtävä (fy9-) | Oikea vastaus | Virhearvo | Laskutapa | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| energia p-8 | 120 W | 0,008333 | $t/\Delta E = 5{,}0/600$ | Jako on väärin päin. Teho kertoo, kuinka paljon energiaa muuntuu yhdessä sekunnissa. | The division is the wrong way round. Power tells how much energy is converted in one second. | Jaoit väärin päin. Teho kertoo, paljonko energiaa muuttuu yhdessä sekunnissa. |
| energia p-13 | 9 MJ | 9000000 | $2{,}5\cdot1000\cdot3600$ | Annoit energian jouleina. Vastaus pyydettiin megajouleina. | You gave the energy in joules. The answer was asked for in megajoules. | Annoit energian jouleina. Vastaus pitää antaa megajouleina. |
| energia p-22 | 1,8 MJ | 0,5 | $2{,}0\,\mathrm{kW}\cdot0{,}25\,\mathrm{h}$ | Laskit energian kilowattitunteina. Muunna se vielä megajouleiksi. | You calculated the energy in kilowatt-hours. Convert it to megajoules. | Laskit energian kilowattitunteina. Muuta se vielä megajouleiksi. |
| energia p-22 | 1,8 MJ | 1800000 | $2000\cdot900$ | Annoit energian jouleina. Vastaus pyydettiin megajouleina. | You gave the energy in joules. The answer was asked for in megajoules. | Annoit energian jouleina. Vastaus pitää antaa megajouleina. |
| energia p-23 | 2,7 MJ | 2700000 | $0{,}75\cdot1000\cdot3600$ | Annoit energian jouleina. Vastaus pyydettiin megajouleina. | You gave the energy in joules. The answer was asked for in megajoules. | Annoit energian jouleina. Vastaus pitää antaa megajouleina. |
| energia p-28 | 1,5 kW | 1472 | $mgh/t$ watteina | Annoit tehon watteina. Vastaus pyydettiin kilowatteina. | You gave the power in watts. The answer was asked for in kilowatts. | Annoit tehon watteina. Vastaus pitää antaa kilowatteina. |
| energia p-28 | 1,5 kW | 0,15 | $mh/t$ (ilman $g$:tä) | Nostovoima on kuorman paino, ei sen massa. Mikä puuttuu työn lausekkeesta? | The lifting force is the weight of the load, not its mass. What is missing from the expression for work? | Nostovoima on kuorman paino, ei massa. Mikä puuttuu työn kaavasta? |
| kaasut p-4 | 346,25 kPa | 346250 | $p_0+\rho gh$ pascaleina | Annoit paineen pascaleina. Vastaus pyydettiin kilopascaleina. | You gave the pressure in pascals. The answer was asked for in kilopascals. | Annoit paineen pascaleina. Vastaus pitää antaa kilopascaleina. |
| kaasut p-4 | 346,25 kPa | 126 | $p_0+\rho h$ (ilman $g$:tä) | Tarkista hydrostaattisen paineen lauseke $\rho g h$. Yksi tekijä puuttuu. | Check the expression $\rho g h$ for hydrostatic pressure. One factor is missing. | Tarkista kaava $\rho g h$. Yksi luku puuttuu laskusta. |
| kaasut p-8 | 40 kPa | 250 | $100\cdot50/20$ (suoraan verrannollinen) | Laskit niin, että paine kasvaa tilavuuden kasvaessa. Katso kuvasta, mihin suuntaan paine muuttuu. | You calculated as if pressure increased with volume. Check in the figure which way the pressure changes. | Laskit niin, että paine kasvaa, kun tilavuus kasvaa. Katso kuvasta, miten paine muuttuu. |
| kaasut p-9 | 160 kPa | 90 | $120\cdot300/400$ (kääntäen verrannollinen) | Laskit kuin paine pienenisi lämmetessä. Jäykässä astiassa paine on suoraan verrannollinen kelvinlämpötilaan. | You calculated as if pressure fell on heating. In a rigid container pressure is directly proportional to kelvin temperature. | Laskit niin, että paine pienenee, kun kaasu lämpenee. Jäykässä astiassa paine kasvaa samassa suhteessa kuin kelvinlämpötila. |
| kaasut p-9 | 160 kPa | 122,5 | $140\cdot350/400$ (kääntäen verrannollinen) | Laskit kuin paine pienenisi lämmetessä. Jäykässä astiassa paine on suoraan verrannollinen kelvinlämpötilaan. | You calculated as if pressure fell on heating. In a rigid container pressure is directly proportional to kelvin temperature. | Laskit niin, että paine pienenee, kun kaasu lämpenee. Jäykässä astiassa paine kasvaa samassa suhteessa kuin kelvinlämpötila. |
| kokeellisuus p-6 | 0,2 s | 14,4 | keskiarvo | Tämä on aikojen keskiarvo. Kysyttiin epävarmuutta, joka kuvaa tulosten hajontaa. | This is the mean of the times. The question asks for the uncertainty, which describes the spread of the results. | Tämä on aikojen keskiarvo. Kysytään epävarmuutta. Se kertoo, kuinka paljon tulokset vaihtelevat. |
| kokeellisuus p-10 | 40 W | 0,4 | $I/U$ | Jaoit virran jännitteellä. Teho saadaan jännitteen ja virran tulona. | You divided the current by the voltage. Power is the product of voltage and current. | Jaoit virran jännitteellä. Teho saadaan kertomalla jännite ja virta. |
| kokeellisuus p-11 | 7200 J | 4,5 | $t/P$ | Jaoit ajan teholla. Teho kertoo, paljonko energiaa siirtyy joka sekunti. | You divided the time by the power. Power tells how much energy is transferred every second. | Jaoit ajan teholla. Teho kertoo, paljonko energiaa siirtyy joka sekunti. |
| kokeellisuus p-17 | 0,5 mm | 0,05 | sama senttimetreinä | Arvosi näyttää olevan senttimetreinä. Vastaus pyydettiin millimetreinä. | Your value seems to be in centimetres. The answer was asked for in millimetres. | Lukusi näyttää olevan senttimetreinä. Vastaus pitää antaa millimetreinä. |
| kokeellisuus p-22 | 47,5 kPa | -27,5 | $k\theta$ (ilman vakiotermiä $b$) | Käytit vain kulmakerrointa. Suora ei kulje origon kautta, joten lisää paine lämpötilassa $0\,{}^\circ\text{C}$. | You used only the slope. The line does not pass through the origin, so add the pressure at $0\,{}^\circ\text{C}$. | Käytit vain kulmakerrointa. Suora ei mene origon kautta. Lisää paine, joka on lämpötilassa $0\,{}^\circ\text{C}$. |
| lampo p-2 | -196,15 °C | 196,1 | $273{,}15-77$ | Vähennys on väärin päin. Lähde yhtälöstä $T = \theta + 273{,}15$ ja ratkaise $\theta$. | The subtraction is the wrong way round. Start from $T = \theta + 273.15$ and solve for $\theta$. | Vähensit väärin päin. Aloita yhtälöstä $T = \theta + 273{,}15$ ja ratkaise $\theta$. |
| lampo p-24 | 36 °C | 44 | massat vaihtaneet paikkaa | Massat näyttävät vaihtaneen paikkaa. Tarkista, kumpi massa kuuluu kuumalle vedelle. | The masses seem to be swapped. Check which mass belongs to the hot water. | Massat ovat vaihtaneet paikkaa. Tarkista, kumpi massa on kuumaa vettä. |
| mittaaminen p-2 | 2,41 s | 3,013 | summa $/4$ | Tarkista, kuinka monella luvulla jaat. Montako mittaustulosta on? | Check the number you divide by. Count the measurements. | Tarkista, millä luvulla jaat. Laske, montako mittausta on. |
| mittaaminen p-7 | 10 m/s | 36000 | $36\cdot1000$ | Muunsit vain kilometrit metreiksi. Muunna myös tunti sekunneiksi. | You converted only kilometres to metres. Convert the hour to seconds too. | Muutit vain kilometrit metreiksi. Muuta myös tunti sekunneiksi. |
| mittaaminen p-9 | 11,6 cm | 116 | sama millimetreinä | Arvosi näyttää olevan millimetreinä. Vastaus pyydettiin senttimetreinä. | Your value seems to be in millimetres. The answer was asked for in centimetres. | Lukusi näyttää olevan millimetreinä. Vastaus pitää antaa senttimetreinä. |
| mittaaminen p-10 | 10 cm³ | 40 | alkulukema | Tämä on veden tilavuus ennen upotusta. Kappaleen tilavuus näkyy siitä, paljonko pinta nousee. | This is the volume of water before the object was lowered in. The object's volume shows in how much the level rises. | Tämä on veden tilavuus ennen kuin kappale laitettiin veteen. Katso, paljonko vedenpinta nousee. |
| mittaaminen p-19 | 1,5 % | 0,01463 | $\Delta x/\bar x$ ilman $\cdot100$ | Annoit suhteen desimaalilukuna. Vastaus pyydettiin prosentteina. | You gave the ratio as a decimal. The answer was asked for in per cent. | Annoit suhteen desimaalilukuna. Vastaus pitää antaa prosentteina. |

## Avoimet kysymykset

1. Lisätäänkö nämä pankkiin? **Suositus: kyllä**, kehitystauon sallimana pedagogiikan korjauksena (rivi 76), tekstien hyväksynnän ja science- ja pedagogy-katselmoinnin jälkeen.
2. Tehdäänkö lisäksi suunnitelman mukainen 88.2 (viittaukset FY1–FY8:aan)? **Suositus: kyllä**, omana PR:nään, kun #1736 (86.8) on mainissa.
