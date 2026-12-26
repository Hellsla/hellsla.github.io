# Vastusten sarja- ja rinnankytkennät

> **Miksi** vanhan jouluvalosarjan kaikki lamput sammuvat, kun yksi lamppu menee rikki? Miksi kotona lattiavalaisin palaa edelleen, vaikka pöytävalaisin sammutetaan?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: olohuone talvi-iltana. Ikkunan yläreunassa roikkuu vanha jouluvalosarja. Sen kaikki lamput ovat pimeinä, koska yksi lamppu on rikki ja roikkuu irti kannastaan. Saman jatkojohdon pistorasioihin kytketyt lattiavalaisin ja pöytävalaisin palavat kirkkaasti." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy6/fy6-4-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus
Virtapiirissä on usein useampi kuin yksi vastus tai lamppu. Kaksi vastusta voidaan kytkeä paristoon kahdella tavalla. Ne voivat olla peräkkäin samassa silmukassa eli sarjassa. Ne voivat myös olla eri haaroissa samojen kahden pisteen välissä eli rinnan. Kytkentätapa ratkaisee, miten virta ja jännite jakautuvat vastusten kesken. Se ratkaisee myös, kuinka suuri virta paristosta lähtee. Tässä luvussa paristo on ihanteellinen. Ihanteellisen pariston napojen välinen jännite ei riipu virrasta. Johtimien resistanssi jätetään huomiotta.

### Sarjaankytkentä
Sarjaankytkennässä vastukset ovat peräkkäin. Varauksilla on vain yksi reitti. Siksi sama virta $I$ kulkee jokaisen vastuksen läpi. Virta ei kulu vastuksessa: varausta ei katoa eikä kasaannu mihinkään piirin kohtaan. Vastuksen jännite kertoo, kuinka paljon sähköenergiaa muuttuu siinä vastuksen sisäenergiaksi jokaista varausyksikköä kohti. Sisäenergia siirtyy lämpönä ympäristöön. Pariston jännite jakautuu vastusten kesken, $U = U_1 + U_2$. Ohmin lain mukaan $U_1 = R_1 I$ ja $U_2 = R_2 I$. Suuremman resistanssin yli on siis suurempi jännite.

<svg data-fig="series" viewBox="0 0 600 344" role="img" aria-label="Kytkentäkaavio, ei mittakaavassa: paristo ja kaksi vastusta R1 ja R2 sarjassa samassa silmukassa. Violetit virtanuolet kulkevat pariston plusnavasta vastusten R1 ja R2 kautta takaisin miinusnapaan. Jokaisen nuolen merkintä on sama I. Sinisillä hakasilla merkityt jännitteet U1 ja U2 ovat vastusten yli. Pariston jännite on U." style="max-width:100%;font-size:24px">
  <image href="pics/fy6/fy6-4-series.webp" x="0" y="0" width="600" height="355" preserveAspectRatio="none"/>
  <foreignObject x="30" y="143.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$+$</div></foreignObject>
  <foreignObject x="30" y="187.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$-$</div></foreignObject>
  <foreignObject x="126" y="165.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U$</div></foreignObject>
  <foreignObject x="229.5" y="39.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R_1$</div></foreignObject>
  <foreignObject x="229.5" y="137.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$U_1$</div></foreignObject>
  <foreignObject x="389.5" y="39.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R_2$</div></foreignObject>
  <foreignObject x="389.5" y="137.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$U_2$</div></foreignObject>
  <foreignObject x="138" y="37.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="316" y="37.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="556" y="165.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="296" y="289.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="233.5" y="171.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$\text{sama virta } I$</div></foreignObject>
</svg>

Sarjaan kytketty komponentti voi katketa. Esimerkiksi lampun hehkulanka voi palaa poikki. Silloin ainoa reitti aukeaa, ja virta lakkaa kulkemasta koko piirissä. Siksi vanhanmallisen jouluvalosarjan kaikki lamput sammuvat, kun yksi niistä menee rikki.

```pysahdy
Sarjaan kytketyistä vastuksista ensimmäisen läpi kulkee $0{,}20\,\text{A}$. Kuinka suuri virta kulkee toisen vastuksen läpi? Miksi?
---
Yhtä suuri, $0{,}20\,\text{A}$. Kulkureittejä on vain yksi. Varausta ei katoa eikä kasaannu mihinkään.
```

### Rinnankytkentä
Rinnankytkennässä vastukset ovat eri haaroissa samojen kahden haarautumispisteen välissä. Kummankin haaran päät on yhdistetty johtimilla pariston napoihin. Siksi kummankin vastuksen yli on sama jännite $U$. Haarautumispisteessä virta jakautuu. Toisessa haarautumispisteessä haaravirrat yhdistyvät taas. Paristosta lähtevä virta on haaravirtojen summa, $I = I_1 + I_2$. Ohmin lain mukaan haaravirta on $I_1 = U : R_1$. Pienemmän resistanssin haarassa kulkee siis suurempi virta.

<svg data-fig="parallel" viewBox="0 0 600 404" role="img" aria-label="Kytkentäkaavio, ei mittakaavassa: paristo ja kaksi vastusta R1 ja R2 rinnan. Pariston plusnavasta lähtevä virta I jakautuu haarautumispisteessä kahteen haaraan. Haaroissa kulkevat virrat I1 ja I2. Virrat yhdistyvät taas toisessa haarautumispisteessä. Kummankin vastuksen yli on sama jännite U kuin pariston napojen välillä." style="max-width:100%;font-size:24px">
  <path d="M86,182 L86,86 L476,86 L476,306 L86,306 L86,210" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M236,86 L236,196 L476,196" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <rect x="56" y="182" width="60" height="28" fill="#ffffff"/>
  <line x1="58" y1="188" x2="114" y2="188" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="73" y1="204" x2="99" y2="204" stroke="#1f2933" stroke-width="8" stroke-linecap="butt"/>
  <foreignObject x="30" y="159.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$+$</div></foreignObject>
  <foreignObject x="30" y="203.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$-$</div></foreignObject>
  <foreignObject x="126" y="181.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U$</div></foreignObject>
  <circle cx="236" cy="86" r="5.5" fill="#1f2933"/>
  <circle cx="476" cy="196" r="5.5" fill="#1f2933"/>
  <rect x="318" y="72" width="76" height="28" rx="2" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="339.5" y="33.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R_1$</div></foreignObject>
  <rect x="318" y="182" width="76" height="28" rx="2" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="339.5" y="145.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R_2$</div></foreignObject>
  <line x1="132" y1="70" x2="167" y2="70" stroke="#7048e8" stroke-width="3" stroke-linecap="butt"/>
  <path d="M180,70 L166,76.5 L166,63.5 Z" fill="#7048e8" stroke-linejoin="round"/>
  <foreignObject x="146" y="31.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <line x1="408" y1="70" x2="439" y2="70" stroke="#7048e8" stroke-width="3" stroke-linecap="butt"/>
  <path d="M452,70 L438,76.5 L438,63.5 Z" fill="#7048e8" stroke-linejoin="round"/>
  <foreignObject x="413.5" y="31.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I_1$</div></foreignObject>
  <line x1="408" y1="180" x2="439" y2="180" stroke="#7048e8" stroke-width="3" stroke-linecap="butt"/>
  <path d="M452,180 L438,186.5 L438,173.5 Z" fill="#7048e8" stroke-linejoin="round"/>
  <foreignObject x="413.5" y="141.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I_2$</div></foreignObject>
  <line x1="330" y1="324" x2="295" y2="324" stroke="#7048e8" stroke-width="3" stroke-linecap="butt"/>
  <path d="M282,324 L296,317.5 L296,330.5 Z" fill="#7048e8" stroke-linejoin="round"/>
  <foreignObject x="296" y="333.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="308.5" y="241.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I = I_1 + I_2$</div></foreignObject>
  <foreignObject x="65" y="369.5" width="470" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\text{sama jännite } U \text{ kummankin vastuksen yli}$</div></foreignObject>
</svg>

Uusi rinnakkainen haara ei muuta muiden haarojen virtoja, koska niiden jännite pysyy samana. Haara tuo piiriin lisää reittejä, joten paristosta lähtevä virta kasvaa. Kotien valaisimet ja pistorasiat on kytketty rinnan. Jokainen laite saa saman verkkojännitteen. Yhden laitteen sammuttaminen katkaisee vain sen oman haaran.

<figure class="unit-photo"><img src="pics/fy6/christmas-lights.webp" alt="Talo illalla. Räystäällä, puussa ja pihalla palaa paljon pieniä valoja."><figcaption>Jouluvaloja talon pihalla. Valosarjassa on kymmeniä lamppuja. Kytkentätapa ratkaisee, mitä tapahtuu, kun yksi lamppu rikkoutuu.</figcaption></figure>

### Kokonaisresistanssi
Vastusten kytkennän voi korvata yhdellä vastuksella, josta paristo antaa saman virran. Tämän vastuksen resistanssi on kytkennän kokonaisresistanssi $R$. Sille pätee $U = RI$, missä $I$ on paristosta lähtevä virta. Sarjaankytkennässä varaukset kulkevat jokaisen vastuksen läpi. Kokonaisresistanssi on siksi suurempi kuin yksikään vastuksista. Rinnankytkennässä jokainen haara on uusi reitti. Kokonaisresistanssi on siksi pienempi kuin pienin haarojen resistansseista.

```pysahdy
Vastukset $10\,\Omega$ ja $1000\,\Omega$ kytketään rinnan. Onko kokonaisresistanssi suurempi vai pienempi kuin $10\,\Omega$?
---
Pienempi. Jokainen haara on uusi kulkureitti. Rinnankytkennän kokonaisresistanssi on aina pienempi kuin pienin haarojen resistansseista.
```

## Kaava: Vastusten kokonaisresistanssi
Sarjaankytkennässä jännitteet lasketaan yhteen, $U = U_1 + U_2$. Jokaisessa vastuksessa kulkee sama virta $I$. Kun jännitteet kirjoitetaan Ohmin lain avulla, saadaan $RI = R_1 I + R_2 I$. Virta $I$ supistuu pois. Sarjaan kytkettyjen vastusten kokonaisresistanssi on siis
```kaavat
sarjaan kytkettyjen vastusten kokonaisresistanssi :: R = R_1 + R_2 + R_3 + \dots
```
missä $R$ on kokonaisresistanssi ($\Omega$) ja $R_1$, $R_2$, $R_3$, … ovat vastusten resistanssit ($\Omega$).

Kun $20\,\Omega$:n vastus ja lamppu kytketään sarjaan eli peräkkäin $5{,}0\,\text{V}$:n lähteeseen, niiden läpi kulkee sama virta. Ominaiskäyriltä voi lukea, mikä jännite kummankin yli on tällä virralla. Nämä jännitteet ovat yhteensä $5{,}0\,\text{V}$.

<svg data-fig="ominaiskayrat" viewBox="0 0 600 520" role="img" aria-label="Kuvaaja on mittakaavassa. Siinä on jännite U voltteina virran I funktiona ampeereina. Vastuksen (20 ohmia) ominaiskäyrä on suora, joka kulkee origon kautta. Hehkulampun ominaiskäyrä on kaareva. Vastus ja lamppu on kytketty sarjaan, joten niiden läpi kulkee sama virta, noin 0,18 ampeeria. Virta on merkitty pystysuoralla katkoviivalla. Katkoviivan kohdalta luetaan lampun jännite, noin 1,4 volttia, ja vastuksen jännite, noin 3,6 volttia. Oikealla nämä kaksi jännitettä on pinottu päällekkäin. Yhteensä ne ovat 5,0 volttia eli lähteen jännite." style="max-width:100%;font-size:24px">
  <line x1="176.5" y1="450" x2="176.5" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="273.5" y1="450" x2="273.5" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="370" y1="450" x2="370" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="383.5" x2="370" y2="383.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="316.5" x2="370" y2="316.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="250" x2="370" y2="250" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="183.5" x2="370" y2="183.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="116.5" x2="370" y2="116.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="50" x2="370" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="79" y1="450" x2="384" y2="450" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M396,450 L383,456 L383,444 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="80" y1="451" x2="80" y2="36" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,24 L86,37 L74,37 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="176.5" y1="450" x2="176.5" y2="457" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="154" y="459.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}1$</div></foreignObject>
  <line x1="273.5" y1="450" x2="273.5" y2="457" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="251" y="459.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}2$</div></foreignObject>
  <line x1="370" y1="450" x2="370" y2="457" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="347.5" y="459.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}3$</div></foreignObject>
  <line x1="73" y1="383.5" x2="80" y2="383.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="369" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="73" y1="316.5" x2="80" y2="316.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="302" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="73" y1="250" x2="80" y2="250" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="235.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="73" y1="183.5" x2="80" y2="183.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="169" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="73" y1="116.5" x2="80" y2="116.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="102" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$5$</div></foreignObject>
  <line x1="73" y1="50" x2="80" y2="50" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="35.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$6$</div></foreignObject>
  <foreignObject x="50" y="455.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="402" y="435.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$I\ (\text{A})$</div></foreignObject>
  <foreignObject x="94" y="15.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$U\ (\text{V})$</span></div></foreignObject>
  <polyline points="80,450 82.5,447 84.5,443.5 87,440.5 89.5,437 91.5,434 94,430.5 96.5,427.5 98.5,424 101,421 103.5,418 105.5,414.5 108,411.5 110.5,408 112.5,405 115,401.5 117.5,398.5 119.5,395 122,392 124.5,389 126.5,385.5 129,382.5 131.5,379 133.5,376 136,372.5 138.5,369.5 140.5,366 143,363 145.5,360 147.5,356.5 150,353.5 152.5,350 155,347 157,343.5 159.5,340.5 162,337 164,334 166.5,331 169,327.5 171,324.5 173.5,321 176,318 178,314.5 180.5,311.5 183,308 185,305 187.5,302 190,298.5 192,295.5 194.5,292 197,289 199,285.5 201.5,282.5 204,279 206,276 208.5,273 211,269.5 213,266.5 215.5,263 218,260 220,256.5 222.5,253.5 225,250 227,247 229.5,244 232,240.5 234,237.5 236.5,234 239,231 241,227.5 243.5,224.5 246,221 248,218 250.5,215 253,211.5 255,208.5 257.5,205 260,202 262,198.5 264.5,195.5 267,192 269,189 271.5,186 274,182.5 276,179.5 278.5,176 281,173 283,169.5 285.5,166.5 288,163 290,160 292.5,157 295,153.5 297.5,150.5 299.5,147 302,144 304.5,140.5 306.5,137.5 309,134 311.5,131 313.5,128 316,124.5 318.5,121.5 320.5,118 323,115 325.5,111.5 327.5,108.5 330,105 332.5,102 334.5,99 337,95.5 339.5,92.5 341.5,89 344,86 346.5,82.5 348.5,79.5 351,76 353.5,73 355.5,70 358,66.5 360.5,63.5" fill="none" stroke="#1f2933" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="80,450 81.5,450 83,450 84,449.5 85.5,449.5 87,449.5 88.5,449 90,449 91,449 92.5,448.5 94,448.5 95.5,448.5 97,448 98,448 99.5,447.5 101,447.5 102.5,447 104,447 105,446.5 106.5,446.5 108,446 109.5,446 111,445.5 112,445 113.5,445 115,444.5 116.5,444 118,444 119,443.5 120.5,443 122,442.5 123.5,442.5 125,442 126.5,441.5 127.5,441 129,440.5 130.5,440.5 132,440 133.5,439.5 134.5,439 136,438.5 137.5,438 139,437.5 140.5,437 141.5,436.5 143,436 144.5,435.5 146,435 147.5,434.5 148.5,433.5 150,433 151.5,432.5 153,432 154.5,431.5 155.5,430.5 157,430 158.5,429.5 160,428.5 161.5,428 162.5,427.5 164,426.5 165.5,426 167,425 168.5,424.5 169.5,423.5 171,423 172.5,422 174,421.5 175.5,420.5 176.5,419.5 178,419 179.5,418 181,417 182.5,416.5 183.5,415.5 185,414.5 186.5,413.5 188,412.5 189.5,411.5 190.5,410.5 192,410 193.5,409 195,408 196.5,407 197.5,405.5 199,404.5 200.5,403.5 202,402.5 203.5,401.5 204.5,400.5 206,399.5 207.5,398 209,397 210.5,396 212,394.5 213,393.5 214.5,392.5 216,391 217.5,390 219,388.5 220,387.5 221.5,386 223,385 224.5,383.5 226,382 227,381 228.5,379.5 230,378 231.5,376.5 233,375 234,374 235.5,372.5 237,371 238.5,369.5 240,368 241,366.5 242.5,365 244,363.5 245.5,362 247,360.5 248,358.5 249.5,357 251,355.5 252.5,354 254,352 255,350.5 256.5,349 258,347 259.5,345.5 261,343.5 262,342 263.5,340 265,338.5 266.5,336.5 268,334.5 269,333 270.5,331 272,329 273.5,327 275,325 276,323 277.5,321.5 279,319.5 280.5,317.5 282,315.5 283,313 284.5,311 286,309 287.5,307 289,305 290,303 291.5,300.5 293,298.5 294.5,296.5 296,294 297.5,292 298.5,289.5 300,287.5 301.5,285 303,283 304.5,280.5 305.5,278 307,276 308.5,273.5 310,271 311.5,268.5 312.5,266 314,263.5 315.5,261 317,258.5 318.5,256 319.5,253.5 321,251 322.5,248.5 324,246 325.5,243.5 326.5,240.5 328,238 329.5,235.5 331,232.5 332.5,230 333.5,227 335,224.5 336.5,221.5 338,219 339.5,216 340.5,213 342,210 343.5,207.5 345,204.5 346.5,201.5 347.5,198.5 349,195.5 350.5,192.5 352,189.5 353.5,186.5 354.5,183.5 356,180.5 357.5,177 359,174 360.5,171" fill="none" stroke="#e8590c" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="252" y1="450" x2="252" y2="212.5" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="7 5"/>
  <circle cx="252" cy="212.5" r="7.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <line x1="80" y1="212.5" x2="252" y2="212.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt" stroke-dasharray="7 5"/>
  <circle cx="252" cy="354" r="7.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <line x1="80" y1="354" x2="252" y2="354" stroke="#e8590c" stroke-width="2" stroke-linecap="butt" stroke-dasharray="7 5"/>
  <line x1="80" y1="116.5" x2="540" y2="116.5" stroke="#7048e8" stroke-width="2.5" stroke-linecap="butt" stroke-dasharray="3 5"/>
  <foreignObject x="90" y="82" width="137" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#7048e8">$\text{lähde}\ 5{,}0\,\text{V}$</div></foreignObject>
  <foreignObject x="250.5" y="52" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{vastus}$</div></foreignObject>
  <foreignObject x="362.5" y="212" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$\text{lamppu}$</div></foreignObject>
  <foreignObject x="264" y="412" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$I \approx 0{,}18\,\text{A}$</span></div></foreignObject>
  <rect x="470" y="354" width="44" height="96" fill="#ffc078" stroke="#e8590c" stroke-width="2.5"/>
  <rect x="470" y="116.5" width="44" height="237.5" fill="#dfe3e8" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="370" y1="354" x2="470" y2="354" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="2 6"/>
  <foreignObject x="522" y="387.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$U_\text{L}$</div></foreignObject>
  <foreignObject x="522" y="417.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$1{,}4\,\text{V}$</div></foreignObject>
  <foreignObject x="522" y="221" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U_R$</div></foreignObject>
  <foreignObject x="522" y="251" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$3{,}6\,\text{V}$</div></foreignObject>
  <foreignObject x="457" y="78" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$U_R + U_\text{L}$</div></foreignObject>
  <foreignObject x="438" y="469.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{sarjassa}$</div></foreignObject>
</svg>

Rinnankytkennässä virrat lasketaan yhteen, $I = I_1 + I_2$. Jokaisen vastuksen yli on sama jännite $U$. Kun virrat kirjoitetaan Ohmin lain avulla, saadaan $\tfrac{U}{R} = \tfrac{U}{R_1} + \tfrac{U}{R_2}$. Jännite $U$ supistuu pois. Rinnan kytkettyjen vastusten kokonaisresistanssille pätee
```kaavat
rinnan kytkettyjen vastusten kokonaisresistanssi :: \frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3} + \dots
```
missä $R$ on kokonaisresistanssi ja $R_1$, $R_2$, $R_3$, … ovat haarojen resistanssit. Yhtälöstä saadaan ensin luku $\tfrac{1}{R}$, jonka yksikkö on $\tfrac{1}{\Omega}$. Kokonaisresistanssi on sen käänteisluku. Laskun lopuksi on siis muistettava kääntää. Kahdelle rinnakkaiselle vastukselle yhtälön voi ratkaista valmiiksi:
```latex
R = \frac{R_1 R_2}{R_1 + R_2}
```
Kun kaksi yhtä suurta vastusta kytketään rinnan, kokonaisresistanssi on puolet yhden vastuksen resistanssista.

Kuvaajassa vastus $R_1 = 100\,\Omega$ pysyy samana ja $R_2$ muuttuu. Sarjaankytkennän kokonaisresistanssi kasvaa yhtä paljon kuin $R_2$. Se on aina vähintään $100\,\Omega$. Kun $R_2$ on suurempi kuin nolla, rinnankytkennän kokonaisresistanssi on pienempi kuin kumpikaan vastuksista. Kun $R_2 = 100\,\Omega$, se on $50\,\Omega$.

<svg data-fig="graph" viewBox="0 0 600 352" role="img" aria-label="Kuvaaja mittakaavassa: kokonaisresistanssi R ohmeina vastuksen R2 funktiona, kun toinen vastus R1 on 100 ohmia. Sarjaankytkennän suora nousee 100 ohmista 300 ohmiin, kun R2 kasvaa nollasta 200 ohmiin. Rinnankytkennän käyrä nousee nollasta noin 67 ohmiin. Se pysyy aina 100 ohmin katkoviivan alapuolella. Kohdassa R2 = 100 ohmia se on 50 ohmia." style="max-width:100%;font-size:24px">
  <line x1="192" y1="300" x2="192" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="288" y1="300" x2="288" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="384" y1="300" x2="384" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="480" y1="300" x2="480" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="260.5" x2="480" y2="260.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="221.5" x2="480" y2="221.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="182" x2="480" y2="182" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="142.5" x2="480" y2="142.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="103.5" x2="480" y2="103.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="64" x2="480" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="300" x2="494" y2="300" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M506,300 L493,306 L493,294 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="301" x2="96" y2="50" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,38 L102,51 L90,51 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="192" y1="300" x2="192" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="175.5" y="309.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$50$</div></foreignObject>
  <line x1="288" y1="300" x2="288" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="265.5" y="309.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="384" y1="300" x2="384" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="361.5" y="309.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="480" y1="300" x2="480" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="457.5" y="309.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="89" y1="260.5" x2="96" y2="260.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="246" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$50$</div></foreignObject>
  <line x1="89" y1="221.5" x2="96" y2="221.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="207" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="89" y1="182" x2="96" y2="182" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="167.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="89" y1="142.5" x2="96" y2="142.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="128" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="89" y1="103.5" x2="96" y2="103.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="89" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$250$</div></foreignObject>
  <line x1="89" y1="64" x2="96" y2="64" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="49.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$300$</div></foreignObject>
  <foreignObject x="66" y="305.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="512" y="285.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$R_2\ (\Omega)$</div></foreignObject>
  <foreignObject x="86" y="7.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$R\ (\Omega)$</div></foreignObject>
  <line x1="96" y1="221.5" x2="480" y2="221.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <polyline points="96,221.5 480,64" fill="none" stroke="#2f74b5" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="96,300 99,298.5 102.5,297.5 105.5,296.5 109,295 112,294 115,293 118.5,292 121.5,290.5 125,289.5 128,289 131,288 134.5,287 137.5,286 141,285 144,284.5 147,283.5 150.5,282.5 153.5,282 157,281 160,280.5 163,279.5 166.5,279 169.5,278 173,277.5 176,277 179,276 182.5,275.5 185.5,275 189,274.5 192,274 195,273 198.5,272.5 201.5,272 205,271.5 208,271 211,270.5 214.5,270 217.5,269.5 221,269 224,268.5 227,268 230.5,267.5 233.5,267 237,266.5 240,266.5 243,266 246.5,265.5 249.5,265 253,264.5 256,264 259,264 262.5,263.5 265.5,263 269,262.5 272,262.5 275,262 278.5,261.5 281.5,261.5 285,261 288,260.5 291,260.5 294.5,260 297.5,259.5 301,259.5 304,259 307,259 310.5,258.5 313.5,258 317,258 320,257.5 323,257.5 326.5,257 329.5,257 333,256.5 336,256.5 339,256 342.5,256 345.5,255.5 349,255.5 352,255 355,255 358.5,254.5 361.5,254.5 365,254 368,254 371,253.5 374.5,253.5 377.5,253 381,253 384,253 387,252.5 390.5,252.5 393.5,252 397,252 400,252 403,251.5 406.5,251.5 409.5,251 413,251 416,251 419,250.5 422.5,250.5 425.5,250.5 429,250 432,250 435,250 438.5,249.5 441.5,249.5 445,249.5 448,249 451,249 454.5,249 457.5,248.5 461,248.5 464,248.5 467,248 470.5,248 473.5,248 477,247.5 480,247.5" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="288" cy="142.5" r="6.5" fill="#2f74b5" stroke="#ffffff" stroke-width="2"/>
  <circle cx="288" cy="260.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="308" y="56" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#2f74b5">$\text{sarjaan}$</div></foreignObject>
  <foreignObject x="490" y="233" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$\text{rinnan}$</div></foreignObject>
  <foreignObject x="406" y="207" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$R_1$</span></div></foreignObject>
</svg>

```pysahdy
Vastukset $12\,\Omega$ ja $4{,}0\,\Omega$ kytketään rinnan. Kuinka suuri on kokonaisresistanssi?
---
Kaavan $R = \tfrac{R_1 R_2}{R_1 + R_2}$ mukaan $R = \tfrac{12\,\Omega \cdot 4{,}0\,\Omega}{16\,\Omega}$, joten $R = 3{,}0\,\Omega$. Tulos on pienempi kuin $4{,}0\,\Omega$, kuten pitääkin.
```

### Sekakytkentä
Monessa piirissä on sekä sarjaan että rinnan kytkettyjä vastuksia. Ratkaisu etenee vaiheittain sisältä ulospäin. Korvaa kerrallaan yksi selvästi sarjaan tai rinnan kytketty osa yhdellä vastuksella. Kaikkia piirejä ei voi yksinkertaistaa näin. Alla olevassa kytkennässä:

1. Korvaa rinnakkaiset vastukset $R_2$ ja $R_3$ yhdellä vastuksella $R_{23}$ rinnankytkennän kaavalla.
2. Vastus $R_1$ on sarjassa sen kanssa, joten kokonaisresistanssi on $R = R_1 + R_{23}$.
3. Paristosta lähtevä virta on $I = U : R$. Se kulkee sekä vastuksen $R_1$ että rinnakkaisosan läpi.
4. Sarjaosien jännitteet saadaan Ohmin laista: $U_1 = R_1 I$ ja $U_{23} = R_{23} I$. Ne lasketaan yhteen pariston jännitteeksi.
5. Jännite $U_{23}$ on sama kummankin rinnakkaisen vastuksen yli. Haaravirrat ovat siis $I_2 = U_{23} : R_2$ ja $I_3 = U_{23} : R_3$. Ne lasketaan yhteen virraksi $I$.

<svg data-fig="mixed" viewBox="0 0 600 340" role="img" aria-label="Kaksi kytkentäkaaviota vierekkäin, ei mittakaavassa. Vasemmalla paristoon on kytketty vastus R1. Sen kanssa sarjassa on kahden rinnakkaisen vastuksen R2 ja R3 ryhmä. Oikealla on sama kytkentä, jossa rinnakkaiset vastukset on korvattu yhdellä vastuksella R23. Se on sarjassa vastuksen R1 kanssa." style="max-width:100%;font-size:24px">
  <image href="pics/fy6/fy6-4-mixed.webp" x="0" y="0" width="600" height="351.2" preserveAspectRatio="none"/>
  <foreignObject x="16" y="148.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$+$</div></foreignObject>
  <foreignObject x="16" y="192.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$-$</div></foreignObject>
  <foreignObject x="114" y="170.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U$</div></foreignObject>
  <foreignObject x="96.5" y="35.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R_1$</div></foreignObject>
  <foreignObject x="199.5" y="35.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R_2$</div></foreignObject>
  <foreignObject x="199.5" y="211.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R_3$</div></foreignObject>
  <foreignObject x="312" y="148.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$+$</div></foreignObject>
  <foreignObject x="312" y="192.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$-$</div></foreignObject>
  <foreignObject x="402" y="170.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U$</div></foreignObject>
  <foreignObject x="392.5" y="35.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R_1$</div></foreignObject>
  <foreignObject x="497" y="170.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$R_{23}$</div></foreignObject>
  <foreignObject x="40" y="303.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R_2 \text{ ja } R_3 \text{ rinnan}$</div></foreignObject>
  <foreignObject x="340" y="303.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R = R_1 + R_{23}$</div></foreignObject>
</svg>

## Esimerkki
Vastus $R_1 = 60\,\Omega$ on kytketty sarjaan kahden rinnakkaisen vastuksen kanssa. Rinnakkaiset vastukset ovat $R_2 = 90\,\Omega$ ja $R_3 = 45\,\Omega$. Piiri on kytketty $9{,}0\,\text{V}$:n paristoon. Kuinka suuri virta paristosta lähtee ja kuinka suuri virta kulkee vastuksen $R_2$ läpi? Paristoa pidetään ihanteellisena. Johtimien resistanssi jätetään huomiotta.

<!-- vaihe -->

**Tunnetut ja kysytty.** $R_1 = 60\,\Omega$, $R_2 = 90\,\Omega$, $R_3 = 45\,\Omega$ ja $U = 9{,}0\,\text{V}$.

Kysytään paristosta lähtevää virtaa $I$ ja vastuksen $R_2$ läpi kulkevaa virtaa $I_2$.

<!-- vaihe -->

**Periaate.** Korvataan rinnakkaiset vastukset $R_2$ ja $R_3$ yhdellä vastuksella $R_{23}$. Se on sarjassa vastuksen $R_1$ kanssa. Siksi kokonaisresistanssi on $R = R_1 + R_{23}$.

Ohmin laki antaa paristosta lähtevän virran $I = U : R$. Sama virta kulkee vastuksen $R_1$ ja rinnakkaisosan läpi. Rinnakkaisosan jännite $U_{23}$ on sama kummankin haaran yli. Siitä saadaan haaravirta $I_2$.

<!-- vaihe -->

**Kaava ratkaistuna.** Ratkaistaan ensin $R_{23}$, sitten $R$ ja $I$ ja lopuksi $I_2$:
```latex
\begin{aligned}
&\frac{1}{R_{23}} = \frac{1}{R_2} + \frac{1}{R_3} \\[4pt]
&R_{23} = \frac{R_2 R_3}{R_2 + R_3} \\[4pt]
&R = R_1 + R_{23} \\[4pt]
&I = \frac{U}{R} \\[4pt]
&U_{23} = R_{23} I \\[4pt]
&I_2 = \frac{U_{23}}{R_2}
\end{aligned}
```

<!-- vaihe -->

**Yksikkömuunnokset.** Ei tarvita: resistanssit ovat ohmeina ja jännite voltteina, ja $\tfrac{\text{V}}{\Omega} = \text{A}$.

<!-- vaihe -->

**Sijoitus.**
```latex
\begin{aligned}
R_{23} &= \frac{90\,\Omega \cdot 45\,\Omega}{90\,\Omega + 45\,\Omega} \\
&= 30\,\Omega \\[6pt]
R &= 60\,\Omega + 30\,\Omega \\
&= 90\,\Omega \\[6pt]
I &= \frac{9{,}0\,\text{V}}{90\,\Omega} \\
&= 0{,}10\,\text{A} \\[6pt]
U_{23} &= 30\,\Omega \cdot 0{,}10\,\text{A} \\
&= 3{,}0\,\text{V} \\[6pt]
I_2 &= \frac{3{,}0\,\text{V}}{90\,\Omega} \\
&= 0{,}033\,\text{A}
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Paristosta lähtee virta $0{,}10\,\text{A}$ eli $100\,\text{mA}$, ja vastuksen $R_2$ läpi kulkee virta $0{,}033\,\text{A}$ eli noin $33\,\text{mA}$. Tulokset ilmoitetaan kahdella merkitsevällä numerolla kuten jännite $9{,}0\,\text{V}$.

<!-- vaihe -->

**Järkevyys.** Vastuksen $R_3$ läpi kulkee virta $3{,}0\,\text{V} : 45\,\Omega = 0{,}067\,\text{A}$, ja $0{,}033\,\text{A} + 0{,}067\,\text{A} = 0{,}10\,\text{A}$. Haaravirrat ovat siis yhteensä yhtä suuret kuin paristosta lähtevä virta.

Vastuksen $R_1$ yli on jännite $U_1 = R_1 I = 6{,}0\,\text{V}$. Yhdessä jännitteen $U_{23} = 3{,}0\,\text{V}$ kanssa se antaa pariston jännitteen $9{,}0\,\text{V}$.

## Yleinen virhekäsitys
Moni ajattelee, että virta kuluu vastuksessa. Silloin sarjaankytkennän ensimmäinen vastus saisi eniten virtaa ja seuraaville jäisi vähemmän. Kun vastukset $10\,\Omega$ ja $20\,\Omega$ kytketään sarjaan $6{,}0\,\text{V}$:n paristoon, kummankin läpi kulkee kuitenkin sama virta $0{,}20\,\text{A}$. Vastuksessa ei häviä varausta. Siinä varausten sähköistä energiaa muuttuu sisäenergiaksi, ja lampussa myös valoksi.

Toinen yleinen virhe on ajatella, että jokainen lisätty vastus suurentaa kokonaisresistanssia. Se pitää paikkansa vain sarjaankytkennässä. Rinnan lisätty vastus avaa uuden reitin. Kokonaisresistanssi pienenee, ja paristosta lähtevä virta kasvaa.

## Tiivistelmä
- Sarjaankytkennässä sama virta kulkee jokaisen vastuksen läpi. Jännitteet lasketaan yhteen, $U = U_1 + U_2$. Kokonaisresistanssi on $R = R_1 + R_2 + \dots$
- Rinnankytkennässä jokaisen haaran yli on sama jännite. Virrat lasketaan yhteen, $I = I_1 + I_2$, ja $\tfrac{1}{R} = \tfrac{1}{R_1} + \tfrac{1}{R_2} + \dots$. Kokonaisresistanssi on pienempi kuin pienin haarojen resistansseista.
- Kun sarjaan kytketty komponentti katkeaa, virta katkeaa koko piiristä. Kun rinnakkainen haara katkeaa, virta katkeaa vain siitä haarasta.
- Sekakytkennän kokonaisresistanssi lasketaan vaiheittain: korvaa kerrallaan yksi sarjaan tai rinnan kytketty osa yhdellä vastuksella.
