# Esitysten auditointi ja suunnitelma (työjono 87.0, 2026-12-13)

Toimeksianto: `docs/briefs/esitykset-2026-12-13.md` (sanatarkasti). **Vain auditointi ja suunnitelma: yhtään olemassa olevaa esitystä ei muutettu, mitään ei julkaistu.**

## Valmiusaste

| Osa | Tiedosto | Tila |
|---|---|---|
| A auditointi | `A-auditointi.md` | **valmis** |
| B dia-kohtainen arviointi (7 esitystä) | `B-diakohtainen-arviointi.md` | **valmis** |
| C visuaaliset ehdotukset + mockupit | `C-visuaaliset-ehdotukset.md`, `mockupit/` | **valmis** (mockupit staattisia luonnoksia) |
| D jaettu tekninen arkkitehtuuri | `D-arkkitehtuuri.md` | **valmis** |
| E priorisoitu backlog | `E-backlog.md` | **valmis** (työmääräarviot karkeita) |
| F lippulaivan storyboard | `F-lippulaivaesitys-storyboard.md` | **valmis** (luvut lasketaan esityspäivänä) |
| Kontaktilehdet fi + en | `kontaktilehdet/` | **valmis kalvot-esityksille ja pedagogiikalle** (1280 ja 390 px: jokainen dia ja reveal-tila; 1920 px otettu ja mitattu mutta ei koottu lehdeksi). **Osittainen: kehitystyön animaatio** (8–9 skeneä kymmenestä; ajoitettu animaatio, osa skeneistä jäi ottamatta) |
| Katselmointiraportit | `katselmoinnit/` (tiede, tekoäly, kasvatustiede, kieli, front-end) | **valmis** (agenttien raportit sellaisinaan) |
| Todistekuvat | `kuvat/` | valmis |

**Mitä ei tehty tai ei voitu varmistaa:** oikeaa Android/iOS-laitetta ja ruudunlukijaa ei käytetty (kosketus mitattu emuloidulla kosketuksella); OpenAIn, Googlen, Microsoftin, METR:n ja arXivin sivut olivat estettyjä, joten niiden väitteet on tarkistettu vain hakuyhteenvedoista (vain anthropic.com luettu suoraan); Bloomin sanatarkkoja lainauksia, ASEF-lukuja, Kiviruukin/kehitystyön lukuja ja useita lähdeviitteitä ei voitu varmistaa (lista A.9). Ennen julkaisua nämä tarkistetaan.

Kaikki selaimella tehty mittaus on toistettavissa: esitykset tarjoiltiin rakennetun sivuston rakenteella (`esitykset/`, `vendor/`, `brand/`); mittausskriptit ovat auditoinnin kirjoittajan työhakemistossa eivätkä osa repoa (ehdotetaan osaksi `test_esitykset.py`:tä, E 87.1).

## Kymmenen suurinta hyöty/työ-parannusta

1. **Pyyhkäisykonflikti** (5 diaa, 4 esitystä): vaakavieritys vie dian eteenpäin. Hyöty suuri, työ S (87.2).
2. **Esitystesti ja CI-kattavuus**: nyt 0 testiä; ylivuoto ja rikkinäiset kuvat jäävät kiinni vasta esityksessä. M (87.1).
3. **Pedagogiikka dia 5:n vastaus ennen ennustetta** → yhden oppilaan polku. M, korjaa esityksen omaa periaatetta vastaan olevan virheen (87.7).
4. **Reflective dia 2 (tietosuoja), 13 (SDT vs Pink), 18 (malli/sovellus/agentti)**: väärät tai liian laajat väitteet; tekstit valmiina katselmointiraporteissa. M (87.10).
5. **Kielitietoinen dia 12** heilurin laskuvirhe ja dia 7 taulukon pyyhkäisy. S–M (87.8).
6. **Englannin kymmenen korjausta** ("One learning material…" jne.), brittiläinen kirjoitus kaikkialle. M (87.14).
7. **Näppäinvieritys mobiilikortissa ja kontrastit** (WCAG 2.1.1, 1.4.3). S (87.2).
8. **Reveal-askelten vähentäminen ja reveal-ilmaisin** (tekoalyagentit 78 → ≈ 47; dia 12: 10 → 5). M (87.11).
9. **Lukutila + dia-/skeneosoitteet** samasta HTML:stä: kaikille esityksille kerralla, jaettavat linkit. L (87.4).
10. **Generoitu katalogi** (diamäärä, kielet, esikatselu): ei käsin ylläpidettyjä lukuja; portfolio-ryhmittely. M (87.3).

## Kolme tärkeintä välitöntä parannusta kansainväliseen konferenssiesitykseen

1. **Englanti kuntoon** esityksissä, joita aiotaan esittää (brittikirjoitus, "The same physics in three language versions", *work function*, Plain Finnish, reflective dia 27): 87.14 + esityskohtaiset PR:t.
2. **Poista virheet ja liian laajat väitteet** ennen esitystä: heiluri, tietosuojaväite, SDT/Pink, agentti/harness-määritelmä, METR-päivitys, vanhentunut OPH-ajankohta.
3. **Pyyhkäisy- ja mobiiliviat sekä projisoitu luettavuus** (pienin teksti, tiheät diat, kaavio liitteeksi): jotta esitys toimii sekä puhelimella linkistä että salissa; 87.2 + dia-korjaukset.

## Päätökset opettajalle (suosituksineen)

**Tila: hyväksytty (B 413).** Koordinaattori välitti 2026-12-13, että opettaja vastasi päätöksiin 1–12 "kyllä kaikkiin suosituksen mukaan". Sanatarkka kirjaus tulee koordinaattorin docs-PR:llä `docs/hyvaksynnat.md`:hen mainiin; kunnes se on siellä, tämä merkintä on välitetty tieto eikä itsessään hyväksyntä (juuren `CLAUDE.md` sääntö 5). Toteutus 87.x aloitetaan PR kerrallaan koordinaattorin kautta.

1. **Kielitietoisen dia 12 heiluri: oppilastyö vai tahaton virhe?** Lähteistä ei voi päätellä. *Suositus:* merkitse "Opiskelijan vastaus A/B (virheet säilytetty)", korosta virheet reveal-askeleella, lisää korjattu rivi 0,99 m ja keskustelukysymys. Jos tahaton: korjaa fi+en.
2. **Katalogivaihtoehto:** A lista / B ruudukko / **C esittelyesitys + ryhmitellyt kortit**. *Suositus:* C. Ryhmittely portfolion kolmen kysymyksen mukaan on sisällöllinen päätös (mikä esitys mihin).
3. **Tietosuojadian korvaava teksti** (reflective 2): hyväksytäänkö ehdotettu 46/48 sanan teksti ja päiväys? *Suositus:* kyllä, mutta tarjoajaehdot tarkistetaan viralliselta sivulta ennen julkaisua (tässä vain Anthropic luettu).
4. **Pink pois diasta 13?** *Suositus:* kyllä; dia vain Deci & Ryan, Pink halutessa omana lisälukemisrivinään.
5. **Dian 10 virheesimerkki (kilogrammat/metrit) lippulaivassa ja tekoalyagentit dialla 12:** dokumentoitu tapahtuma vai havainnollinen? *Suositus:* merkitse havainnolliseksi, ellei PR-historiasta löydy vastaavaa; mitään ei kerrota todellisena ilman PR-viitettä.
6. **"FY4-oppitunnin luominen, 13 vaihetta"**: `lesson.md` kuvaa vaiheet 0–6 alavaiheineen; opettajan 13 vaihetta pitää määritellä (ja hylkäysesimerkin lähde: dokumentoitu vai havainnollinen).
7. **Kehitystyön kielitallennus (`localStorage 'rl-lang'`):** poistetaanko (suositus: kyllä; yhtenäistää kalvot.js:n kanssa eikä vaadi tietosuojasivun päivitystä)?
8. **Kiviruukin "Kumppanit" (dia 10)** ja ekosysteemikaavion 2–3 esiin nostettavaa organisaatiota: opettaja nimeää todennetut; muuten "alueen toimijoita".
9. **Lippulaivan kesto ja rakenne:** 15 diaa 15 minuuttiin on tiukka (1 min/dia + reveal). *Suositus:* 12 diaa / 15 min -reitti (storyboardissa merkitty), loput 30 min -reitille.
10. **Puhujan esittäjäikkuna (87.6, L):** tehdäänkö nyt vai vasta kun muistiinpanoja on kolmessa esityksessä? *Suositus:* vasta sitten; ensin muistiinpanot samassa ikkunassa (87.5) ja sisältö.
11. **FLAREn luvut** (yli 70 opettajaa, yli 20 maata, noin 40 toteutusta, vuodesta 2016): lähde tai "arviolta".
12. **Brittiläinen englanti** kaikkiin esityksiin (suositus: kyllä; sivusto käyttää jo `en_GB`).

## PR-sarjaehdotus (87.1 …)

Jaetut (yksin, peräkkäin, ensin): **87.1** testit + CI-kattavuus → **87.2** moottorin pienet korjaukset → **87.3** metatieto + katalogi → **87.4** lukutila/näppäimet/osoitteet/yleiskatsaus (L, jaettavissa kahteen) → **87.5** muistiinpanot N → *(87.6 esittäjäikkuna, myöhemmin)*; **87.6b** pedagogiikan siirto + kehitystyön mobiili.
Rinnakkain sisältö, kun 87.2 on yhdistetty: **87.7** pedagoginen idea (yhden oppilaan polku) · **87.8** kielitietoinen · **87.9** FLARE · **87.10** reflective (A/B) · **87.11** tekoalyagentit · **87.12** kehitystyö · **87.13** Kiviruukki · **87.14** englannin oikoluku (esityskohtaisten PR:ien mukana).
Lopuksi: **87.15** portfolio-lopetus · **87.16** lippulaivaesitys. Yksityiskohdat, tiedostot, kriteerit ja arviot: `E-backlog.md`.

**Samaan tiedostoon ei kahta PR:ää yhtä aikaa** (esim. 87.8 ja 87.14 samalle esitykselle: 87.14 tehdään 87.8:n mukana). Mitään ei yhdistetä ilman opettajan hyväksyntää.

## Haastettavat ehdotukset toimeksiannossa (kriittinen arviointi)

1. **"Paluu englanninkielisestä esityksestä avaa suomenkielisen katalogin"** ei toistunut: linkki kantaa `?lang=en` kaikissa seitsemässä. Todelliset aukot ovat muualla (kielen oletus ilman parametria, kehitystyön osoitteeton kielenvaihto, selaimen kielen ja `localStorage`:n epäjohdonmukainen käyttö). Korjataan kielisäännön yhtenäistämisellä, ei "paluulinkin" korjauksella.
2. **"~680 px leveä grafiikka"**: viewBox on 960×540; 680 px on CSS-`min-width`. Korjaus on min-widthin poisto ja skene kerrallaan, ei kuvan skaalaus.
3. **15 diaa / 15 min lippulaivassa** on tiukka; ehdotetaan 12 diaa 15 minuutin reitille ja täydet 15 diaa 30 minuutin reitille (tai 15 diaa ≈ 1,2 min/dia + 2 reveal).
4. **Portfolio-lopetus joka esitykseen** on hyvä, mutta Kiviruukin esitys (opinto-ohjaajille) ei vastaa kolmeen portfolio-kysymykseen; tehdään "liittyvät esitykset" ja URL/QR kaikkiin, kolme kysymystä vain niihin, joihin ne sopivat.
5. **Esikatselut ja diamäärä "generoidaan buildissa"**: nykyinen build on Python ilman selainta; esikatselut vaativat Playwrightia. Ehdotus: diamäärä ja kielet buildissa (staattinen luku), esikatselukuvat CI:ssä artefaktina; vasta jos tarvitaan, commitoitu esikatselu.
6. **Täysi esityslähdegenerointi** (sisältö → HTML) ei kannata: esitykset ovat käsintehtyjä (SVG, CSS); suositus on ajonaikainen moottori + tarkistava ja katalogin generoiva skripti.
7. **Puhujanäkymä** on hyödyllinen vasta kun muistiinpanoja on; nyt vain 1/7 esityksessä. Sisältö ensin, moottori sitten.
8. **"Älä keksi tilastoja"** koskee myös omia ehdotuksiamme: kestot (15, 30 min), diamäärät ja ryhmittelyt mockupeissa ovat paikanpitäjiä. Lippulaivan projektiluvut lasketaan esityspäivänä tiedostoista.
9. **"Vähennä reveal-askelia 30–50 %"**: tavoite on järkevä (78 → ≈ 47), mutta ryhmittely ei saa rikkoa kerronnan hidastusta (taksimittari ja kuitti säilytetään); tarkistetaan selaimessa ja esityksenä.
10. **Esitysten "uusi ilme"** ei ole tarpeen: identiteetti ja tyyli ovat jo vahvat; työ kohdistuu rakenteeseen ja sisältöön.

## Kohdan 15 vaiheiden arviointi

Välitetyssä toimeksiannossa ei ole numeroitua kohtaa 15 (viittaus on opettajan alkuperäisen toimeksiannon numerointiin, jota koordinaattorin välitys ei sisältänyt). Tulkitsen sen **toteutusvaiheiksi** ja arvioin ehdotetun vaiheistuksen näin: (1) *testit ensin* (87.1): välttämätön, koska esityksillä ei ole mitään testikatetta ja moottorimuutokset koskevat kaikkia; (2) *pienet moottorikorjaukset* (87.2): suurin hyöty/työ, ei muuta sisältöä; (3) *metatieto ja katalogi* (87.3): hyödyllinen mutta ei kiireellinen; (4) *lukutila ja osoitteet* (87.4): suurin rakenteellinen hyöty, mutta L; jaettava kahteen; (5) *sisältö rinnakkain* (87.7–87.14): oikea paikka, koska tiedostot eivät mene päällekkäin; (6) *lippulaiva viimeisenä*: oikein, koska se kierrättää muiden esitysten kuvia ja diat. **Jos kohta 15 tarkoittaa jotain muuta, ilmoita; arvio täsmennetään.**

## Hakemisto

`A-auditointi.md` · `B-diakohtainen-arviointi.md` · `C-visuaaliset-ehdotukset.md` + `mockupit/` · `D-arkkitehtuuri.md` · `E-backlog.md` · `F-lippulaivaesitys-storyboard.md` · `kontaktilehdet/` · `kuvat/` · `katselmoinnit/`.
