# FY5–FY6: esimerkkikokeet ja Sovella itsenäisesti

Lähteet: FY5 `refs/remotes/kk/1892`, FY6 `refs/remotes/kk/1894`. Polut ovat muotoa `fysiikkalabra/content/fi/FYn/{koe,sovella}/`.
Laskin luvut Pythonilla tehtävänannoista ja vertasin ne ratkaisuihin, kriteereihin ja `answer`-kenttiin.

**Tulos:** 1 laskuvirhe, 8 epäselvää, 10 pientä. Kaikki muut lopputulokset, monivalintojen avaimet ja pistesummat täsmäävät.
Pistesummat: FY5 koe 20 + 2·15 + 20 = 70, FY6 koe samoin 70. Sovella FY5 18 + 15 + 14 + 17, FY6 15 + 15 + 16 + 14.
Luvut ovat samat en- ja fi-easy-versioissa, joten korjaukset koskevat kaikkia kolmea kieltä.

Kohdat, jotka löytyivät myös saman kansion vanhasta `review/science.md`-katselmoinnista (Polish, yhä korjaamatta), on merkitty [K].
Virhe V1 ja kohdat E1, E8, P1, P2, P4, P7, P8 ja P9 huomasin tai varmistin vasta sen avulla; laskin ja luin ne itse uudelleen.

## Virheet

### V1. FY5 koe, fy5-k4 c, solutions.md (Sijoitus ja Järkevyys) ja tasks.json (3. kriteeri) [K]
- **NYT:** `g = 4π² / (4,02 s²/m) ≈ 9,83 m/s²`
- **UUSI:** `k = (5,31 − 0,49)/(1,30 − 0,10) ≈ 4,017 s²/m` ja `g = 4π² / (4,017 s²/m) ≈ 9,83 m/s²`
- **Miksi:** 4π²/4,02 = 9,820 eli 9,82. Arvo 9,83 tulee vain pyöristämättömästä kulmakertoimesta 4,0167. Oppilas, joka laskee näkyvillä luvuilla, saa eri tuloksen kuin malli. Lopullinen vastaus 9,8 m/s² on oikein. Kriteerin teksti "Kulmakerroin noin 4,02 ja g ≈ 9,83" muutetaan samalla tavalla.

## Epäselvät: hyvä vastaus voi jäädä ilman pistettä

### E1. FY6 koe, fy6-k1 b, tasks.json [K]
- **NYT:** Kokeen johdanto: "Jännitelähteiden sisäinen resistanssi on merkityksetön, ellei tehtävässä toisin sanota." Kohta b ei sano toisin.
- **UUSI:** Lisää b-kohtaan: "Pariston sisäinen resistanssi otetaan tässä huomioon."
- **Miksi:** Oikea vastaus "Lamppu sammuu" perustuu ratkaisussa pariston sisäiseen resistanssiin. Johdannon mallilla napajännite ei laske, joten perustelu on ristiriidassa johdannon kanssa. Avain on silti ainoa sopiva vaihtoehto.

### E2. FY6 koe, fy6-k7 e, 1. kriteeri
- **NYT:** Kriteeri vaatii: "…ja kirjoitin, että se ylittää sulakkeen nimellisvirran 125 A". Kysymys pyytää vain virran, tehot, paremman kytkennän ja jännitteen rajoituksen.
- **UUSI:** Lisää kysymykseen: "Vertaa virtaa kaapelin sulakkeen nimellisvirtaan."
- **Miksi:** Sulakevertailua ei pyydetä, joten oikein laskettu 391 A ei täytä kriteeriä kokonaan.

### E3. FY6 koe, fy6-k7 d, 3. kriteeri
- **NYT:** "…aiheuttaa valokaaren tai tulipalon vaaran, minkä vuoksi akuston lähellä käytetään eristettyjä työkaluja."
- **UUSI:** Poista kriteeristä loppu "minkä vuoksi … eristettyjä työkaluja" (se voi jäädä malliratkaisuun).
- **Miksi:** Kysymys pyytää virran ja vaarat, ei suojautumiskeinoa.

### E4. FY6 Sovella, fy6-s3 c, 2. ja 3. kriteeri
- **NYT:** Kysymys: "Selitä, miksi mitattu nopeus poikkeaa b-kohdan tuloksesta, ja päättele, minne sähkökentän tekemä työ jää." Kriteerit vaativat luvut 5,0·10⁻⁹ J, 3,6·10⁻⁸ J ja 3,1·10⁻⁸ J.
- **UUSI:** "Selitä, miksi mitattu nopeus poikkeaa b-kohdan tuloksesta. Laske, kuinka suuri osa sähkökentän tekemästä työstä muuttuu liike-energiaksi, ja päättele, minne loput siirtyy."
- **Miksi:** Laskemista ei pyydetä. Oikea sanallinen selitys menettää ainakin 1 pisteen neljästä.

### E5. FY6 Sovella, fy6-s4 c, 3. kriteeri (`reasonableness`)
- **NYT:** Kysymys: "Kuinka suuri on kondensaattorista salaman aikana kulkenut keskimääräinen virta?" Yksi piste kolmesta tulee järkevyyden arviosta (keskiteho 6,9 kW ja vertailu paristoon).
- **UUSI:** Lisää kysymykseen: "Vertaa tulosta virtaan, jonka pieni paristo voi antaa." Vaihtoehto: vaihda kriteeriksi `units_precision`, "I ≈ 26 A".
- **Miksi:** Täysin oikea vastaus 26 A saa vain 2/3 pistettä, eikä oikeasta yksiköstä ja pyöristyksestä saa pistettä lainkaan.

### E6. FY5 Sovella, fy5-s1 c, 3. kriteeri
- **NYT:** Kysymys: "Arvioi ehdotusta." Kriteeri: "Laskin, että vastapainoa voi lisätä enintään noin 1,9 t ja että kärjen suurin kuorma olisi silloin noin 3,0 t."
- **UUSI:** "Arvioi ehdotusta laskemalla. Kuinka paljon vastapainoa voi enintään lisätä, ja kuinka suuri kärjen suurin kuorma silloin on?"
- **Miksi:** Hyvä arvio (tyhjän nosturin momentti 608 kNm > 600 kNm, ehdotus ei käy) menettää pisteen laskusta, jota ei pyydetty. Luvut ovat oikein: 1,92 t ja 3,06 t.

### E7. FY5 koe, fy5-k7 e, 3.–5. kriteeri
- **NYT:** Kysymys: "…arvioi, mitkä mallin oletukset rajoittavat arvion luotettavuutta." Kriteerit vaativat kaksi rajoitusta vaikutuksineen ja maininnan, että lyhytkin tauko moninkertaistaa annoksen.
- **UUSI:** "Suosittele järjestäjälle ratkaisua b–e-kohtien laskujen perusteella ja ota huomioon myös tauot ilman suojaimia. Nimeä kaksi mallin oletusta, jotka rajoittavat arvion luotettavuutta, ja kerro, miten ne vaikuttavat tulokseen."
- **Miksi:** Rajoitusten määrää ja taukojen huomioimista ei sanota. "Hyväksytään myös" -kohdan muu perusteltu suositus ei saa taukokriteerin pistettä.

### E8. FY5 Sovella, fy5-s4 d, "Hyväksytään myös" [K]
- **NYT:** Intensiteeteistä (I₂ = 4I₁) laskeva saa kohdan d rastit *Kirjoitin lähtöyhtälön ja ratkaisin…* ja *Kirjoitin vastaukseen yksikön ja pyöristin…*.
- **UUSI:** Lisää listaan myös rasti *Kirjoitin, että puolet pienempi etäisyys nelinkertaistaa intensiteetin…* (d).
- **Miksi:** Hyväksytty tapa sisältää nelinkertaistumisen ja antaa saman tason 94 dB, mutta 1. kriteerin piste puuttuu listasta.

## Pienet

- **P1. FY5 koe, fy5-k6 a** [K]. NYT: "v ≈ 333 m/s". UUSI: "noin 330 m/s (laskimen arvo 333 m/s)" ja kriteeriin "330 tai 333 m/s". Miksi: t = 0,090 s on annettu kahdella merkitsevällä numerolla. Järkevyys-kohtien 333 voi jäädä vertailuarvoksi.
- **P2. FY5 Sovella, fy5-s3 c** [K]. NYT: "jaksonajassa vain 0,02 s … joten satunnainen vaihtelu ei selitä leikkauskohtaa 0,028 s²". UUSI: perustele vain pisteiden hajonnalla (enintään 0,005 s²). Miksi: 0,02 s jaksonajassa on T²:ssa 2T·ΔT = 0,019–0,034 s² eli samaa luokkaa kuin 0,028 s².
- **P3. FY5 koe, fy5-k2 c, 1. kriteeri.** NYT: kysytään "Miten pultin voima muuttuu?", mutta piste vaatii myös syyn ja sen, että tuen kohdalla pultin voimaa tarvitaan vielä. UUSI: "Miten pultin voima muuttuu? Perustele." ja kriteeristä pois tuen kohdan maininta. Miksi: perustelua ei pyydetä.
- **P4. FY5 koe, fy5-k1 d, ratkaisu** [K]. NYT: "Luku 2,4 on lähempänä lukua 1 kuin lukua 10". UUSI: "Kerroin 2,4 on alle 3, joten suuruusluokka on 10⁻⁷ N". Miksi: fi-easy käyttää rajaa 3. Nykyinen perustelu antaisi väärän rajan 5,5. Vastaus ei muutu.
- **P5. FY6 koe, fy6-k7 d.** NYT: "I_k ≈ 6 kA". UUSI: "I_k ≈ 6,4 kA (myös noin 6 kA käy arvioksi)". Miksi: laskun tulos on 6400 A ja lähtöarvoissa on vähintään kaksi numeroa; 6000 A jää myös `answer`-kentän ±5 %:n ulkopuolelle.
- **P6. `answer`-kentän toleranssi ja sanallisesti hyväksytty väli ovat ristiriidassa.** Näillä sivuilla ei ole automaattista vastauskenttää, joten tämä ei nyt vaikuta oppilaan pisteisiin.
  - FY5 Sovella s2 b: hyväksytään 1,8–2,0·10²⁷ kg, toleranssi 0,04 antaa 1,82–1,98. UUSI 0,06.
  - FY5 Sovella s4 a: hyväksytään 240–260 Hz, toleranssi 0,02 antaa 245–255. UUSI 0,04.
  - FY5 Sovella s1 b [K]: arvo 2580 kg ja toleranssi 0,04 päästävät läpi 2,6 t, jonka ratkaisu hylkää. UUSI 2540 kg ja 0,016 (väli 2499–2581 kg).
  - FY6 koe k2 d: hyväksytään 0,18–0,20 A, toleranssi 0,05 antaa 0,1796–0,1985. UUSI 0,06.
  - FY6 Sovella s1 c: b-kohdassa käy R_s = 1,1–1,3 Ω, josta osuus on 12–14 %, mutta toleranssi 0,05 antaa 12,4–13,7 %. UUSI 0,08.
- **P7. FY5 Sovella, fy5-s4 b** [K]. NYT: 20,0 °C ja 343 m/s annetaan viritykselle, ei mitatulle signaalille. UUSI: lisää "Signaali mitattiin virityksen aikana." Miksi: b-kohta käyttää nopeutta 343 m/s.
- **P8. FY6 Sovella, fy6-s1, Yleisiä virheitä** [K]. NYT: "tai R_s laskee U : I yksittäisestä mittauksesta". UUSI: "tai R_s lasketaan suhteena U : I yksittäisestä mittauksesta". Miksi: kielivirhe.
- **P9. FY6 Sovella, fy6-s2 d, Kysytty** [K]. NYT: "akuston virta I kolmella lampulla ja sulakkeen toiminta". UUSI: lisää "ja lamppujen jännite". Miksi: tehtävä kysyy jännitteen ja siitä saa pisteen.
- **P10. FY6 Sovella, fy6-s2 c, 4. kriteeri.** NYT: johtopäätöksen selite puhuu vain siitä, että lamput eivät ole riippumattomia ja mitä tapahtuisi, jos kaapelin resistanssi olisi nolla. UUSI: "Lamppu A kirkastuu, virta pienenee ja kaapeli lämpenee vähemmän, koska kaapelin jännitehäviö pienenee." Miksi: riippumattomuutta ja nollaresistanssia ei kysytä.

## Mitä en tarkistanut
- Kuvia en katsonut piirrettyinä. FY5:n tehtäväkuvat (k1 e, k1 i, k2, s1, s4) ja FY6:n k1 d, k1 f, k1 i ja k3 c tarkistin kuvakoodista tai kuvatekstistä. FY6 k6:n koejärjestelystä näin vain osan koodista, ja FY6 Sovellan kuvia en tarkistanut.
- Mallikuvaajien ja voimakuvioiden piirrosta (nuolten pituudet, pisteiden paikat) en tarkistanut.
- En- ja fi-easy-versioista vertasin skriptillä vain luvut, pisteet, avaimet ja toleranssit; kieltä ja kuvien sisäisiä tekstejä en.
- Lähdetietoja (Jupiterin kuut, valtioneuvoston asetus 85/2006, 120 V:n raja) en tarkistanut ulkoisista lähteistä.
- En arvioinut, riittääkö 120 minuuttia kokeeseen, enkä oppikirjan lukujen kattavuutta.
- Tehtävän fy5-s1 a- ja b-ratkaisun näin tiedostosta ennen omaa laskuani, joten niiden osalta ratkaisu ei ollut täysin itsenäinen.
