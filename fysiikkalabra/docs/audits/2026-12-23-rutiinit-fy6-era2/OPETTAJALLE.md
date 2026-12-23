# FY6:n rutiinipohjat, erä 2: opettajan hyväksyttävät (työjono 103.6)

Yksi esimerkkitehtävä jokaisesta 8 pohjasta (ensimmäisen variantin ensimmäinen arvorivi, siksi luvut ovat alueen pienimpiä). Kaikki tekstit kolmella kielellä: [TEKSTIT.md](TEKSTIT.md).
Haara `claude/103-6b-rutiinit-fy6` (#1781:n päällä). Fysiikan, pedagogiikan ja ulkoasun katselmointi: 8/8 PASS. Tekstejä, kuvia ja uusia aiheita ei ole vielä hyväksytty.

## Päätettävät

1. **Seitsemän uutta aihetta:** yleismittarin virheraja, latausaika, Coulombin voiman muutos, potentiaali ja jännite sarjapiirissä, kuormitettu paristo, aurinkopaneelin teho, varattu kappale tasapainossa kentässä. Lisäksi sähkön hinta (tyypin 7 loppuosa). Suositus: hyväksy.
2. **Tekstit ja neljä kuvaa** (potentiaali, paristo, paneeli, leijunta). Suositus: hyväksy.
3. **Leijuva kappale:** massa 20–100 mg, varaus 2–5 nC ja levyväli 4–9 cm, jotta kentänvoimakkuus pysyy ilman läpilyöntirajan alla. Jännite kysytään kilovoltteina. Suositus: hyväksy.
4. **Katselmoijien viimeistelyehdotukset** (ei estäviä) ovat raporteissa `content/fi/FY6/rutiinit/<pohja>/review/`. Suositus: tehdään myöhemmin yhtenä kierroksena.

**Ennen yhdistämistä:** pohjat tarvitsevat generaattorin uudet yksiköt (#1826). Siihen asti CI on punainen.

## 1. Sähkön hinta

Laitteen teho on $0{,}200\,\text{kW}$, ja se on päällä $1{,}00\,\text{h}$ vuorokaudessa. Sähkön hinta on $5{,}00\,\text{snt/kWh}$. Kuinka paljon sähkö maksaa $30$ vuorokaudelta? Vastaa euroina.

**Vastaus:** $0{,}300\,\text{€}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-sahkon-hinta-fi-390.png)

## 2. Yleismittarin virheraja

Yleismittarilla mitataan jännite alueella $2\,\text{V}$. Lukema on $1{,}000\,\text{V}$, ja alueen resoluutio (näytön pienin askel) on $0{,}001\,\text{V}$. Valmistaja ilmoittaa virherajaksi $\pm(0{,}5\,\%+2\ \text{numeroa})$. Mikä on lukeman virheraja?

**Vastaus:** $0{,}007\,\text{V}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-virheraja-fi-390.png)

## 3. Latausaika

Sähköauton akkuun ladataan kotipistorasiasta energiaa $10{,}0\,\text{kWh}$. Verkosta otettu teho on $2{,}30\,\text{kW}$ ja latauksen hyötysuhde $81\,\%$. Kuinka monta tuntia lataus kestää? Teho oletetaan vakioksi.

**Vastaus:** $5{,}4\,\text{h}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-latausaika-fi-390.png)

## 4. Coulombin voiman muuttuminen

Kahden pienen varatun pallon välinen sähköinen voima on $1{,}00\,\text{mN}$, kun etäisyys on $2{,}1\,\text{cm}$. Etäisyys muutetaan arvoon $4{,}0\,\text{cm}$, eivätkä varaukset muutu. Kuinka suuri voima on nyt?

**Vastaus:** $0{,}28\,\text{mN}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-coulomb-muutos-fi-390.png)

## 5. Potentiaali ja jännite sarjapiirissä

![Potentiaali ja jännite sarjapiirissä](../../../assets/pics/fy6/rutiini-potentiaali.png)

Lähteen jännite on $5{,}00\,\text{V}$, $R_1=12{,}4\,\Omega$ ja $R_2=93{,}3\,\Omega$. Kohdan $F$ potentiaali on nolla. Mikä on kohdan $B$ potentiaali?

**Vastaus:** $4{,}41\,\text{V}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-potentiaali-fi-390.png)

## 6. Kuormitettu paristo

![Kuormitettu paristo](../../../assets/pics/fy6/rutiini-paristo.png)

AA-pariston lähdejännite on $1{,}40\,\text{V}$ ja sisäinen resistanssi $0{,}20\,\Omega$. Paristoon kytketään vastus $1{,}00\,\Omega$. Kuinka suuri virta paristosta otetaan? Vastaa ampeereina.

**Vastaus:** $1{,}2\,\text{A}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-kuormitettu-paristo-fi-390.png)

## 7. Aurinkopaneelin teho

![Aurinkopaneelin teho](../../../assets/pics/fy6/rutiini-paneeli.png)

Aurinkopaneelin jännite on $4{,}00\,\text{V}$ ja virta $101\,\text{mA}$, kun se syöttää vastusta. Kuinka suuren sähkötehon paneeli antaa?

**Vastaus:** $0{,}404\,\text{W}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-aurinkopaneeli-fi-390.png)

## 8. Varattu kappale tasapainossa sähkökentässä

![Varattu kappale tasapainossa sähkökentässä](../../../assets/pics/fy6/rutiini-leijunta.png)

Pieni kappale, jonka massa on $20{,}0\,\text{mg}$ ja varaus $+2{,}0\,\text{nC}$, leijuu paikallaan kahden vaakasuoran levyn välissä. $g=9{,}81\,\text{m/s}^2$. Kuinka suuri sähkökentän voimakkuus on? Vastaa kilovoltteina metriä kohti.

**Vastaus:** $98\,\text{kV/m}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-tasapaino-kentassa-fi-390.png)
