# FY9 Valmentaja: käyttöliittymän ja käyttökokemuksen uudistus — analyysi, vertailu ja mockup (2026-12-12)

Tämä PR ei muuta sivustoa: vain tämä raportti, interaktiivinen mockup (`mockup.html`, avaa selaimessa; ylärivin mustat painikkeet vaihtavat sivun ja tilan) ja kuvat (`kuvat/`). **Toteutusta ei aloiteta ennen opettajan hyväksyntää** (toimeksianto, vaihe 4). Ei yhdistetä.

## 1. Nykytila (analyysi)

Mitattu esikatselusta (`FY9-valmentaja.html`, ainakin yksi tehtävähistoria tallennettuna):

| Tila | 390 px | 1440 px |
|---|---|---|
| ei historiaa | 2 190 px | 1 783 px |
| historia, ei suunnitelmaa | 2 988 px (≈ 3,9 ruutua) | 2 580 px |
| historia + lukusuunnitelma auki | 5 108 px (≈ 6,6 ruutua) | 4 493 px |

Kuvat: `kuvat/nyt-valmentaja-390.png`, `nyt-valmentaja-1440.png`, `nyt-suunnitelma-390.png`, `nyt-kurssisivu-390.png`.

Valmentajasivu pinoaa samalle sivulle (järjestyksessä): **Seuraavaksi** (kolme suositusta, kullakin linkki ja kesto) · **Seuraava tehtävä** (yksi tehtävä, Ohita ja Aloita) · **Harjoittele** (osaamismatriisi 10 × 6 solua + selite, luvun valinta, kolme vaikeustasoporrasta, joista jokaisella oma Aloita/Jatka) · suljetut laatikot *Tavoite ja käydyt kurssit*, *Osaamisalueet*, (*Vaikeat vaiheet*, *Toistuvat virheet* kun dataa on), *Oma lukusuunnitelma*, *Minikokeet ja harjoituskoe* · *Tyhjennä valmentajan tiedot*.

Havaitut ongelmat:
1. **Kaksi kilpailevaa suositusta**: *Seuraavaksi* ja *Seuraava tehtävä* ovat eri tehtävä eri kohdissa; ensimmäisellä ruudulla on kolme linkkiä ja kaksi painiketta.
2. **Yli viisi vahvaa painiketta rinnakkain** (Ohita, Aloita, kolme porrasta × Aloita/Jatka); oletusnäkymässä ei ole yhtä hallitsevaa toimintoa.
3. **Osaamismatriisi on oletuksena auki** ja vie yli ruudun puhelimessa; se vastaa kysymykseen, jota opiskelija ei vielä esittänyt.
4. **Lukusuunnitelma**: yksi laatikko, jossa kesto, koepäivä, päiviä viikossa ja minuutit ovat yhtä aikaa ja suunnitelma 14 päivän luettelona (puhelimessa 5 100 px sivulla). Päivän tehtävät avataan yksi kerrallaan Valmentajasta.
5. **Asetukset ovat sivun keskellä** (*Tavoite ja käydyt kurssit*), vaikka niitä muutetaan harvoin.
6. **Kurssisivulla päällekkäisiä reittejä**: *Valitse yo-tyylinen tehtävä* ja *YO-sekoitin* johtavat samaan sivuun (`yo-sekoitin.html`); *Valmentaja* ja *Oma lukusuunnitelma* ovat erillisiä linkkejä.

## 2. Vertailu: nykyinen ja ehdotettu rakenne

| | Nyt | Ehdotus |
|---|---|---|
| Valmentajan rakenne | yksi pitkä sivu, 5–9 osiota | kolme välilehteä: **Harjoittele · Osaaminen · Lukusuunnitelma**; vain aktiivinen näkyy |
| Seuraava tehtävä | *Seuraavaksi* (3) + *Seuraava tehtävä* (1) | yksi kokonaisuus: tehtävä, aihe · taso · kesto, perustelu, **Aloita harjoittelu**, *Ohita tämä* hillittynä tekstipainikkeena |
| Päivän harjoittelu | kutsu on suunnitelmalaatikossa | jos suunnitelma on, sama pääpainike on **Aloita päivän harjoittelu** (yksi hallitseva painike) ja päivän tiivistelmä (4 tehtävää · ~40 min) |
| Toissijaiset reitit | tekstilinkki + laatikko | kolme riviä: Harjoittele vapaasti · YO-sekoitin · Minikokeet ja harjoituskoe |
| Osaaminen | matriisi auki + portaat + alueet | ensin **Mitä osaan** ja **Mitä kannattaa vielä harjoitella** neljällä tilasanalla (*Ei vielä näyttöä · Tarvitsee harjoittelua · Osaaminen kehittyy · Vahva osaaminen*); matriisi, portaat, alueet, vaikeat vaiheet ja toistuvat virheet viidessä erillisessä (ei sisäkkäisessä) avattavassa |
| Lukusuunnitelma | kaikki asetukset aina näkyvissä | ei suunnitelmaa: yksi rivi oletuksista (14 pv · 5 pv/vk · 40 min) ja **Luo suunnitelma**, *Muuta asetuksia* toissijaisena; suunnitelma: yhden rivin tiivistelmä, tämän päivän tehtävät, pääpainike, kolme seuraavaa päivää, *Näytä koko suunnitelma*, *Muokkaa* |
| Asetukset | keskellä sivua | rataskuvake Valmentajan otsikkorivillä → yksi hillitty ikkuna: tavoitearvosana, käydyt kurssit, suunnitelman kesto/tiheys/minuutit, *Poista suunnitelma…* ja *Tyhjennä tiedot…* (kumpikin varmistetaan) |
| Kurssisivu | 5 reittipainiketta + 2 linkkiä; kaksi samaa YO-linkkiä | pääpainike + neljä reittiä (Kertaa aihetta · Harjoittele YO-tehtäviä · Minikokeet · Käsitetakomo) + *Valmentaja →*; YO-sekoitin ja *Valitse yo-tyylinen tehtävä* yhdistetty; *Oma lukusuunnitelma* poistuu linkkinä (on välilehti) |

**Ensimmäisen ruudun painikkeet puhelimessa:** nyt noin 7 (2 + 3 × Aloita/Jatka + linkit), ehdotuksessa 1 hallitseva (Aloita …) + 1 tekstipainike (Ohita) + 3 tekstiriviä.

## 3. Mitä ei muutu (rajaukset)
Suosittelualgoritmi, osaamismalli ja hajautettu kertaus (`templates/valmentaja.js` osat b–d), tehtäväpankit, localStorage-avaimet (`ruukkilabra:fy9-valmentaja`, `-tavoite`, `-polku`, `-koetila`), typografia, väripaletti, painikkeet, vaalea ja tumma tila. Ankkurit: `#coach-path` → välilehti *Lukusuunnitelma* (`#lukusuunnitelma`), `#coach-mini` → *Harjoittele*-välilehden Minikokeet-rivi (tai oma näkymä); toteutuksessa vanhat ankkurit ohjataan uusiin. Välilehden vaihto ei lataa sivua eikä nollaa mitään (sama dokumentti, `hidden`-attribuutti ja `hashchange`).

## 4. Mockup ja kuvat
`mockup.html`: kolme tilaa (ensikäynti · historia ilman suunnitelmaa · suunnitelma), kolme välilehteä, asetusikkuna, varmistusikkuna poistolle, FY9-kurssisivun aloituslohko, tumma/vaalea. Kuvat `kuvat/` (360, 390, 768 ja 1440 px, vaalea; 390 px tumma): `harjoittele-*`, `osaaminen-*`, `lukusuunnitelma-*` (tilat `new`, `ev`, `plan`), `osaaminen-kartta-auki-*`, `asetukset-*`, `kurssisivu-*`. Vaakasuuntaista ylivuotoa ei ole millään leveydellä (mitattu).

Mockupissa luvut ja tehtävänimet ovat esimerkkejä. Mockup ei laske osaamista eikä keksi prosentteja: tilat ovat samat neljä sanaa kuin nykyisessä mallissa (nykyiset kuusi tilaa *Ei vielä näyttöä · Näyttöä vähän · Harjoittele · Kehittyy · Vahva · Vahva, kertaa pian* tiivistetään näkymässä neljään; matriisi näyttää edelleen kaikki kuusi).

## 5. Kysymykset opettajalle
1. Hyväksytkö kolmen välilehden rakenteen ja kuvat (`kuvat/`)?
2. Neljä näkyvää tilasanaa Osaaminen-yhteenvedossa, kuusi matriisissa: kelpaako? (Vaihtoehto: kuusi molemmissa.)
3. Kurssisivu: yhdistetäänkö *Valitse yo-tyylinen tehtävä* ja *YO-sekoitin* nimellä *Harjoittele YO-tehtäviä*?
4. Päivän harjoittelu: ohjataan tehtävästä toiseen niin, että tehtäväsivulla on *Seuraava tehtävä* -painike (uusi pieni osa jaetussa `valmentaja.js`:ssä ja tehtäväsivuilla). Hyväksytäänkö?
5. Käyttöliittymätekstit: kaikki uudet tekstit (esim. *Aloita päivän harjoittelu*, *Mitä osaan*, *Luo suunnitelma*) tarvitsevat hyväksynnän ja käännökset fi-easy ja en (yleinen UI-linja 2026-11-14).

## 6. Toteutussuunnitelma (hyväksynnän jälkeen, oma PR, jaettu: yksin ja ensin)
Muutettavat tiedostot: `scripts/valmentaja.py` (`page_body`, `row_html`), `templates/valmentaja.js` (osat b–d: näkymien jako, ei logiikkaa), `templates/site.css` (`.coach*`), `lang/` (uudet avaimet fi/fi-easy/en), testit `test_valmentaja_coach.py` ja `test_valmentaja_polku.py` (ankkurit, välilehdet). Regressio: tallennetut tiedot (golden-lokit), 360/390/768/1440 px vaalea ja tumma, näppäimistö (nuolinäppäimet välilehdillä, `role=tablist`), ruudunlukija (`aria-selected`, `aria-live` päivän tilanteelle), `check_layout.py`. Ei yhdistetä ennen opettajan lupaa.
