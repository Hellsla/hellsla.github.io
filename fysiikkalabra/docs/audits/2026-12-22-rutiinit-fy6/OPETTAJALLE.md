# FY6:n rutiinipohjat: opettajan hyväksyttävät (työjono 103.6)

Yksi valmis esimerkkitehtävä jokaisesta 12 pohjasta (ensimmäisen variantin ensimmäinen arvorivi, siksi luvut ovat alueen pienimpiä). Kaikki tekstit kolmella kielellä: [TEKSTIT.md](TEKSTIT.md).
PR #1781 (luonnos). Fysiikan, pedagogiikan ja ulkoasun katselmointi: 12/12 PASS (kaksi kierrosta). Kuvia ja tekstejä ei ole vielä hyväksytty.

## Päätettävät

1. **Tekstit ja kuvat.** Suositus: hyväksy.
2. **Sulake: ”ylikuormittuuko”, ei ”palaako”.** 16 A:n sulake kestää vielä noin 18–20 A, joten ”palaa” olisi ollut väärä vastaus osalla riveistä. Suositus: hyväksy.
3. **Kondensaattori: läpilyöntijännite** ”enintään”-jännitteen sijaan, koska raja-arvon pyöristys ylöspäin antoi väärän vastauksen. Suositus: hyväksy.
4. **Sisäinen resistanssi: litiumakkurivit pois** (arvot eivät olleet fysikaalisesti mahdollisia; AA-paristo ja 9 V jäävät). Suositus: hyväksy.
5. **Resistiivisyys µΩ·m**, ja tehtävä sanoo, että 1 µΩ·m = 10⁻⁶ Ω·m. Suositus: hyväksy.
6. **Muut poikkeamat hyväksytystä luettelosta** (protonin tilalla ionit ja varattu pallo, sähkölaskussa vain energia, ei ”suurinta lisätehoa”): [TEKSTIT.md](TEKSTIT.md). Suositus: hyväksy.
7. **Välitulos ei näy ratkaisussa** (esim. tehojen summa, kytkennän R₂₃, R_s), koska generaattori ei laske välituloksia tekstiin. Suositus: hyväksy nyt; generaattorin lisäys erikseen, jos haluat.
8. **Katselmoijien viimeistelyehdotukset** (ei estäviä) ovat raporteissa `content/fi/FY6/rutiinit/<pohja>/review/`. Suositus: tehdään myöhemmin yhtenä kierroksena, koska jokainen tekstimuutos vaatii uuden katselmoinnin.

**Ennen yhdistämistä:** pohjat tarvitsevat generaattorin uudet yksiköt (haara `claude/103-1-generaattori`). Siihen asti PR:n CI on punainen.

## 1. Virta, varaus ja aika

Lampun läpi kulkee $0{,}100\,\text{A}$ virta $1{,}00\,\text{min}$ ajan. Kuinka suuri sähkövaraus siirtyy tässä ajassa?

**Vastaus:** $6{,}00\,\text{C}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-varaus-fi-390.png)

## 2. Johtimen resistanssi

Kuparijohtimen pituus on $2{,}00\,\text{m}$ ja poikkipinta-ala $0{,}500\,\text{mm}^2$. Aineen resistiivisyys on $\rho=0{,}017\,\mu\Omega\cdot\text{m}$. Huomaa, että $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. Mikä on johtimen resistanssi?

**Vastaus:** $0{,}068\,\Omega$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-johdin-fi-390.png)

## 3. Ominaiskäyrän lukeminen

![Ominaiskäyrän lukeminen](../../../assets/pics/fy6/rutiini-ominaiskayra.png)

Kuvaaja näyttää vastusten A ja B ominaiskäyrät. Vastuksen A jännite on $1{,}00\,\text{V}$. Kuinka suuri virta kulkee vastuksen A läpi milliampeereina?

**Vastaus:** $50{,}0\,\text{mA}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-ominaiskayra-fi-390.png)

## 4. Sekakytkentä

![Sekakytkentä](../../../assets/pics/fy6/rutiini-sekakytkenta.png)

Piirissä $R_1=10{,}0\,\Omega$, $R_2=10{,}0\,\Omega$ ja $R_3=10{,}0\,\Omega$. Mikä on kytkennän kokonaisresistanssi?

**Vastaus:** $15{,}0\,\Omega$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-sekakytkenta-fi-390.png)

## 5. Haarautuva virtapiiri

![Haarautuva virtapiiri](../../../assets/pics/fy6/rutiini-haarat.png)

Rinnakkaisissa haaroissa $R_2=13{,}6\,\Omega$, $R_3=75{,}1\,\Omega$ ja $I_2=0{,}100\,\text{A}$. Kuinka suuri virta $I_1$ tulee haarautumiskohtaan?

**Vastaus:** $0{,}118\,\text{A}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-haarat-fi-390.png)

## 6. Vastuksen teho

Vastuksen resistanssi on $10{,}0\,\Omega$, ja sen läpi kulkee $0{,}158\,\text{A}$ virta. Mikä on vastuksen teho?

**Vastaus:** $0{,}250\,\text{W}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-teho-vastuksessa-fi-390.png)

## 7. Sähkölaskun energia

![Sähkölaskun energia](../../../assets/pics/fy6/rutiini-sahkolasku.png)

Laitteen teho on $0{,}100\,\text{kW}$, ja se on päällä $0{,}500\,\text{h}$ vuorokaudessa. Kuinka paljon sähköenergiaa laite käyttää $30$ vuorokaudessa?

**Vastaus:** $1{,}50\,\text{kWh}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-sahkolasku-fi-390.png)

## 8. Sulake ja ryhmäjohdon virta

![Sulake ja ryhmäjohdon virta](../../../assets/pics/fy6/rutiini-sulake.png)

Saman sulakkeen takana ovat laitteet, joiden tehot ovat $801\,\text{W}$, $301\,\text{W}$ ja $40{,}0\,\text{W}$. Verkkojännite on $230\,\text{V}$. Kuinka suuri virta kulkee sulakkeen läpi?

**Vastaus:** $4{,}97\,\text{A}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-sulake-fi-390.png)

## 9. Sisäinen resistanssi

AA-pariston napajännite on $1{,}40\,\text{V}$, kun virta on $0{,}100\,\text{A}$, ja $1{,}00\,\text{V}$, kun virta on $0{,}600\,\text{A}$. Mikä on sisäinen resistanssi?

**Vastaus:** $0{,}80\,\Omega$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-sisainen-resistanssi-fi-390.png)

## 10. Jännitteen antama energia

![Jännitteen antama energia](../../../assets/pics/fy6/rutiini-kentta.png)

Alfahiukkanen (varaus $2e$) kiihdytetään levosta jännitteellä $0{,}101\,\text{kV}$. Kuinka suuren liike-energian se saa kiloelektronivoltteina?

**Vastaus:** $0{,}202\,\text{keV}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-energia-jannitteesta-fi-390.png)

## 11. Kondensaattorin varaus ja jännite

Kondensaattorin kapasitanssi on $101\,\mu\text{F}$, ja sen jännite on $2{,}14\,\text{V}$. Kuinka suuri on kondensaattorin varaus millicoulombeina?

**Vastaus:** $0{,}216\,\text{mC}$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-kondensaattori-fi-390.png)

## 12. LEDin etuvastus

![LEDin etuvastus](../../../assets/pics/fy6/rutiini-etuvastus.png)

LED kytketään $5{,}00\,\text{V}$ lähteeseen. LEDin jännite on $1{,}80\,\text{V}$, ja virran pitää olla $5{,}00\,\text{mA}$. Kuinka suuri etuvastus tarvitaan?

**Vastaus:** $640\,\Omega$

Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/fy6-r-etuvastus-fi-390.png)
