# FY9, osa 3: kuvaluonnokset ja pienet korjaukset, NYT/UUSI (2026-12-23)

Tunnukset ovat samat kuin raportissa `FY9-3.md`. **Tila:** opettaja hyväksyi tekstit ja kuvat 2026-12-23 (B 857, `docs/hyvaksynnat.md`). Kuvat S3, T1 ja M5 piirrettiin sen jälkeen uudelleen mainin tiiviiseen asetteluun (B 764), ja opettaja hyväksyi ne siinä samana päivänä (B 870). M5:n ω-nimiötä siirrettiin vielä hieman, koska `check_layout.py` löysi sen B̄:n päältä (vakiohyväksyntä A2; `kuvat/FY9-3-M5-omega.png`, ylhäällä ennen, alhaalla jälkeen).

Ei mukana: M6 (kuvaajan vaihtotekstin linja, opettaja päättää) sekä T6, M12 ja M13 (merkintätapa ja pyöristystarkkuus).

# A. Kuvat

Kaikki kolme ovat kertauksen tunnistuskaavioissa. Muutos on sama fi-, en- ja fi-easy-sivuilla.

## S3. Kondensaattorin energia: E → W

Samassa kaaviossa E on kentän voimakkuus, ja jakson kaavoissa energia on W. Vaihtoteksti: "vapautuu energiaa E" → "vapautuu energiaa W".

![S3 ennen ja jälkeen](kuvat/FY9-3-S3.png)

## T1. Lähteen tunnukset: ε ja r → E ja R_s

Teoria ja tehtävät käyttävät tunnuksia E ja R_s. Vaihtoteksti: "lähdejännite epsilon" → "lähdejännite E" (kaksi kohtaa), "sisäinen vastus r" → "sisäinen resistanssi R s".

![T1 ennen ja jälkeen](kuvat/FY9-3-T1.png)

## M5. Generaattorin pyörimisakseli

Vanhassa kuvassa kela pyöri paperin tasossa. Silloin sen läpi kulkeva vuo ei muutu eikä jännitettä synny. Uudessa kuvassa akseli on kelan tasossa ja kohtisuorassa kenttää vastaan. Vaihtoteksti: "pyörii kulmanopeudella omega magneettikentässä B" → "pyörii magneettikentässä B kulmanopeudella omega kelan tasossa olevan, kenttää B vastaan kohtisuoran akselin ympäri".

![M5 ennen ja jälkeen](kuvat/FY9-3-M5.png)

# B. Tekstit

## S4

**Miksi:** Massasuhde on noin 1840, ja sen neliöjuuri on 43; vanhasta luvusta 1800 tulee 42.

**fi**, `content/fi/units/fy9-sahkokentta/inquiry.json`, lt-3 · 2.feedback

**NYT:**

> Elektronin massa on noin $1800$ kertaa pienempi, joten sen nopeus on $\sqrt{1800} \approx 43$ kertaa suurempi.

**UUSI:**

> Elektronin massa on noin $1840$ kertaa pienempi, joten sen nopeus on $\sqrt{1840} \approx 43$ kertaa suurempi.

**fi**, `content/fi/units/fy9-sahkokentta/inquiry.json`, aineisto · 2.feedback

**NYT:**

> Elektronin massa on $9{,}109 \cdot 10^{-31}\,\text{kg}$, noin $1800$ kertaa pienempi.

**UUSI:**

> Elektronin massa on $9{,}109 \cdot 10^{-31}\,\text{kg}$, noin $1840$ kertaa pienempi.

**en**, `content/en/units/fy9-sahkokentta/inquiry.json`, lt-3 · 2.feedback

**NYT:**

> The mass of the electron is about $1800$ times smaller, so its speed is $\sqrt{1800} \approx 43$ times larger.

**UUSI:**

> The mass of the electron is about $1840$ times smaller, so its speed is $\sqrt{1840} \approx 43$ times larger.

**en**, `content/en/units/fy9-sahkokentta/inquiry.json`, aineisto · 2.feedback

**NYT:**

> The mass of the electron is $9.109 \cdot 10^{-31}\,\text{kg}$, about $1800$ times smaller.

**UUSI:**

> The mass of the electron is $9.109 \cdot 10^{-31}\,\text{kg}$, about $1840$ times smaller.

**fi-easy**, `content/fi-easy/units/fy9-sahkokentta/inquiry.json`, lt-3 · 2.feedback

**NYT:**

> Elektronin massa on noin $1800$ kertaa pienempi. Siksi sen nopeus on $\sqrt{1800} \approx 43$ kertaa suurempi.

**UUSI:**

> Elektronin massa on noin $1840$ kertaa pienempi. Siksi sen nopeus on $\sqrt{1840} \approx 43$ kertaa suurempi.

**fi-easy**, `content/fi-easy/units/fy9-sahkokentta/inquiry.json`, aineisto · 2.feedback

**NYT:**

> Se on noin $1800$ kertaa pienempi.

**UUSI:**

> Se on noin $1840$ kertaa pienempi.

## S5

**Miksi:** 5,67 V · 0,142 A = 0,805 W ≈ 0,81 W.

**fi**, `content/fi/units/fy9-sahkokentta/sovella/tasks.json`, fy9-sahkokentta-s5 a · 2.detail

**NYT:**

> Tehot ovat $0{,}44$, $0{,}87$, $0{,}99$, $0{,}96$, $0{,}80$, $0{,}57$ ja $0{,}36\,\text{W}$; suurin on $4{,}97\,\text{V} \cdot 0{,}199\,\text{A} \approx 0{,}989\,\text{W}$

**UUSI:**

> Tehot ovat $0{,}44$, $0{,}87$, $0{,}99$, $0{,}96$, $0{,}81$, $0{,}57$ ja $0{,}36\,\text{W}$; suurin on $4{,}97\,\text{V} \cdot 0{,}199\,\text{A} \approx 0{,}989\,\text{W}$

**en**, `content/en/units/fy9-sahkokentta/sovella/tasks.json`, fy9-sahkokentta-s5 a · 2.detail

**NYT:**

> The powers are $0.44$, $0.87$, $0.99$, $0.96$, $0.80$, $0.57$ and $0.36\,\text{W}$; the largest is $4.97\,\text{V} \cdot 0.199\,\text{A} \approx 0.989\,\text{W}$

**UUSI:**

> The powers are $0.44$, $0.87$, $0.99$, $0.96$, $0.81$, $0.57$ and $0.36\,\text{W}$; the largest is $4.97\,\text{V} \cdot 0.199\,\text{A} \approx 0.989\,\text{W}$

**fi-easy**, `content/fi-easy/units/fy9-sahkokentta/sovella/tasks.json`, fy9-sahkokentta-s5 a · 2.detail

**NYT:**

> Tehot ovat $0{,}44$, $0{,}87$, $0{,}99$, $0{,}96$, $0{,}80$, $0{,}57$ ja $0{,}36\,\text{W}$; suurin on $4{,}97\,\text{V} \cdot 0{,}199\,\text{A} \approx 0{,}989\,\text{W}$

**UUSI:**

> Tehot ovat $0{,}44$, $0{,}87$, $0{,}99$, $0{,}96$, $0{,}81$, $0{,}57$ ja $0{,}36\,\text{W}$; suurin on $4{,}97\,\text{V} \cdot 0{,}199\,\text{A} \approx 0{,}989\,\text{W}$

## S6

**Miksi:** Loppunollat ovat merkitseviä, ellei tehtävä sano muuta. Vastaus oli jo tarkistimessa 1690.

**fi**, `content/fi/units/fy9-sahkokentta/inquiry.json`, defibrillaattori · 15.solution

**NYT:**

> **Sijoitus:** $U = \sqrt{\dfrac{2 \cdot 200\,\text{J}}{140 \cdot 10^{-6}\,\text{F}}} = \sqrt{2{,}857 \cdot 10^{6}\,\text{V}^2} = 1690\,\text{V}$
>
> **Vastaus:** $U \approx 1{,}7\,\text{kV}$. Arvot $140\,\mu\text{F}$ ja $200\,\text{J}$ eivät kerro tarkkuuttaan, joten tulos ilmoitetaan kahdella merkitsevällä numerolla; välitulos $1690\,\text{V}$ hyväksytään.

**UUSI:**

> **Sijoitus:** $U = \sqrt{\dfrac{2 \cdot 200\,\text{J}}{140 \cdot 10^{-6}\,\text{F}}} = \sqrt{2{,}857 \cdot 10^{6}\,\text{V}^2} = 1690\,\text{V}$
>
> **Vastaus:** $U \approx 1690\,\text{V}$, kolme merkitsevää numeroa kuten arvoissa $140\,\mu\text{F}$ ja $200\,\text{J}$.

**en**, `content/en/units/fy9-sahkokentta/inquiry.json`, defibrillaattori · 15.solution

**NYT:**

> **Substitution:** $U = \sqrt{\dfrac{2 \cdot 200\,\text{J}}{140 \cdot 10^{-6}\,\text{F}}} = \sqrt{2.857 \cdot 10^{6}\,\text{V}^2} = 1690\,\text{V}$
>
> **Answer:** $U \approx 1.7\,\text{kV}$. The values $140\,\mu\text{F}$ and $200\,\text{J}$ do not show their precision, so the result is given to two significant figures; the intermediate result $1690\,\text{V}$ is accepted.

**UUSI:**

> **Substitution:** $U = \sqrt{\dfrac{2 \cdot 200\,\text{J}}{140 \cdot 10^{-6}\,\text{F}}} = \sqrt{2.857 \cdot 10^{6}\,\text{V}^2} = 1690\,\text{V}$
>
> **Answer:** $U \approx 1690\,\text{V}$, three significant figures as in $140\,\mu\text{F}$ and $200\,\text{J}$.

**fi-easy**, `content/fi-easy/units/fy9-sahkokentta/inquiry.json`, defibrillaattori · 15.solution

**NYT:**

> **Sijoitus:** $U = \sqrt{\dfrac{2 \cdot 200\,\text{J}}{140 \cdot 10^{-6}\,\text{F}}} = \sqrt{2{,}857 \cdot 10^{6}\,\text{V}^2} = 1690\,\text{V}$
>
> **Vastaus:** $U \approx 1{,}7\,\text{kV}$. Arvoista $140\,\mu\text{F}$ ja $200\,\text{J}$ ei näe, kuinka tarkkoja ne ovat. Siksi tulos ilmoitetaan kahdella merkitsevällä numerolla. Myös välitulos $1690\,\text{V}$ hyväksytään.

**UUSI:**

> **Sijoitus:** $U = \sqrt{\dfrac{2 \cdot 200\,\text{J}}{140 \cdot 10^{-6}\,\text{F}}} = \sqrt{2{,}857 \cdot 10^{6}\,\text{V}^2} = 1690\,\text{V}$
>
> **Vastaus:** $U \approx 1690\,\text{V}$. Tuloksessa on kolme merkitsevää numeroa, kuten arvoissa $140\,\mu\text{F}$ ja $200\,\text{J}$.

## S7

**Miksi:** Väärät sijamuodot (vain fi ja fi-easy).

**fi**, `content/fi/FY9/pankki/fy9-sahkokentta.json`, p-9 · 8.kysymys

**NYT:**

> Laske sähkökentän tekemä työ joulea.

**UUSI:**

> Laske sähkökentän tekemä työ jouleina.

**fi**, `content/fi/FY9/pankki/fy9-sahkokentta.json`, p-9 · 0.feedback

**NYT:**

> Muuta joulea:

**UUSI:**

> Muuta jouleiksi:

**fi**, `content/fi/FY9/pankki/fy9-sahkokentta.json`, p-13 · 1.feedback

**NYT:**

> Kapasitanssi on verrannollinen luvun $\dfrac{1}{d}$, ei luvun $\dfrac{1}{d^2}$, kanssa.

**UUSI:**

> Kapasitanssi on verrannollinen lukuun $\dfrac{1}{d}$, ei lukuun $\dfrac{1}{d^2}$.

**fi**, `content/fi/FY9/pankki/fy9-sahkokentta.json`, p-21 · 20.kysymys

**NYT:**

> Levyjen väli on $0{,}50\,\text{mm}$, ja väliä täyttää eriste, jonka suhteellinen permittiivisyys on $3{,}0$.

**UUSI:**

> Levyjen väli on $0{,}50\,\text{mm}$, ja välin täyttää eriste, jonka suhteellinen permittiivisyys on $3{,}0$.

**fi-easy**, `content/fi-easy/FY9/pankki/fy9-sahkokentta.json`, p-9 · 0.feedback

**NYT:**

> Muuta joulea:

**UUSI:**

> Muuta jouleiksi:

**fi-easy**, `content/fi-easy/FY9/pankki/fy9-sahkokentta.json`, p-21 · 20.kysymys

**NYT:**

> Väliä täyttää eriste, jonka suhteellinen permittiivisyys on $3{,}0$.

**UUSI:**

> Välin täyttää eriste, jonka suhteellinen permittiivisyys on $3{,}0$.

## T3

**Miksi:** Palaute näkyi, kun resistiivisyys laskettiin 0,80 m:n langasta, mutta ei lyhimmästä langasta (0,611, 22 % liikaa). Nyt se näkyy molemmista.

**fi, en, fi-easy**, `units/fy9-tasavirta/inquiry.json`, Tunnistamaton lanka

**NYT:** virhevastaus 0,5203.

**UUSI:** virhevastaukset 0,6114 ja 0,5203, molemmilla sama palaute kuin ennen.

## T4

**Miksi:** Teho on 13,5 V · 12,0 A = 162 W.

**fi**, `content/fi/units/fy9-tasavirta/sovella/solutions.md`, rivi 11

**NYT:**

> Muutaman sadan watin teho riittää sulattamaan ohuen huurteen lasista muutamassa minuutissa.

**UUSI:**

> Runsaan sadan watin teho riittää sulattamaan ohuen huurteen lasista muutamassa minuutissa.

**en**, `content/en/units/fy9-tasavirta/sovella/solutions.md`, rivi 11

**NYT:**

> A power of a few hundred watts is enough to melt thin frost off the glass in a few minutes.

**UUSI:**

> A power of somewhat over a hundred watts is enough to melt thin frost off the glass in a few minutes.

**fi-easy**, `content/fi-easy/units/fy9-tasavirta/sovella/solutions.md`, rivi 11

**NYT:**

> Muutaman sadan watin teho riittää sulattamaan ohuen huurteen lasista muutamassa minuutissa.

**UUSI:**

> Runsaan sadan watin teho riittää sulattamaan ohuen huurteen lasista muutamassa minuutissa.

## T5

**Miksi:** Väärä sijamuoto: lauseesta ei selvinnyt, millä jaetaan.

**fi**, `content/fi/units/fy9-tasavirta/sovella/tasks.json`, fy9-tasavirta-s3 d · hints.1

**NYT:**

> Osuus on lampun teho jaettuna lähdetehona.

**UUSI:**

> Osuus on lampun teho jaettuna lähdeteholla.

**fi-easy**, `content/fi-easy/units/fy9-tasavirta/sovella/tasks.json`, fy9-tasavirta-s3 d · hints.1

**NYT:**

> Osuus on lampun teho jaettuna lähdetehona.

**UUSI:**

> Osuus on lampun teho jaettuna lähdeteholla.

## M7

**Miksi:** Molemmat virhevastaukset ovat alle 5 %:n päässä oikeasta, joten opiskelija näki aina vain sanan "Lähellä" eikä palautetta.

**fi, en, fi-easy**, `units/fy9-magnetismi-valo/inquiry.json`

**NYT:** lentokoneen siipien tehtävässä on virhevastaus 0,4066 V ja Siriuksen lämpötilatehtävässä 9652, kummallakin oma palaute.

**UUSI:** molemmat virhevastaukset palautteineen on poistettu. Tehtävät, vihjeet ja ratkaisut eivät muutu.

## M8

**Miksi:** Tarkistin hyväksyy arvot 1,319:ään asti.

**fi**, `content/fi/units/fy9-magnetismi-valo/sovella/tasks.json`, fy9-magnetismi-valo-s3 c · 3.detail

**NYT:**

> $\mu_0 \approx 1{,}27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$; tulokset $1{,}22$–$1{,}32 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$ hyväksytään.

**UUSI:**

> $\mu_0 \approx 1{,}27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$; tulokset $1{,}22$–$1{,}31 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$ hyväksytään.

**en**, `content/en/units/fy9-magnetismi-valo/sovella/tasks.json`, fy9-magnetismi-valo-s3 c · 3.detail

**NYT:**

> $\mu_0 \approx 1.27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$; results $1.22$–$1.32 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$ are accepted.

**UUSI:**

> $\mu_0 \approx 1.27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$; results $1.22$–$1.31 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$ are accepted.

**fi-easy**, `content/fi-easy/units/fy9-magnetismi-valo/sovella/tasks.json`, fy9-magnetismi-valo-s3 c · 3.detail

**NYT:**

> $\mu_0 \approx 1{,}27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$; tulokset $1{,}22$–$1{,}32 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$ hyväksytään.

**UUSI:**

> $\mu_0 \approx 1{,}27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$; tulokset $1{,}22$–$1{,}31 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$ hyväksytään.

## M9

**Miksi:** Johtopäätöksiä on kaksi, ei kolmea.

**fi**, `content/fi/units/fy9-magnetismi-valo/sovella/tasks.json`, fy9-magnetismi-valo-s5 b · hints.2

**NYT:**

> Tarkista kolmas johtopäätös: mikä ehto kolmannen kertaluvun maksimin olemassaololle pätee?

**UUSI:**

> Tarkista hilaa koskeva johtopäätös: mikä ehto kolmannen kertaluvun maksimin olemassaololle pätee?

**en**, `content/en/units/fy9-magnetismi-valo/sovella/tasks.json`, fy9-magnetismi-valo-s5 b · hints.2

**NYT:**

> Check the third conclusion: what condition must hold for a third-order maximum to exist?

**UUSI:**

> Check the conclusion about the grating: what condition must hold for a third-order maximum to exist?

**fi-easy**, `content/fi-easy/units/fy9-magnetismi-valo/sovella/tasks.json`, fy9-magnetismi-valo-s5 b · hints.2

**NYT:**

> Tarkista kolmas johtopäätös.

**UUSI:**

> Tarkista hilaa koskeva johtopäätös.

## M10

**Miksi:** Kaavoissa on l, mutta määrittelyssä oli ℓ.

**fi**, `content/fi/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 474

**NYT:**

> **Annettu:** aineistosta (CERN, tarkistettu 16.11.2026) LHC:n kehän pituus $\ell = 26\,659\,\text{m}$ ja kierrosten määrä $N = 11\,245$ ajassa $t = 1\,\text{s}$; valon nopeus $c = 2{,}99792458 \cdot 10^8\,\text{m/s}$

**UUSI:**

> **Annettu:** aineistosta (CERN, tarkistettu 16.11.2026) LHC:n kehän pituus $l = 26\,659\,\text{m}$ ja kierrosten määrä $N = 11\,245$ ajassa $t = 1\,\text{s}$; valon nopeus $c = 2{,}99792458 \cdot 10^8\,\text{m/s}$

**fi**, `content/fi/units/fy9-magnetismi-valo/sovella/tasks.json`, fy9-magnetismi-valo-s7 a · hints.1

**NYT:**

> Kun protoni kiertää $N$ kierrosta sekunnissa ja kehän pituus on $\ell$, kuljettu matka sekunnissa on $s = Nl$.

**UUSI:**

> Kun protoni kiertää $N$ kierrosta sekunnissa ja kehän pituus on $l$, kuljettu matka sekunnissa on $s = Nl$.

**en**, `content/en/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 474

**NYT:**

> **Given:** from the source (CERN, checked 16 Nov 2026) the circumference of the LHC $\ell = 26\,659\,\text{m}$ and the number of turns $N = 11\,245$ in the time $t = 1\,\text{s}$; the speed of light $c = 2.99792458 \cdot 10^8\,\text{m/s}$

**UUSI:**

> **Given:** from the source (CERN, checked 16 Nov 2026) the circumference of the LHC $l = 26\,659\,\text{m}$ and the number of turns $N = 11\,245$ in the time $t = 1\,\text{s}$; the speed of light $c = 2.99792458 \cdot 10^8\,\text{m/s}$

**en**, `content/en/units/fy9-magnetismi-valo/sovella/tasks.json`, fy9-magnetismi-valo-s7 a · hints.1

**NYT:**

> When the proton makes $N$ revolutions per second and the circumference is $\ell$, the distance travelled in a second is $s = Nl$.

**UUSI:**

> When the proton makes $N$ revolutions per second and the circumference is $l$, the distance travelled in a second is $s = Nl$.

**fi-easy**, `content/fi-easy/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 474

**NYT:**

> **Annettu:** aineistosta (CERN, tarkistettu 16.11.2026) LHC:n kehän pituus $\ell = 26\,659\,\text{m}$ ja kierrosten määrä $N = 11\,245$ ajassa $t = 1\,\text{s}$; valon nopeus $c = 2{,}99792458 \cdot 10^8\,\text{m/s}$

**UUSI:**

> **Annettu:** aineistosta (CERN, tarkistettu 16.11.2026) LHC:n kehän pituus $l = 26\,659\,\text{m}$ ja kierrosten määrä $N = 11\,245$ ajassa $t = 1\,\text{s}$; valon nopeus $c = 2{,}99792458 \cdot 10^8\,\text{m/s}$

**fi-easy**, `content/fi-easy/units/fy9-magnetismi-valo/sovella/tasks.json`, fy9-magnetismi-valo-s7 a · hints.1

**NYT:**

> Protoni kiertää $N$ kierrosta sekunnissa, ja kehän pituus on $\ell$.

**UUSI:**

> Protoni kiertää $N$ kierrosta sekunnissa, ja kehän pituus on $l$.

## M11

**Miksi:** Pisteohje vaatii vertailun molempiin putkiin.

**fi**, `content/fi/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 1315

**NYT:**

> Ennusteen voi testata mittaamalla putoamisajan rakoputkessa ja vertaamalla sitä ehjän putken aikaan.

**UUSI:**

> Ennusteen voi testata mittaamalla putoamisajan rakoputkessa ja vertaamalla sitä ehjän putken ja muoviputken aikoihin.

**en**, `content/en/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 1315

**NYT:**

> The prediction can be tested by measuring the falling time in the slit tube and comparing it with the time in the intact tube.

**UUSI:**

> The prediction can be tested by measuring the falling time in the slit tube and comparing it with the times in the intact tube and the plastic tube.

**fi-easy**, `content/fi-easy/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 1315

**NYT:**

> Ennusteen voi testata mittaamalla putoamisajan rakoputkessa ja vertaamalla sitä ehjän putken aikaan.

**UUSI:**

> Ennusteen voi testata mittaamalla putoamisajan rakoputkessa ja vertaamalla sitä ehjän putken ja muoviputken aikoihin.

## M14

**Miksi:** Kysytty kulma 90° on itse suora kulma.

**fi**, `content/fi/FY9/pankki/fy9-magnetismi-valo.json`, p-9 · 1.text

**NYT:**

> $0{,}5$, koska kulma on puolet suorasta kulmasta.

**UUSI:**

> $0{,}5$, koska kulma on puolet oikokulmasta $180^\circ$.

**en**, `content/en/FY9/pankki/fy9-magnetismi-valo.json`, p-9 · 1.text

**NYT:**

> $0.5$, because the angle is half of a right angle.

**UUSI:**

> $0.5$, because the angle is half of a straight angle, $180^\circ$.

**fi-easy**, `content/fi-easy/FY9/pankki/fy9-magnetismi-valo.json`, p-9 · 1.text

**NYT:**

> $0{,}5$, koska kulma on puolet suorasta kulmasta.

**UUSI:**

> $0{,}5$, koska kulma on puolet oikokulmasta $180^\circ$.

## F5

**Miksi:** Arvo 6,408 (toinen piste) on 4 %:n päässä oikeasta, joten sivu sanoo siitä "Lähellä". Palaute koskee käytännössä ensimmäistä pistettä, jonka arvo on 6,269 (6 %). Lause sanoo nyt "yhtä pistettä", koska "toista" voi tarkoittaa jälkimmäistä. Englanti oli jo selvä.

**fi**, `content/fi/FY9/pankki/fy9-moderni.json`, p-20 · 1.value

**NYT:**

> 6.408

**UUSI:**

> 6.269

**fi**, `content/fi/FY9/pankki/fy9-moderni.json`, p-20 · 1.feedback

**NYT:**

> Käytit pelkkää toista pistettä.

**UUSI:**

> Käytit vain yhtä pistettä.

**en**, `content/en/FY9/pankki/fy9-moderni.json`, p-20 · 1.value

**NYT:**

> 6.408

**UUSI:**

> 6.269

**fi-easy**, `content/fi-easy/FY9/pankki/fy9-moderni.json`, p-20 · 1.value

**NYT:**

> 6.408

**UUSI:**

> 6.269

**fi-easy**, `content/fi-easy/FY9/pankki/fy9-moderni.json`, p-20 · 1.feedback

**NYT:**

> Käytit vain toista pistettä.

**UUSI:**

> Käytit vain yhtä pistettä.

## F6

**Miksi:** 4,136 · 0,56 = 2,316 ja 1,602 · 4,17 = 6,680.

**fi**, `content/fi/FY9/pankki/fy9-moderni.json`, p-11 · ratkaisu.2

**NYT:**

> **Sijoitus:** $W = 4{,}136 \cdot 10^{-15}\,\text{eV s} \cdot 5{,}6 \cdot 10^{14}\,\text{Hz} = 2{,}30\,\text{eV}$.

**UUSI:**

> **Sijoitus:** $W = 4{,}136 \cdot 10^{-15}\,\text{eV s} \cdot 5{,}6 \cdot 10^{14}\,\text{Hz} = 2{,}32\,\text{eV}$.

**fi**, `content/fi/FY9/pankki/fy9-moderni.json`, p-20 · ratkaisu.2

**NYT:**

> **Sijoitus:** $h = 1{,}602 \cdot 10^{-19}\,\text{C} \cdot 4{,}17 \cdot 10^{-15}\,\text{V s} = 6{,}67 \cdot 10^{-34}\,\text{J s}$.

**UUSI:**

> **Sijoitus:** $h = 1{,}602 \cdot 10^{-19}\,\text{C} \cdot 4{,}17 \cdot 10^{-15}\,\text{V s} = 6{,}68 \cdot 10^{-34}\,\text{J s}$.

**en**, `content/en/FY9/pankki/fy9-moderni.json`, p-11 · ratkaisu.2

**NYT:**

> **Substitution:** $W = 4.136 \cdot 10^{-15}\,\text{eV s} \cdot 5.6 \cdot 10^{14}\,\text{Hz} = 2.30\,\text{eV}$.

**UUSI:**

> **Substitution:** $W = 4.136 \cdot 10^{-15}\,\text{eV s} \cdot 5.6 \cdot 10^{14}\,\text{Hz} = 2.32\,\text{eV}$.

**en**, `content/en/FY9/pankki/fy9-moderni.json`, p-20 · ratkaisu.2

**NYT:**

> **Substitution:** $h = 1.602 \cdot 10^{-19}\,\text{C} \cdot 4.17 \cdot 10^{-15}\,\text{V s} = 6.67 \cdot 10^{-34}\,\text{J s}$.

**UUSI:**

> **Substitution:** $h = 1.602 \cdot 10^{-19}\,\text{C} \cdot 4.17 \cdot 10^{-15}\,\text{V s} = 6.68 \cdot 10^{-34}\,\text{J s}$.

**fi-easy**, `content/fi-easy/FY9/pankki/fy9-moderni.json`, p-11 · ratkaisu.2

**NYT:**

> **Sijoitus:** $W = 4{,}136 \cdot 10^{-15}\,\text{eV s} \cdot 5{,}6 \cdot 10^{14}\,\text{Hz} = 2{,}30\,\text{eV}$.

**UUSI:**

> **Sijoitus:** $W = 4{,}136 \cdot 10^{-15}\,\text{eV s} \cdot 5{,}6 \cdot 10^{14}\,\text{Hz} = 2{,}32\,\text{eV}$.

**fi-easy**, `content/fi-easy/FY9/pankki/fy9-moderni.json`, p-20 · ratkaisu.2

**NYT:**

> **Sijoitus:** $h = 1{,}602 \cdot 10^{-19}\,\text{C} \cdot 4{,}17 \cdot 10^{-15}\,\text{V s} = 6{,}67 \cdot 10^{-34}\,\text{J s}$.

**UUSI:**

> **Sijoitus:** $h = 1{,}602 \cdot 10^{-19}\,\text{C} \cdot 4{,}17 \cdot 10^{-15}\,\text{V s} = 6{,}68 \cdot 10^{-34}\,\text{J s}$.

## F7

**Miksi:** 10⁴ : 100 = 100.

**fi**, `content/fi/FY9/pankki/fy9-moderni.json`, p-27 · 0.feedback

**NYT:**

> Atomi olisi satoja kertoja tätä suurempi.

**UUSI:**

> Atomi olisi sata kertaa tätä suurempi.

**en**, `content/en/FY9/pankki/fy9-moderni.json`, p-27 · 0.feedback

**NYT:**

> The atom would be hundreds of times larger than this.

**UUSI:**

> The atom would be a hundred times larger than this.

**fi-easy**, `content/fi-easy/FY9/pankki/fy9-moderni.json`, p-27 · 0.feedback

**NYT:**

> Atomi olisi satoja kertoja tätä suurempi.

**UUSI:**

> Atomi olisi sata kertaa tätä suurempi.

## F8

**Miksi:** Tausta on 0,05–0,30 µSv/h ja tulos 16 µSv/h, joten suhde on 53–320.

**fi**, `content/fi/units/fy9-moderni/inquiry.json`, suojaus · 16.solution

**NYT:**

> Tulos on edelleen satoja kertoja suurempi kuin ulkoilman taustasäteily, joten varastossa ei pidä oleskella turhaan.

**UUSI:**

> Tulos on edelleen noin $50$–$300$ kertaa niin suuri kuin ulkoilman taustasäteily, joten varastossa ei pidä oleskella turhaan.

**en**, `content/en/units/fy9-moderni/inquiry.json`, suojaus · 16.solution

**NYT:**

> The result is still hundreds of times larger than the outdoor background radiation, so nobody should stay in the storeroom without need.

**UUSI:**

> The result is still about $50$–$300$ times as large as the outdoor background radiation, so nobody should stay in the storeroom without need.

**fi-easy**, `content/fi-easy/units/fy9-moderni/inquiry.json`, suojaus · 16.solution

**NYT:**

> Tulos on silti satoja kertoja suurempi kuin ulkoilman taustasäteily.

**UUSI:**

> Tulos on silti noin $50$–$300$ kertaa niin suuri kuin ulkoilman taustasäteily.

## F9

**Miksi:** Alkuperäinen pitoisuus on 2400 Bq/kg, ja 1200 on sen puolikas. Helppo suomi oli oikein.

**fi**, `content/fi/units/fy9-moderni/sovella/solutions.md`, rivi 29

**NYT:**

> **Järkevyys:** Aikaa on kulunut vähän yli yksi puoliintumisaika, joten pitoisuuden on oltava vähän alle puolet alkuperäisestä $1200\,\tfrac{\text{Bq}}{\text{kg}}$:sta. Tulos on sitä.

**UUSI:**

> **Järkevyys:** Aikaa on kulunut vähän yli yksi puoliintumisaika, joten pitoisuuden on oltava vähän alle puolet alkuperäisestä eli vähän alle $1200\,\tfrac{\text{Bq}}{\text{kg}}$. Tulos sopii tähän.

**en**, `content/en/units/fy9-moderni/sovella/solutions.md`, rivi 29

**NYT:**

> **Reasonableness:** A little over one half-life has passed, so the concentration must be a little under half of the original, $1200\,\tfrac{\text{Bq}}{\text{kg}}$. The result is just that.

**UUSI:**

> **Reasonableness:** A little over one half-life has passed, so the concentration must be a little under half of the original, that is, a little under $1200\,\tfrac{\text{Bq}}{\text{kg}}$. The result fits this.

## F10

**Miksi:** 365 nm on ultraviolettia ja 505 nm sinivihreää.

**fi**, `content/fi/units/fy9-moderni/sovella/solutions.md`, rivi 280

**NYT:**

> **Järkevyys:** Rajataajuutta vastaa aallonpituus $\tfrac{c}{f_0} \approx 552\,\text{nm}$, vihreää valoa, joten keltainen $590\,\text{nm}$:n valo on rajan väärällä puolella ja kaikki mitatut violetit ja siniset aallonpituudet oikealla puolella, kuten taulukossa.

**UUSI:**

> **Järkevyys:** Rajataajuutta vastaa aallonpituus $\tfrac{c}{f_0} \approx 552\,\text{nm}$, vihreää valoa, joten keltainen $590\,\text{nm}$:n valo on rajan väärällä puolella ja kaikki lyhyemmät mitatut aallonpituudet ($365$–$505\,\text{nm}$) oikealla puolella, kuten taulukossa.

**en**, `content/en/units/fy9-moderni/sovella/solutions.md`, rivi 280

**NYT:**

> **Reasonableness:** The threshold frequency corresponds to the wavelength $\tfrac{c}{f_0} \approx 552\,\text{nm}$, green light, so yellow $590\,\text{nm}$ light is on the wrong side of the limit and all the measured violet and blue wavelengths on the right side, as in the table.

**UUSI:**

> **Reasonableness:** The threshold frequency corresponds to the wavelength $\tfrac{c}{f_0} \approx 552\,\text{nm}$, green light, so yellow $590\,\text{nm}$ light is on the wrong side of the limit and all the shorter measured wavelengths ($365$–$505\,\text{nm}$) on the right side, as in the table.

**fi-easy**, `content/fi-easy/units/fy9-moderni/sovella/solutions.md`, rivi 280

**NYT:**

> Kaikki mitatut violetit ja siniset aallonpituudet ovat oikealla puolella, kuten taulukossa.

**UUSI:**

> Kaikki lyhyemmät mitatut aallonpituudet ($365$–$505\,\text{nm}$) ovat oikealla puolella, kuten taulukossa.

## H5

**Miksi:** Sana taipuu rengas : renkaan (vain fi ja fi-easy).

**fi**, `content/fi/units/fy9-harjoituskoe/sovella/tasks.json`, fy9-harjoituskoe-s11 c · 2.text

**NYT:**

> Kuinka suuri teho muuttuu rengossa keskimäärin sisäenergiaksi?

**UUSI:**

> Kuinka suuri teho muuttuu renkaassa keskimäärin sisäenergiaksi?

**fi**, `content/fi/units/fy9-harjoituskoe/sovella/tasks.json`, fy9-harjoituskoe-s11 d · 3.text

**NYT:**

> Mihin suuntaan rengon virta kiertää ja miksi?

**UUSI:**

> Mihin suuntaan renkaan virta kiertää ja miksi?

**fi-easy**, `content/fi-easy/units/fy9-harjoituskoe/sovella/tasks.json`, fy9-harjoituskoe-s11 c · 2.text

**NYT:**

> Kuinka suuri teho muuttuu rengossa keskimäärin sisäenergiaksi?

**UUSI:**

> Kuinka suuri teho muuttuu renkaassa keskimäärin sisäenergiaksi?

## H6

**Miksi:** f₁ = 65,496 Hz, joten 3f₁ = 196,5 Hz ja 5f₁ = 327,5 Hz.

**fi**, `content/fi/units/fy9-harjoituskoe/sovella/solutions.md`, rivi 165

**NYT:**

> Lisäksi tulpatussa pillissä voi syntyä vain perustaajuuden parittomia kerrannaisia $3f_1, 5f_1, \ldots$ ($197\,\text{Hz}$, $328\,\text{Hz}$, …), koska suljetussa päässä on aina oltava solmu.

**UUSI:**

> Lisäksi tulpatussa pillissä voi syntyä vain perustaajuuden parittomia kerrannaisia $3f_1, 5f_1, \ldots$ ($196\,\text{Hz}$, $327\,\text{Hz}$, …), koska suljetussa päässä on aina oltava solmu.

**en**, `content/en/units/fy9-harjoituskoe/sovella/solutions.md`, rivi 165

**NYT:**

> In addition, a stopped pipe can produce only the odd multiples of the fundamental frequency, $3f_1, 5f_1, \ldots$ ($197\,\text{Hz}$, $328\,\text{Hz}$, …), because there must always be a node at the closed end.

**UUSI:**

> In addition, a stopped pipe can produce only the odd multiples of the fundamental frequency, $3f_1, 5f_1, \ldots$ ($196\,\text{Hz}$, $327\,\text{Hz}$, …), because there must always be a node at the closed end.

**fi-easy**, `content/fi-easy/units/fy9-harjoituskoe/sovella/solutions.md`, rivi 165

**NYT:**

> Lisäksi tulpatussa pillissä voi syntyä vain perustaajuuden parittomia kerrannaisia $3f_1, 5f_1, \ldots$ ($197\,\text{Hz}$, $328\,\text{Hz}$, …).

**UUSI:**

> Lisäksi tulpatussa pillissä voi syntyä vain perustaajuuden parittomia kerrannaisia $3f_1, 5f_1, \ldots$ ($196\,\text{Hz}$, $327\,\text{Hz}$, …).

## K2

**Miksi:** Langan resistanssi on 0,50–2,99 Ω, ja kosketusresistanssi on noin 0,4 Ω.

**fi**, `content/fi/units/fy9-koe/sovella/solutions.md`, rivi 63

**NYT:**

> Mitattavan resistanssin pitää olla selvästi suurempi kuin kosketusresistanssi ja mittarien erotuskyky.

**UUSI:**

> Mitattavan resistanssin pitää olla suurempi kuin kosketusresistanssi ja selvästi suurempi kuin mittarien erotuskyky.

**fi**, `content/fi/units/fy9-koe/sovella/solutions.md`, rivi 64

**NYT:**

> Samanpaksuisen $0{,}2$–$1{,}2\,\text{m}$ pitkän langan resistanssi on siksi konstantaanilla muutaman ohmin, mutta kuparilla vain noin $0{,}02$–$0{,}1\,\Omega$.

**UUSI:**

> Samanpaksuisen $0{,}2$–$1{,}2\,\text{m}$ pitkän langan resistanssi on siksi konstantaanilla noin $0{,}5$–$3\,\Omega$, mutta kuparilla vain noin $0{,}02$–$0{,}1\,\Omega$.

**fi**, `content/fi/units/fy9-koe/sovella/tasks.json`, fy9-koe-s2 a · 0.detail

**NYT:**

> Siksi $0{,}2$–$1{,}2\,\text{m}$ pitkän langan resistanssi on muutaman ohmin ja selvästi suurempi kuin kosketusresistanssi ja mittarin erotuskyky; kuparilangalla se olisi vain noin $0{,}02$–$0{,}1\,\Omega$.

**UUSI:**

> Siksi $0{,}2$–$1{,}2\,\text{m}$ pitkän langan resistanssi on noin $0{,}5$–$3\,\Omega$, joten se on suurempi kuin kosketusresistanssi ja selvästi suurempi kuin mittarin erotuskyky; kuparilangalla se olisi vain noin $0{,}02$–$0{,}1\,\Omega$.

**en**, `content/en/units/fy9-koe/sovella/solutions.md`, rivi 63

**NYT:**

> The resistance to be measured must be clearly greater than the contact resistance and the resolution of the meters.

**UUSI:**

> The resistance to be measured must be greater than the contact resistance and clearly greater than the resolution of the meters.

**en**, `content/en/units/fy9-koe/sovella/solutions.md`, rivi 64

**NYT:**

> A wire of the same thickness and $0.2$–$1.2\,\text{m}$ long therefore has a resistance of a few ohms when made of constantan, but only about $0.02$–$0.1\,\Omega$ when made of copper.

**UUSI:**

> A wire of the same thickness and $0.2$–$1.2\,\text{m}$ long therefore has a resistance of about $0.5$–$3\,\Omega$ when made of constantan, but only about $0.02$–$0.1\,\Omega$ when made of copper.

**en**, `content/en/units/fy9-koe/sovella/tasks.json`, fy9-koe-s2 a · 0.detail

**NYT:**

> So the resistance of a wire $0.2$–$1.2\,\text{m}$ long is a few ohms and clearly larger than the contact resistance and the resolution of the meter; for a copper wire it would be only about $0.02$–$0.1\,\Omega$.

**UUSI:**

> So the resistance of a wire $0.2$–$1.2\,\text{m}$ long is about $0.5$–$3\,\Omega$, so it is larger than the contact resistance and clearly larger than the resolution of the meter; for a copper wire it would be only about $0.02$–$0.1\,\Omega$.

**fi-easy**, `content/fi-easy/units/fy9-koe/sovella/solutions.md`, rivi 63

**NYT:**

> Mitattavan resistanssin pitää olla selvästi suurempi kuin kosketusresistanssi ja mittarien erotuskyky.

**UUSI:**

> Mitattavan resistanssin pitää olla suurempi kuin kosketusresistanssi ja selvästi suurempi kuin mittarien erotuskyky.

**fi-easy**, `content/fi-easy/units/fy9-koe/sovella/solutions.md`, rivi 64

**NYT:**

> Samanpaksuisen $0{,}2$–$1{,}2\,\text{m}$ pitkän langan resistanssi on siksi konstantaanilla muutaman ohmin.

**UUSI:**

> Samanpaksuisen $0{,}2$–$1{,}2\,\text{m}$ pitkän langan resistanssi on siksi konstantaanilla noin $0{,}5$–$3\,\Omega$.

**fi-easy**, `content/fi-easy/units/fy9-koe/sovella/tasks.json`, fy9-koe-s2 a · 0.detail

**NYT:**

> Siksi $0{,}2$–$1{,}2\,\text{m}$ pitkän langan resistanssi on muutaman ohmin. Se on selvästi suurempi kuin kosketusresistanssi ja mittarin erotuskyky.

**UUSI:**

> Siksi $0{,}2$–$1{,}2\,\text{m}$ pitkän langan resistanssi on noin $0{,}5$–$3\,\Omega$. Se on suurempi kuin kosketusresistanssi ja selvästi suurempi kuin mittarin erotuskyky.
