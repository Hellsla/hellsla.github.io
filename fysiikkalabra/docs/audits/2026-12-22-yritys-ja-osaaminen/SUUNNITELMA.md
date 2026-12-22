# 88.7 Yritys ja osaaminen erikseen: suunnitelma (vaihe 1, vain docs)

Pohja: `docs/briefs/itsenainen-opiskelu-2026-12-13.md` §6.1, suunnitelman kohta 88.7 ja päätös 9 (merkkinä, ei lukuna eikä
prosenttina). Suunta on hyväksytty (B 416). **Tekstit, ulkoasu ja kohdan 6 valinnat odottavat opettajan hyväksyntää.**
Koodi on luettu mainista `3af5b7bc`.

Tavoite: opiskelija näkee tehtävän kohdalta, onko hän vain yrittänyt sitä vai menikö se heti oikein, ja tietää, mihin palata.

## 1. Mitä sivu nyt tallentaa ja näyttää

Kaikki on vain selaimessa.

| Tieto | Avain | Kirjoittaja | Näkyy |
|---|---|---|---|
| Tarkistetut kohdat: `{ parts:[n], of, done:ISO }` tehtävää kohti, yhteinen kaikille kielille | `ruukkilabra:tarkistettu` | `lesson.js` (`fl:attempt`, `check` ja `choice`) | tasolaatikon "N/M tehty", moduulisivun Oma eteneminen |
| Ratkaisun ensitallennuksen aika | `ruukkilabra:ratkaistu` | `padstore.js` | samat |
| Muualta tuodut tehdyt | `ruukkilabra:tuotu` | `edistyminen.js` | samat |
| Annettujen tehtävien "Tehty"-rasti (FY3) | `ruukkilabra:tehty` | `tehty.js` | rasti tehtävässä, moduulisivu |
| FY9-valmentajan yritysloki (sisältää ensimmäisen yrityksen) | `ruukkilabra:fy9-valmentaja` | `valmentaja.js` | vain FY9 |

Tehtävä on "tehty", kun jokainen Tarkista ja Vastaa on painettu kerran, **oikein tai väärin** (opettaja 2026-11-07).
Tulosta ei tallenneta. Tehtävän kohdalla ei näy mitään (paitsi FY3:n rasti).

Huomioitavaa: `fl:attempt`-tapahtuman `first` tarkoittaa ensimmäistä yritystä **tällä sivunlatauksella**. Se ei kelpaa
merkin perusteeksi, koska uudelleenlataus nollaa sen.

## 2. Mitä muuttuu

### 2.1 Tallennus

Samaan tietueeseen kaksi uutta kenttää. Ei uutta avainta, mitään ei lähetetä.

```
"fy4-2-L1-01": { "parts":[0,1], "of":2, "done":"…", "first":{"0":1,"1":0}, "apu":1 }
```

- `first[k]`: kirjataan vain, kun kohta `k` lisätään `parts`-listaan, eli sitä ei ole koskaan ennen tarkistettu tällä
  laitteella. Arvo on 1, jos tila on `ok` **ja** `apu` puuttuu, muuten 0. "Lähellä" on 0. Lukukelvoton syöte ja
  tunnistamaton yksikkö eivät ole yritys (kuten nyt).
- `apu`: opiskelija on avannut tehtävän Vastaus- tai Ratkaisu-laatikon. Kirjataan opiskelijan painalluksesta, ei
  `toggle`-tapahtumasta, koska tulostus avaa kaikki laatikot. `?ratkaisut=1` ei kirjaa. Vihjeitä ei lasketa.
- `apu` tarvitaan moniosaisissa: a-kohdan yritys avaa ratkaisun, ja b menisi sen jälkeen "heti oikein".

"Tehty", laskurit ja käyrä eivät muutu.

### 2.2 Näyttö

Luvun tehtävissä (`#exercises li[id]`, sekä ydintehtävät että tasolaatikot) numeron viereen yksi merkki:

| Ehto | Merkki |
|---|---|
| Ei yritystä | ei mitään |
| Vähintään yksi tarkistus, tallennettu ratkaisu tai muualta tuotu tehty | ○ (tyhjä rengas) |
| Kaikki kohdat tarkistettu ja jokaisen `first` = 1 | ✓ (täytetty ympyrä) |

- Merkit eroavat muodoltaan, eivät vain väriltään. Selite on ruudunlukijalle piilotekstinä, hiirellä `title`-vihjeenä ja
  kosketuksella napauttamalla, samalla tavalla kuin lukkomerkissä (opettaja 2026-11-04). Näkyvää selitysriviä ei lisätä.
- Jos tarkistus kattaa vain yhden kohdan monesta (`data-part`, **124** tehtävää 2 265 numeerisesta), ✓:ää ei näytetä, vain ○.
- **29** tehtävässä 2 680:sta ei ole tarkistusta: vain ○, kun ratkaisu on tallennettu.
- Ei moduulisivulle, ei lukuihin, ei prosentteja, ei sanaa "hallittu". FY9:n tehtäväpankki ja Valmentaja eivät muutu.
- Tulosteessa merkit piilotetaan. Merkki päivittyy heti ja myös toisen välilehden muutoksesta.
- FY3:n "Tehty"-rasti pysyy. Merkki on eri asia ja eri paikassa.

Briefin §6.1 viidestä tilasta (yritetty, itse ratkaistu, avun kanssa, kertaa, itse arvioitu) hyväksytty suunnitelma ottaa
kaksi. Muita ei tässä tehdä.

### 2.3 Kuvat

Luonnos on tehty rakennetun `fy4-2`-sivun kopioon scratchpadissa sivuston omilla tyyleillä. Merkit on lisätty käsin, joten
ne näyttävät ulkoasun, eivät logiikkaa.

| Kuva | Sisältö |
|---|---|
| `a-merkki-360.png` | **A (suositus):** symbolit, 360 px |
| `a-merkki-1280.png` | A, 1280 px |
| `b-teksti-360.png` | B: näkyvä tekstilätkä, 360 px; otsikkorivi hajoaa kolmelle riville |

## 3. Uudet ja muuttuvat opiskelijalle näkyvät tekstit

### 3.1 Merkit (`lang/*.json`, `js`)

| Avain | fi | en | fi-easy |
|---|---|---|---|
| `mark_tried` | Yritetty | Attempted | Olet yrittänyt |
| `mark_first` | Oikein ensimmäisellä yrityksellä | Right on the first try | Oikein ensimmäisellä kerralla |

### 3.2 Tietosuoja, "Mitä selaimeesi tallentuu?" (`content/*/tietosuoja.md`, lisätään virke)

- fi: Tarkistetuista tehtävistä selain muistaa myös, menikö ensimmäinen tarkistus oikein ja oletko avannut tehtävän vastauksen tai ratkaisun.
- en: For tasks you check, the browser also remembers whether the first check was right and whether you have opened the task's answer or solution.
- fi-easy: Kun tarkistat tehtävän, selain muistaa myös, oliko ensimmäinen vastauksesi oikein. Se muistaa myös, oletko avannut tehtävän vastauksen tai ratkaisun.

### 3.3 Tietosuoja, edistymisen siirto (lisätään virke varmuuskopion sisällön kuvauksen perään)

- fi: Mukana on myös tieto siitä, mitkä tehtävät menivät oikein ensimmäisellä yrityksellä.
- en: It also records which tasks were right on the first try.
- fi-easy: Tiedostossa on myös tieto, mitkä tehtävät menivät oikein ensimmäisellä kerralla.

Ennallaan: `ex_level_done`, `progress_note_all`, `siirto_*`, `poista_*` (#1738: "tehdyt tehtävät" kattaa merkit). Uusia
otsikoita, ohjerivejä tai laskureita ei tule. Jos kysymyksen 6 suositus hylätään, myös tietosuojasivun työtiedoston
luetteloon tarvitaan rivi.

## 4. Vanha tieto ja siirrot

**Vanhat tietueet.** Muunnosta ei ajeta eikä mitään kirjoiteta uudelleen. Tietueessa ei ole `first`-kenttää, joten tehtävä
saa merkin ○. Jo tarkistettu kohta ei saa `first`-arvoa myöhemminkään. Heti oikein menneitä ei voi päätellä jälkikäteen.
"Tehty"-laskurit, käyrä ja ajat pysyvät. Vanha välimuistissa oleva sivu säilyttää uudet kentät, koska se kirjoittaa koko
tietueen takaisin.

**Varmuuskopio (80.1, `edistyminen.js`).** Nyt tehtävästä viedään `{t, how}`, joten ilman muutosta ✓ katoaisi siirrossa ja
"Korvaa" poistaisi sen.

- Vienti: tehtävän tietueeseen `first: true`, kun ✓:n ehto täyttyy. `schema` pysyy 1: vanha sivu lukee uuden tiedoston ja
  ohittaa kentän.
- Tuonti: `ruukkilabra:tuotu` saa rinnalle `first: {id: 1}`. ✓ näytetään, jos paikallinen tietue tai `tuotu` antaa sen.
- Yhdistäminen ei poista ✓:ää. ✓ tuodaan myös tehtävälle, joka on tässä selaimessa jo tehty.
- "Korvaa" poistaa tiedoston opintojaksojen merkit ja kirjoittaa tiedoston merkit. Palautuspiste kattaa avaimen jo nyt.
- Jos tiedosto tuo vain ✓-merkkejä, Yhdistä-painikkeen on silti toimittava, vaikka laskurit näyttävät nollaa.

**QR-siirto (80.2, #1389, avoin luonnos).** Se käyttää samaa `collect` → `validate` → `apply` -polkua, joten kenttä kulkee
mukana ilman omaa koodia. Se lisää muutaman tavun ✓-tehtävää kohti, ja kymmenen koodin raja voi täyttyä hieman aiemmin.
Testiin kierros, jossa ✓ säilyy.

**Poista kaikki tietoni (88.8, #1738, avoin luonnos).** Kentät ovat avaimissa `ruukkilabra:*`, jotka jo poistetaan. Uutta
sääntöä `poista.js`:ään ei tarvita.

**Koko työn tiedosto (`kaikki.js`).** Tietue kulkee kokonaisena. Avaaminen lisää vain puuttuvat tietueet, joten mitään
paikallista ei katoa. Jos selaimessa on jo vanhanmallinen tietue, tiedoston `first` ei siirry siihen.

**Opintojakson työtiedosto (`palautus.js`), jonka opiskelija voi palauttaa opettajalle.** `store.local` sisältää
`ruukkilabra:tarkistettu`-tietueet. Ilman muutosta `first` ja `apu` päätyisivät opettajalle. Suositus: karsitaan ne tästä
tiedostosta ennen tarkistussummaa (kysymys 6). Silloin tällä tiedostolla toiselle laitteelle siirretyt tehtävät näyttävät
○; ✓ kulkee varmuuskopiossa, QR-koodeissa ja koko työn tiedostossa.

## 5. Tiedostot, testit ja PR-jako

| Tiedosto | Muutos |
|---|---|
| `templates/lesson.js` | `first` ja `apu`, merkkien piirto nykyisen `draw()`-funktion yhteydessä |
| `templates/edistyminen.js` | vienti, tarkistus, tuonti, korvaus |
| `templates/palautus.js` | karsinta työtiedostosta (kysymys 6); `padstore.js` `work()`, jos luontevampi |
| `templates/site.css` | merkkien tyyli, tulostus |
| `lang/fi|en|fi-easy.json`, `content/*/tietosuoja.md` | kohdan 3 tekstit |

`tehty.js` ja `siirto.js` eivät muutu (suunnitelma 2026-12-13 mainitsi ne; `tehty.js` lukee vain `done`-ajan, eikä
`siirto.js`:n ydin tarkista ryhmien sisältöä).

**Testit** (ensin epäonnistuvina; `test_tehty.py`, `test_edistyminen.py`, `test_progress.py`):

1. Heti oikein → ✓; väärin ja sitten oikein → ○; "Lähellä" → ○; lukukelvoton syöte ei kirjaa mitään.
2. Väärin, sivun uudelleenlataus, oikein → ○.
3. Moniosainen: a tarkistettu, ratkaisu avattu, b oikein → ○. `data-part` → ei ✓:ää.
4. Valinta, oikein/väärin-lista ja järjestäminen.
5. Tulostus ja `?ratkaisut=1` eivät kirjaa `apu`-kenttää.
6. Vanha tietue: ○, laskuri ennallaan, ei uutta `first`-arvoa.
7. Vienti → tyhjä selain → tuonti: ✓ säilyy; Yhdistä ja Korvaa; vanhanmallinen tiedosto; QR-kierros.
8. Työtiedostossa ei ole `first`- eikä `apu`-kenttää, ja tarkistussumma kelpaa.
9. `check_layout.py` 360–1920 px, merkin selite ruudunlukijalle ja napautuksella.

**PR-jako.** PR 1: tämä suunnitelma. PR 2: koko toteutus yhtenä jaettuna PR:nä, joka yhdistetään yksin. Tallennusta ja
näyttöä ei kannata erottaa, koska tietosuojateksti ja siirto kuuluvat samaan. PR 2 tehdään vasta, kun samoja rivejä
muuttavat #1389 (80.2), #1736 (86.8b, `lesson.js`:n tarkistus) ja #1744 (88.3, `lesson.js`) ovat mainissa; #1738 (88.8)
mielellään myös. Ennen 86.13:a.

## 6. Avoimet kysymykset

| # | Kysymys | Suositus |
|---|---|---|
| 1 | Symbolit (A) vai näkyvä teksti (B)? | **A**: mahtuu otsikkoriville 360 px:llä eikä lisää näkyvää tekstiä. |
| 2 | Kohdan 3 tekstit? | Hyväksytään sellaisinaan. |
| 3 | Saako ✓:n, jos ratkaisu avattiin ennen kohdan ensimmäistä tarkistusta? | **Ei.** |
| 4 | ✓ tehtävälle, jossa tarkistetaan vain yksi kohta monesta? | **Ei**, vain ○. |
| 5 | Yhdistäminen, kun toisella laitteella meni heti oikein ja toisella ei? | ✓ jää: tuonti ei poista mitään. |
| 6 | Karsitaanko `first` ja `apu` opettajalle palautettavasta työtiedostosta? | **Kyllä**: opettajalle ei päädy uutta tietoa. |

Huomattavaa: kahden vaihtoehdon valintatehtävässä ✓ voi tulla arvaamalla. Siksi merkin sanamuoto kertoo vain, mitä
tapahtui, eikä väitä osaamista.
