# Simulaatioauditoinnin toteutus: hyväksytyt tekstit

2026-12-05. Liite suunnitelmaan `2026-12-05-sim-auditointi-toteutus-suunnitelma.md` (PR #1126). **Taulukot A, B ja C: hyväksytty
(opettaja 2026-12-05 "hyväksyn a b c", koordinaattorin välittämä; B 278)** sellaisinaan kolmella kielellä. Yhtään näistä
ei ole vielä lisätty sivustoon; ne lisätään suunnitelman PR:issä, kun B 278 on `main`issa. Jos kielentarkistus tai
katselmointi muuttaa sanamuotoa, muutos tuodaan uudelleen hyväksyttäväksi.

## A. Numeerinen ennuste kokeessa (`lang/<kieli>.json` `inquiry.*`; PR 1): hyväksytty (opettaja 2026-12-05, B 278)

`{{p}}` on opiskelijan ennuste, `{{s}}` simulaation lukema ja `{{d}}` niiden ero, kukin yksikköineen (esim. "Ennustit
$7{,}5\,\text{m}$. Simulaatio antaa $7{,}66\,\text{m}$. Ero $0{,}16\,\text{m}$."). `predict_hidden` näkyy piilotetun lukeman paikalla.

| avain | fi | en | fi-easy |
|---|---|---|---|
| `predict_label` | Ennusteesi | Your prediction | sama kuin fi |
| `predict_commit` | Lukitse ennuste | Lock prediction | sama kuin fi |
| `predict_first` | Kirjoita ja lukitse ensin ennusteesi. | First write and lock your prediction. | Kirjoita ensin ennusteesi. Lukitse se sitten. |
| `predict_result` | Ennustit {{p}}. Simulaatio antaa {{s}}. Ero {{d}}. | You predicted {{p}}. The simulation gives {{s}}. Difference {{d}}. | sama kuin fi |
| `predict_close` | Ennusteesi on lähellä mallin arvoa. | Your prediction is close to the model value. | sama kuin fi |
| `predict_far` | Ennuste ja mallin arvo eroavat. Etsi syy ennen seuraavaa mittausta. | The prediction and the model value differ. Find the reason before the next measurement. | Ennuste ja mallin arvo eroavat. Etsi syy, ennen kuin teet seuraavan mittauksen. |
| `predict_hidden` | piilossa, kunnes lukitset ennusteen | hidden until you lock your prediction | sama kuin fi |

Valinnaisen kokeen otsikko fy6-4:ssä ja fy5-12:ssa: **Laske ensin** (en **Calculate first**, fi-easy **Laske ensin**).
Kokeiden kehotteet (`predict.prompt`) ovat luvun sisältöä ja kulkevat lukujen katselmoinneissa.

## B. Mallirajaus seliterivillä (`sims.<id>.selite`, enintään 15 sanaa; PR 5–7): hyväksytty (opettaja 2026-12-05, B 278)

Nykyinen rivi korvataan. fy8-12:ssa riviä ei nyt ole. Tekijä tarkistaa, että poistuva virke on Käyttöohjeessa.

| Luku | fi | en | fi-easy |
|---|---|---|---|
| fy2-8 | Lämpötilat ovat pyöristettyjä lähdearvoja, eivät simulaation laskemia. Keltainen on auringon säteilyä, punainen lämpösäteilyä. | Temperatures are rounded source values, not calculated here. Yellow: solar radiation, red: thermal radiation. | Simulaatio ei laske lämpötiloja. Ne ovat pyöristettyjä lähdearvoja. Keltainen on auringon säteilyä, punainen lämpösäteilyä. |
| fy7-14 | Säteet on piirretty vinoon, jotta ne erottuvat. Malli laskee kohtisuoran tulon. Kalvon paksuus on suurennettu. | Rays are drawn slanted for clarity; the model calculates normal incidence. Film thickness is exaggerated. | Säteet on piirretty vinoon, jotta ne erottuvat. Malli laskee kohtisuoran tulon. Kalvon paksuus on suurennettu. |
| fy7-16 | Vastaanotinkäämiä ei ole kytketty kuormaan: lukema on sen jännite, ei latausteho. | The receiver coil has no load: the reading is its voltage, not the charging power. | Vastaanotinkäämiä ei ole kytketty kuormaan. Lukema on käämin jännite. Se ei ole latausteho. |
| fy8-12 | Gammasäteilyn energia on aina $662\,\text{keV}$ (cesium-137). Lukemat ovat mallin arvoja, eivät mittauksia. | Gamma energy is always $662\,\text{keV}$ (caesium-137). Readings are model values, not measurements. | Gammasäteilyn energia on aina $662\,\text{keV}$ (cesium-137). Lukemat ovat mallin arvoja. Ne eivät ole mittauksia. |
| fy8-16 | $\tfrac{1}{H_0}$ on Hubblen aika, ei suoraan maailmankaikkeuden ikä. $v = cz$ pätee vain pienillä punasiirtymillä. | $\tfrac{1}{H_0}$ is the Hubble time, not exactly the universe's age. $v = cz$: small redshifts only. | $\tfrac{1}{H_0}$ on Hubblen aika. Se ei ole suoraan maailmankaikkeuden ikä. $v = cz$ pätee vain pienillä punasiirtymillä. |

Nykyiset rivit vertailuksi (fi): fy2-8 "Keltainen on auringon säteilyä, punainen lämpösäteilyä. Hehkuva molekyyli imee
lämpösäteilyä."; fy7-14 "Kalvon paksuus on suurennettu. Laatikossa on heijastuneen valkoisen valon väri."; fy7-16
"Leikkauskuva sivulta mittakaavassa. Vihreät viivat ovat lähetinkäämin magneettikenttää."; fy8-16 "Valoaallon
venyminen matkalla on liioiteltu. Kuvaajaan jää jokainen valitsemasi galaksi."

## C. Paneelin vaihtopainike puhelimella (jaettu avain `sim.*`; PR 2): hyväksytty (opettaja 2026-12-05, B 278)

Painike näkyy vain kapealla näytöllä niissä simulaatioissa, joissa on kaksi paneelia. Sama painike vaihtaa takaisin.

| avain | fi | en | fi-easy |
|---|---|---|---|
| `panel_graph` | Näytä kuvaaja | Show graph | Näytä kuvaaja |
| `panel_picture` | Näytä kuva | Show picture | Näytä kuva |

Jos luvun toinen paneeli ei ole kuvaaja (esim. energiapalkit), luvun PR tuo oman nimensä hyväksyttäväksi kuviensa kanssa.

## D. Työjonoon liitettävä lohko (koordinaattori liittää; tekijä ei muokkaa `tyojono.md`:tä)

```
## 53. Simulaatiot: nimet, seliterivit ja pedagoginen auditointi (B 250, B 278; suunnitelma `docs/audits/2026-12-05-sim-auditointi-toteutus-suunnitelma.md`, tekstit `docs/audits/2026-12-05-sim-auditointi-tekstit.md`)
Jaetut yksin ja ensin; kurssi-PR:t rinnakkain eri kursseilla, yhdistetään yksi kerrallaan (`lang/`-avaimet `sims.<id>`). Tekstitaulukot A, B ja C hyväksytty (B 278). Mobiilin kuvat (ennen/jälkeen 360 × 740 ja 390 × 844) pysäyttävät opettajan kuvahyväksyntään.
53.1 Jaettu, yksin, ensin (Fable, B 271): kokeen `predict`-kenttä ja sovittimen `hide` (`scripts/inquiry.py`, `templates/inquiry.js`, `templates/sim-embed.js`, `site.css`, `lang/`, `test_inquiry.py`, `docs/inquiry.md`); pilotti fy4-8 `exp-2` (fi, en, fi-easy; +1 sim-testi 800 kg ja 200 N).
53.2 Jaettu, yksin, 53.1:n jälkeen (Sonnet): `scripts/sim_mobile.py` (mittarit M1–M4, 12 sivua, raportoiva CI:ssä), lähtötason kuvat `docs/audits/53-mobiili/`, paneelin vaihtopainike `sim-embed.js`:ään; pilotit fy6-6 (tiivistys) ja fy4-13 (vaihto).
53.3 FY6 (Sonnet): fy6-4 valinnainen koe "Laske ensin" (`I2mA` piilossa); fy6-5, fy6-9, fy6-12, fy6-13, fy6-14 mobiili (tyyppi D); fy6-12:n ja fy6-14:n seliterivi pois (B 250 (14)).
53.4 FY5 (Sonnet): fy5-12 valinnainen koe "Laske ensin" (`AP` piilossa); fy5-7 ja fy5-9 mobiili.
53.5 FY7 (Sonnet): fy7-4 mobiili; fy7-14:n ja fy7-16:n seliterivi (taulukko B).
53.6 FY8 (Sonnet): fy8-3 mobiili; fy8-12:n ja fy8-16:n seliterivi (taulukko B).
53.7 Kolme pientä PR:ää (Sonnet): FY2 fy2-8:n seliterivi (taulukko B); FY1 fy1-2:n painikkeet 360 px:llä; FY3 fy3-8:n napit Tauko / Jatka (B 250 (13)).
53.8 Jaettu, yksin, 53.3–53.7:n jälkeen: `sim_mobile.py` pakottavaksi CI:ssä näille 12 sivulle.
Ei työtä ennen opiskelijatestiä (P2): fy5-1, fy5-3, fy2-4, fy3-5, fy3-9, fy4-10, fy8-7, fy8-14.
```
