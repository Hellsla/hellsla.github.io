# FY7:n rutiiniharjoitukset opettajalle (työjono 103.7)

12 tehtäväpohjaa. Jokaisesta on alla yksi valmis esimerkkitehtävä, vastaus ja kuvakaappaus kortista avatulla ratkaisulla (suomeksi, puhelimen leveys). Kaikki näkyvät tekstit kolmella kielellä: [TEKSTIT.md](TEKSTIT.md). Sivu rakentuu vasta, kun hyväksyt tekstit ja pull request yhdistetään.

## Avoimet kysymykset ja suositukset

1. **Uudet opiskelijalle näkyvät tekstit** (TEKSTIT.md). *Suositus:* hyväksy eränä B.
2. **Yhdistämisjärjestys.** Haara sisältää generaattorin jaetut muutokset (101.1b ja 103.1). Ne pitää yhdistää mainiin ennen näitä pohjia. *Suositus:* jaetut ensin.
3. **Protonin nopeus ja tähden lämpötila** vastataan nyt yksiköissä m/s (kymmenpotenssimuoto) ja K, ei Mm/s ja kK. *Suositus:* hyväksy.
4. **Kaksi virhepalautetta jäi pois** (käämi: kierrosluku puuttuu; nopeusvalitsin: B/E), koska generaattori ei erota niitä toisesta virhearvosta. *Suositus:* hyväksy.
5. **Hehkuvan kappaleen lämpötila** arvotaan 501 °C:sta alkaen, ja alle 525 °C:ssa "hehkuu näkyvästi" on rajatapaus. *Suositus:* nosta alaraja 550 °C:seen (pieni muutos, vaatii uuden katselmoinnin).
6. **Induktiokuvaaja on sama joka kortilla**, vain kierrosluku vaihtuu. *Suositus:* riittää nyt; lisää kuvaajia myöhemmin, jos oppilaat oppivat arvot ulkoa.


## 1. Kahden virtajohtimen välinen voima (`fy7-r-kaksi-johdinta`)

**Tehtävä.** Kahdessa pitkässä yhdensuuntaisessa virtakiskossa kulkevat virrat $8{,}34\,\text{A}$ ja $9{,}33\,\text{A}$. Kiskot ovat $6{,}22\,\text{cm}$:n päässä toisistaan. Kuinka suuri voima kohdistuu $3{,}39\,\text{m}$ pitkään osaan yhtä johdinta? Vastaa yksikössä $\text{mN}$.

**Vastaus.** $F=0{,}848\,\text{mN}$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Kahden virtajohtimen välinen voima](kuvat/fy7-r-kaksi-johdinta.png)

## 2. Induktiojännite vuon kuvaajasta (`fy7-r-vuokuvaaja`)

**Tehtävä.** Kuvaaja näyttää yhden kierroksen läpi kulkevan magneettivuon. Käämissä on $829$ kierrosta. Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $0$–$400\,\text{ms}$? Vastaa yksikössä $\text{V}$.

**Vastaus.** $e=25\,\text{V}$. Kuvaajasta luetuissa arvoissa on 2 merkitsevää numeroa, joten vastauksessa on 2.

![Induktiojännite vuon kuvaajasta](kuvat/fy7-r-vuokuvaaja.png)

## 3. Wienin siirtymälaki (`fy7-r-wien`)

**Tehtävä.** Tähden pintalämpötila on $5152\,\text{K}$. Millä aallonpituudella tähden spektrin huippu on? Vastaa yksikössä $\text{nm}$.

**Vastaus.** $\lambda_\text{max}=562{,}5\,\text{nm}$. Annetuissa arvoissa on 4 merkitsevää numeroa, joten vastauksessa on 4.

![Wienin siirtymälaki](kuvat/fy7-r-wien.png)

## 4. Suoran johtimen magneettikenttä (`fy7-r-suora-johdin`)

**Tehtävä.** Pitkässä suorassa johtimessa kulkee virta $8{,}14\,\text{A}$. Mikä on johtimen aiheuttama magneettivuon tiheys $5{,}71\,\text{cm}$:n etäisyydellä johtimesta? Vastaa yksikössä $\mu\text{T}$.

**Vastaus.** $B=28{,}5\,\mu\text{T}$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Suoran johtimen magneettikenttä](kuvat/fy7-r-suora-johdin.png)

## 5. Käämin magneettikenttä (`fy7-r-kaami`)

**Tehtävä.** Pitkässä käämissä on $580$ kierrosta, sen pituus on $23{,}6\,\text{cm}$ ja siinä kulkee virta $0{,}954\,\text{A}$. Mikä on magneettivuon tiheys käämin sisällä? Vastaa yksikössä $\text{mT}$.

**Vastaus.** $B=2{,}95\,\text{mT}$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Käämin magneettikenttä](kuvat/fy7-r-kaami.png)

## 6. Varatun hiukkasen ympyrärata (`fy7-r-ympyrarata`)

**Tehtävä.** Protoni liikkuu nopeudella $7{,}25\cdot10^{6}\,\text{m/s}$ kohtisuorassa $0{,}292\,\text{T}$:n magneettikenttää vastaan. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varaus $1{,}602\cdot10^{-19}\,\text{C}$. Mikä on protonin radan säde? Vastaa yksikössä $\text{cm}$.

**Vastaus.** $r=25{,}9\,\text{cm}$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Varatun hiukkasen ympyrärata](kuvat/fy7-r-ympyrarata.png)

## 7. Nopeusvalitsin (`fy7-r-nopeusvalitsin`)

**Tehtävä.** Nopeusvalitsimessa sähkökentän voimakkuus on $10{,}0\,\text{kV/m}$ ja magneettivuon tiheys $0{,}0500\,\text{T}$. Millä nopeudella hiukkaset kulkevat suoraan läpi? Vastaa yksikössä $\text{km/s}$.

**Vastaus.** $v=200\,\text{km/s}$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Nopeusvalitsin](kuvat/fy7-r-nopeusvalitsin.png)

## 8. Liikkuvan johtimen jännite (`fy7-r-sauva`)

**Tehtävä.** $60{,}5\,\text{cm}$ pitkä sauva liikkuu kiskoilla nopeudella $0{,}878\,\text{m/s}$ kohtisuorassa $0{,}395\,\text{T}$:n magneettikenttää vastaan. Kuinka suuri jännite sauvan päiden välille indusoituu?

**Vastaus.** $e=0{,}210\,\text{V}$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Liikkuvan johtimen jännite](kuvat/fy7-r-sauva.png)

## 9. Generaattorin jännite (`fy7-r-generaattori`)

**Tehtävä.** Generaattorin käämissä on $345$ kierrosta, ja sen pinta-ala on $150\,\text{cm}^2$. Käämi pyörii taajuudella $14{,}2\,\text{Hz}$ tasaisessa magneettikentässä, joka on kohtisuorassa pyörimisakselia vastaan. Magneettivuon tiheys on $0{,}0911\,\text{T}$. Mikä on jännitteen huippuarvo?

**Vastaus.** $e_0=42{,}1\,\text{V}$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Generaattorin jännite](kuvat/fy7-r-generaattori.png)

## 10. Siirtojohdon tehohäviö (`fy7-r-siirtohavio`)

**Tehtävä.** Voimalaitos lähettää siirtojohtoon tehon $5{,}88\,\text{MW}$ jännitteellä $143\,\text{kV}$. Kuinka suuri virta johdossa kulkee?

**Vastaus.** $I=41{,}1\,\text{A}$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Siirtojohdon tehohäviö](kuvat/fy7-r-siirtohavio.png)

## 11. Aallonpituus hilakokeesta (`fy7-r-hila`)

**Tehtävä.** Laservalo kulkee kohtisuorasti hilan läpi. Hilavakio on $1{,}94\,\mu\text{m}$, ja varjostin on $2{,}43\,\text{m}$:n päässä hilasta. Ensimmäinen maksimi näkyy $0{,}830\,\text{m}$:n päässä keskimaksimista. Mikä on valon aallonpituus? Vastaa yksikössä $\text{nm}$.

**Vastaus.** $\lambda=627\,\text{nm}$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Aallonpituus hilakokeesta](kuvat/fy7-r-hila.png)

## 12. Taittumislaki (`fy7-r-snell`)

**Tehtävä.** Valo tulee ilmasta veteen ($n_2=1{,}33$) tulokulmassa $64{,}1^\circ$. Mikä on taitekulma? Ilman taitekerroin on $1{,}00$. Vastaa asteina.

**Vastaus.** $\alpha_2=42{,}6^\circ$. Annetuissa arvoissa on 3 merkitsevää numeroa, joten vastauksessa on 3.

![Taittumislaki](kuvat/fy7-r-snell.png)
