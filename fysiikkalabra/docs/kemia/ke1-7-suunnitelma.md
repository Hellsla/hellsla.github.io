# ke1-7 Ainemäärä ja moolimassa: lukusuunnitelma

Malliluku. Lukua, tehtäviä, kuvia tai simulaatiota ei ole vielä kirjoitettu. Merkinnät: `docs/chemistry-guardrails.md`.

## Tavoitteet

**LOPS 2019, KE1 Kemia ja minä** (sanatarkasti; [ePerusteet](../lops2019/kemia/eperusteet-kemia-lops2019.json), peruste 6828810). Luvun kannalta olennaiset:
- Keskeinen sisältö: "ainemäärä ja konsentraatio" (konsentraatio on luvussa ke1-8)
- Tavoite: "oppii käyttämään jaksollista järjestelmää kemiallisen päättelyn apuna"

**Tukimateriaali** (r. 266–271): "Ainemäärän ja konsentraation avulla tutustutaan kemian laskennalliseen luonteeseen" … "ensimmäiset peruslaskukaavat ja niihin liittyvät käsitteet."
Taidot: yksikkömuunnokset, merkitsevät numerot, kymmenpotenssit ja etuliitteet, suureyhtälön ratkaiseminen, ainemäärän laskeminen.

**Tällä tunnilla opit** (ehdotus):
- laskemaan yhdisteen moolimassan kaavasta
- muuntamaan massan ainemääräksi ja takaisin
- arvioimaan, montako hiukkasta näytteessä on

## Johdantokysymys
"Lasissa on vettä. Miten sen molekyylit voi laskea, vaikka yhtäkään ei näe?"

## Pohjatiedot
- atomin rakenne ja atomimassa (luku *Atomin rakenne ja elektronikuorimalli*)
- alkuaineen merkit ja jaksollinen järjestelmä (luku *Jaksollinen järjestelmä kemiallisen päättelyn apuna*)
- puhdas aine, alkuaine ja yhdiste (luku *Puhtaat aineet ja seokset*)
- ioni (yläkoulu; ioniyhdisteet käsitellään KE2:ssa, joten *kaavayksikkö* selitetään tässä vain lyhyesti)
- suure ja yksikkö, kymmenpotenssit (yläkoulu)

## Luvun kulku
1. **Pohdinta.** Riisipussissa on tuhansia jyviä. Miten määrän saa selville laskematta? (punnitaan 100, jaetaan massa). Kertaus: mitä kaava H₂O kertoo?
2. **Ennusta.** 10 g alumiinia ja 10 g rautaa: kummassa on enemmän atomeja? (alumiinissa)
3. **Tutki.** Vaaka ja hiukkaslaskuri: (a) sama massa, eri aineet, (b) sama ainemäärä, eri massat.
4. **Teoria**
   - Kemisti laskee hiukkaset punnitsemalla
   - Ainemäärä ja mooli; Avogadron vakio: $n = N/N_\mathrm{A}$
   - **Kaava: Ainemäärä ja moolimassa** $n = m/M$
   - Yhdisteen moolimassa (alaindeksit ja sulut)
   - Mitä hiukkasia lasketaan (atomi, molekyyli, ioni, kaavayksikkö)
5. **Esimerkit**
6. **Tehtävät**
7. **Testaa ja arvioi** (pohdintatehtävä: miksi resepti "yksi mooli kutakin" ei tarkoita "yksi gramma kutakin")

## Käsitteet
ainemäärä, mooli, Avogadron vakio, moolimassa, hiukkasten lukumäärä, kaavayksikkö, atomimassa.

## Keskeiset kaavat
$n = \dfrac{N}{N_\mathrm{A}}$ ja $n = \dfrac{m}{M}$, missä $N_\mathrm{A} \approx 6{,}022 \cdot 10^{23}\,\text{1/mol}$.

## Esimerkit
1. **Sokerin moolimassa.** $M(\mathrm{C_{12}H_{22}O_{11}}) = 12 \cdot 12{,}01 + 22 \cdot 1{,}008 + 11 \cdot 16{,}00 \approx 342{,}30\,\text{g/mol}$
2. **Vesilasi.** Vaaka näyttää vedelle 250 g (vaa'an lukema, kolme merkitsevää numeroa): $n \approx 13{,}9\,\text{mol}$, $N \approx 8{,}36 \cdot 10^{24}$ molekyyliä
3. **Takaisin vaakaan.** Kuinka monta grammaa on 0,150 mol ruokasuolaa? ($\approx 8{,}77$ g, *M* = 58,44 g/mol; Na:n ja Cl:n arvot vahvistetaan MAOL:sta)

## Tehtävien aiheet (vähintään 8 + 7 + 5)
- **Perus:** alkuaineen ja yhdisteen moolimassa; O vs. O₂; *m* → *n*; *n* → *m*; *n* → *N*; yksikön valinta; kaavan atomien laskeminen; käsitetehtävä "mikä mooli on"
- **Soveltava:** *m* → *N* kahdessa vaiheessa; mg ja kg; kahden näytteen vertailu; tietyn alkuaineen atomit yhdisteessä; Ca(OH)₂ ja kidevesi; elintarvikkeen sisältämän aineen (esim. suolan) ainemäärä pakkausmerkinnästä; virheen etsiminen ratkaisusta
- **Haastava:** tuntemattoman alkuaineen tunnistaminen moolimassasta; suuruusluokka-arvio (mooli riisinjyviä); mittaussuunnitelma "montako molekyyliä tipassa"; aineisto ja kuvaaja *m*(*n*), kulmakerroin = *M*; perusteltu vertailu kahdesta lisäravinteesta (esim. raudan määrä eri yhdisteissä; ei annosteluohjetta)

## Kotitutkimus (ehdotus)
Punnitse talousvaa'alla desilitra vettä ja desilitra sokeria. Laske kummankin ainemäärä ja molekyylien määrä. Pohdi, miksi tulos eroaa massojen suhteesta.
(Sokeri lasketaan sakkaroosina; rakeiden väliin jää ilmaa, mutta punnittu massa on silti oikea.)

## Simulaatioidea
**Punnitse ja laske.** Valitaan aine (Al, Fe, H₂O, NaCl) ja massa; näyttö kertoo *n* ja *N* sekä mitä *N* laskee (atomit, molekyylit, kaavayksiköt). Toinen näkymä: kaksi vaakakuppia, joissa sama massa tai sama ainemäärä.
Hiukkaset näytetään **mallina** (yksi piste = valtava määrä hiukkasia, sama arvo molemmissa kupeissa), ja se sanotaan.

## Kuvaideat
1. Aloituskuva: vesilasi ja suurennos vesimolekyyleistä (ei mittakaavassa)
2. Sovitut määrät rinnakkain: pari, tusina, mooli
3. Muuntokartta: *m* ↔ *n* ↔ *N*, nuolissa *M* ja *N*_A
4. Yksi mooli eri aineita vierekkäin, massat merkittyinä

## Yleiset virhekäsitykset
- mooli on molekyyli tai massan yksikkö
- sama massa sisältää saman määrän hiukkasia
- alaindeksi unohtuu tai sulkujen kerroin jää laskematta
- 1 mol O₂ sisältää 1 mol O-atomeja (oikea: 2 mol)
- NaCl:ssa on NaCl-molekyylejä
- moolimassa ja yhden molekyylin massa ovat sama asia

## Turvallisuus
Luvussa ei ole laboratoriotyötä. Kotitutkimuksessa vain elintarvikkeita ja talousvaakaa, ei kuumennusta eikä kemikaalien sekoittamista, mitään ei maisteta.
Ohjetta ei julkaista ilman opettajan lupaa.

## Kysymykset opettajalle
1. Käykö johdantokysymys?
2. Kuuluuko hiukkasten lukumäärä *N* = *n* · *N*_A tähän lukuun? Ehdotus: kyllä.
3. Konsentraatio vasta luvussa ke1-8, käykö?
4. Saako kotitutkimuksen ohjeen julkaista (elintarvikkeet ja talousvaaka)?
5. Lisätäänkö kemian kaavoja varten KaTeXin mhchem-laajennus (yksi tiedosto, jaettu muutos) ennen kirjoittamista? Ehdotus: kyllä.
6. Atomimassat MAOL:n taulukoista: taulukkoa ei ole repossa. Voitko vahvistaa arvot tai antaa sivun?
7. Litran tunnus l vai L? Ehdotus: l.
