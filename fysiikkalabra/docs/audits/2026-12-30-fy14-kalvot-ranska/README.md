# FY14-kalvot: ranskan sivut (työjono 120.2)

Luonnos. Opettaja hyväksyy kalvot ennen julkaisua.

## Kalvosarjat

| sivu | kalvoja | testi (`--deck`) |
|---|---|---|
| fy14-fr-bonjour | 15 | 305 läpi, 0 virhettä |
| fy14-fr-cadarache | 14 | 283 läpi, 0 virhettä |
| fy14-fr-cafe | 15 | 305 läpi, 0 virhettä |
| fy14-fr-lire | 15 | 305 läpi, 0 virhettä |
| fy14-fr-nombres | 14 | 283 läpi, 0 virhettä |

`--shard common`: 949 läpi, 0 virhettä. Rakenne on sama kuin fuusiosivujen englanninkielisissä sarjoissa (EN ja FI näppäimellä T);
jaettuja skriptejä ei muutettu. Joillakin tekstikalvoilla testi varoittaa tyhjästä tilasta (varoitus, ei virhe).

Kontaktiarkit: `<sivu>-kaikki.jpg` (EN) ja `<sivu>-fi.jpg` (suomi näkyvissä). `bonjour-1920/`: ensimmäisen sarjan kalvot 1920×1080.

Ranskan kielelle on tehty yksi riippumaton tarkistus (ks. alla). Tiede-, ulkoasu- tai pedagogiikkatarkastusta ei ole tehty.

## Koordinaattorin pyytämät korjaukset

- Fraasilistoissa ranskankielinen fraasi on omalla rivillään ja merkitys sen alla; näillä kalvoilla ei ole sanastopalkkia.
- Ranskankielisessä tekstissä on typografinen heittomerkki (’), eikä välimerkki ? ! : putoa yksin seuraavalle riville.
- bonjour: kalvon 3 kuvateksti on heti kuvan alla; tu/vous-henkilöt eivät mene päällekkäin. Kahvilan tarjoilija on piirretty kuten sivun kuvassa.

### Toinen kierros

- Englanninkieliset sanat poistettiin kuvista (finlandais: selitys tekstissä; WEST-pylväissä vuodet, päivämäärät tekstissä; kerrostalossa ”1. kerros / 2. kerros”).
- bonjourin tu/vous-kysymyksille, cadarachen ja café’n omille lauseille lisättiin merkitykset.
- cadarache: henkilökuvake työntekijämäärissä (yksikkö sanana tekstissä), kokonaiset virkkeet, kartassa N-nuoli ja Toulon siirretty vain kalvon kopiossa (sivun kartassa on sama päällekkäisyys), laboratorio omana kysymyksenään.
- café: otsikkonumerot 1–5 kuten kuvassa, selitys kunkin kupin alla, ”roolipeli”. lire ja nombres: koordinaattorin sanamuodot.
- Poikkeama pyydetystä: ”Konsonantin edellä loppukonsonantti on mykkä” rajattiin sanoihin six ja dix, koska se ei päde esimerkiksi sanaan sept.

### Kolmas kierros

- Lyijykynäkalvojen kaksipalstaiset fraasilistat ovat nyt rivejä (fraasi ja merkitys vierekkäin), koska jaettu tyyli aloittaa oikean palstan alempaa.
- bonjour: ”Voin hyvin, kiitos. (vous-muotoon)”. lire: vastaus kertoo vain kappaleen ennätyksen.
- Riippumaton ranskan tarkistus oli tehty edellisen kierroksen lopussa; sitä ei ajettu uudelleen.

### Neljäs kierros

- cadarache 9 ja 13 sekä café 14 palautettiin kahteen palstaan (merkitys fraasin alla); riveinä ne olivat sekavia. Muut fraasilistat ovat rivejä. `kolme-kalvoa.jpg` näyttää nämä kolme.
- `main` yhdistettiin haaraan (#2230); testit ajettiin uudelleen: bonjour, cafe, lire 320, cadarache, nombres 297, common 954, 0 virhettä. (Yllä olevat testiluvut ovat ennen yhdistämistä.)

## Riippumaton ranskan tarkistus

Yksi erillinen tarkastaja luki kaikki viisi sarjaa (noin 149 k). Oikeinkirjoituksessa, aksenteissa, artikkeleissa, typografiassa, ääntämisohjeissa ja sidontaesimerkeissä ei virheitä. Korjattu:

- nombres: ”paino kertoo ykköset” ei päde, kun lauseen lopussa on euros; lisätty 71 = soixante et onze.
- bonjour: sidonta on ”usein”, ei aina; nasaalivokaalisääntö (ei ennen n:ää tai m:ää); loppu-e (ei je, le); ”sinun nimesi”.
- lire: päätetaulukon jako electric-ité. Lisäksi ”olkaa hyvä” (cadarache) ja ”Je vais bien, merci” -selitys.

Sivun `fy14-fr-bonjour/unit.md` nasaali- ja sidontasääntö korjattiin myöhemmin samoiksi kuin kalvoissa (delta-katselmoinnit science, pedagogy, visual: PASS).

## Ehdotus: sivun kartta (`kartta-nyt-uusi.png`)

Sivun kartassa N-nuoli koskee nimeä Aix-en-Provence ja Toulon on rantaviivalla. Sivun kuvaa ei ole muutettu. Ehdotettu muutos `lessons/units/fy14-fr-cadarache/figures.py`:hyn: Toulon-nimi kokonaan maalle pisteen yläpuolelle (`("Toulon", 5.928, 43.124, "middle", -4, -48)`), nuoli kohtaan `P(5.90, 43.27)` (nyt `P(5.93, 43.34)`) ja ”ITER et Cadarache” irti jokiviivasta (`f.tex(x + 150, y + 74, …)`). Kalvojen kartta on ennallaan (nuoli siirretty, Toulon pisteen alla rantaviivalla).

## Sama yleistys muualla (ei muutettu)

- `fy14-fr-bonjour/unit.md` r. 43–44: ”neither is a final -e” (kalvoissa rajattu: ei sanoissa je tai le).

## Mikä ei ole sanasta sanaan sivulta

- Kalvojen englanninkieliset tekstit on lyhennetty ja muotoiltu sivun tekstistä; kaikki suomennokset ovat uusia.
  Ranskankieliset kappaleet lire-sarjassa ovat sivun omat ja samat kummallakin kielellä.
- Fraasien merkityksistä osa on omia käännöksiäni (esim. Merci beaucoup, c'est très gentil; Vous avez choisi ?; Au revoir).
- Itse laaditut väärät vastausvaihtoehdot: bonjour (Salut!, Bonjour, madame), cadarache (≈ 13 ja ≈ 39 min),
  nombres (8 · 10, 60 + 20, 87 € ja 77 €). Lire-sarjan vaihtoehdot ovat sivun tehtävästä.
- Uudet piirrokset: tu/vous-henkilöt, tervehdyskortit (aurinko, kuu), puhekuplat, mykät kirjaimet, finlandais(e),
  ääntämisohje bõ-ŽUR, sidontakaaret, taulukot, CEA- ja CNRS-laatikot, WEST-pylväät, kerrostalo, kahvilakeskustelun
  viisi vaihetta, kahvikupit, tarjoilija ja asiakas, 50 → 500 MW, hintalappu, deux euros / croissants (dö krwa-SÃ).
- Kerrostalokuvan ”1. kerros” (rez-de-chaussée) ja ”2. kerros” (premier étage) ovat omia suomennoksiani.
- Sivujen omat kuvat (kartta, asemapiirros) on käytetty uudelleen; l':n heittomerkki on muutettu piirtoteknisesti.
- Valokuvat ovat sivuilta, tekijätiedot kuvan alla: Johannes Reimer (CC BY 4.0), zoetnet (CC BY 2.0),
  Lauri Hellsten (© kaikki oikeudet pidätetään).
- WEST-ennätys (2 322 s, 10.12.2026) ja ”marraskuussa 2026” ovat sivun omia tietoja sellaisinaan.
- Ranskan tarkistuksen tarkennukset (yllä) poikkeavat paikoin sivun sanamuodosta.
- Cadarachen asemapiirroksen vastaus ”toinen ovi” perustuu sivun ilmaukseen.

## Uudet sanaston termit (`assets/shared/oppituntikalvot/sanasto.json`, lisätty loppuun)

| id | näkyvä sana | suomeksi |
|---|---|---|
| fr-bonjour | bonjour | hyvää päivää |
| fr-bonsoir | bonsoir | hyvää iltaa |
| fr-salut | salut | hei, heippa |
| fr-tu | tu | sinä |
| fr-vous | vous | te (teitittely) |
| research-centre | research centre | tutkimuskeskus |
| silent-letter | silent letter | mykkä kirjain |
| nasal-vowel | nasal vowel | nasaalivokaali |
| fr-liaison | liaison | sidonta (liaison) |
| fr-excusez | excusez-moi | anteeksi |
| fr-rez | rez-de-chaussée | pohjakerros |
| fr-etage | premier étage | toinen kerros |
| fr-voudrais | je voudrais | haluaisin |
| fr-addition | l’addition | lasku |
| fr-aimant | aimants | magneetit |
| fr-chantier | chantier | työmaa |
| fr-actuel | actuel | nykyinen |
| fr-euro | centime | sentti (euron sadasosa) |
| magnet | magnet | magneetti |

Tarkista erityisesti: liaison (sidonta), premier étage (toinen kerros), rez-de-chaussée (pohjakerros).
