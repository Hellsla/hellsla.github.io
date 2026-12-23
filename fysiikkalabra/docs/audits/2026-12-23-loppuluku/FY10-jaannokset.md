# FY10: loppuluvun jäännökset, NYT ja UUSI (2026-12-23)

Kohdan 1 suositus A ja raportin 18 pientä kohtaa (luettelo lopussa) on hyväksytty koordinaattorin valtuutuksella B 910 (rivi B 924) ja viety
sisältöön. Kohta 2 odottaa opettajaa. Kaikki kohdat koskevat vain suomenkielisiä sivuja, koska näillä töillä ei ole muita kieliversioita.
Kuvat eivät muutu. Polut ovat kansiossa `fysiikkalabra/content/fi/tutkimukset/`.

## 1. Jäähtyminen: aloituslämpötila (raportin kohdan 23 jatko)

**Ongelma.** Ohje käskee sekoittaa vettä, jonka lämpötila on hieman yli 60 °C, ja aloittaa mittauksen noin 60 asteesta. Vesi kuitenkin
lämmittää lasin. Laskelma: 1 dl 62-asteista vettä ja 100–150 g:n lasi, joka on 22-asteinen, tasoittuvat noin 53–55 asteeseen. Mittausta
ei siis voi aloittaa 60 asteesta.

**Suositus A: aloitus noin 55 asteesta.** Vesi ei ole nykyistä kuumempaa.

`fy10-jaahtyminen/investigation.md`, rivi 114
- NYT: "ja aloita, kun veden lämpötila on noin $60\,{}^\circ\text{C}$."
- UUSI: "ja aloita, kun veden lämpötila on noin $55\,{}^\circ\text{C}$."

Rivi 155 (sekoitus hieman yli 60 asteeseen) ja opettajan sivu jäävät ennalleen. Mittaus toimii edelleen: 22-asteisessa huoneessa
lämpötilaero pienenee noin 33 asteesta neljäsosaan eli noin 8 asteeseen.

**Vaihtoehto B: sekoitus noin 70 asteeseen, aloitus noin 60 asteesta.** Laskelman mukaan vesi asettuu noin 59–62 asteeseen.

`fy10-jaahtyminen/investigation.md`, rivi 155
- NYT: "Sekoita kuumaan veteen viileää vettä niin, että lämpötila on hieman yli $60\,{}^\circ\text{C}$."
- UUSI: "Sekoita kuumaan veteen viileää vettä niin, että lämpötila on noin $70\,{}^\circ\text{C}$."

B:ssä opiskelija käsittelee kuumempaa vettä, joten se on turvallisuusasia ja kuuluu opettajalle.

## 2. Mikroaaltouuni: kuka uunia käyttää (raportin kohta 43)

**Ongelma.** Sivulla on kaksi sääntöä. Rivin 60 mukaan uunin käyttö kuuluu opettajalle. Rivi 65 käskee opiskelijaa kuumentamaan ja ottamaan
lautasen uunista, ja turvallisuuslista sallii käytön "vain opettajan luvalla ja valvonnassa".

**Tämä on turvallisuusohje, joten opettaja päättää.**

**Suositus A: opiskelija käyttää uunia opettajan luvalla ja valvonnassa.** Sama sääntö on jo turvallisuuslistassa.

`fy10-mikroaaltouuni/investigation.md`, rivi 60
- NYT: "Uunin käyttö ja alustan poisto kuuluvat opettajalle."
- UUSI: "Käytä uunia vain opettajan luvalla ja valvonnassa. Alustan poistaa opettaja."

**Vaihtoehto B: vain opettaja käyttää uunia.** Silloin rivi 60 jää ennalleen, ja rivi 65, turvallisuuslista ja opettajan sivu muutetaan
sen mukaisiksi. Tekstit kirjoitetaan, jos opettaja valitsee tämän.

## 3. Raportin pienet kohdat

Viety sisältöön raportin (`FY10.md`) muodossa UUSI: 13, 16, 20, 21, 22, 24, 28, 30, 32, 40, 49, 52, 58, 62, 65, 68 ja 71. Kohta 53
(`fy10-muuntaja/investigation.md`, rivi 50) on koordinaattorin muodossa:

- NYT: "Vaihtosuureiden mittari näyttää **tehollisen arvon**: se on valittu niin,"
- UUSI: "Vaihtosuureiden mittari ilmoittaa **tehollisen arvon**. Tavallinen mittari näyttää sen oikein vain, kun vaihtelu on siniaaltoa; true RMS -mittari näyttää sen oikein muulloinkin. Tehollinen arvo on valittu niin,"

Kohta 13 (`fy10-heiluri`) sai katselmoinnin jälkeen selvemmän muodon (koordinaattorin hyväksyntä, B 924): `investigation.json`
"kulmamittari suuren kulman mittaamiseen tarkistusmittauksessa ja laajennukseen" ja `teacher.md` "Suuren kulman mittaamiseen
tarkistusmittauksessa ja laajennukseen tarvitaan kulmamittari."

Yhä tekemättä: pariston aloituskuvan johtojen värit (45), `lang/`-teksti (73, oma pull request), epävarmat kohdat 6, 56 ja 70 sekä FY10:n
tila `planning`.
