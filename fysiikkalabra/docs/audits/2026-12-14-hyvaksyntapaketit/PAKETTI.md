# Hyväksyntäpaketit 2026-12-14 (kahdeksan hyväksyntää odottavaa työtä)

Koottu vain luvuksi opettajalle (työntekijä, docs-only). Tarkistettu `origin/main`in `docs/hyvaksynnat.md`:stä (B 2026-12-14 asti, viimeisin B 430) ja PR-kuvauksista 2026-12-14. Mikään sisältö ei muutu; tämä tiedosto ei ole hyväksyntä (sääntö 5): vain opettajan sanat koordinaattorin kautta, kirjataan B-riviksi.

**Yhteenveto**

| # | PR | Tila | Mitä opettajalta vielä kysytään | Suositus |
|---|---|---|---|---|
| 1 | #1432 fy4-17 en + fi-easy | luonnos, CI `qa` punainen, katselmoinnit kesken | en-termit, fi-easy `key_concepts` ja sanaselitykset | hyväksy |
| 2 | #1333 FY9 tunnistuskaaviot | luonnos, `qa` punainen | kuvat jo B 377; vain voimat-rivin teksti "→ lähtökitka" | hyväksy |
| 3 | #1419 FY9 rutiinipohjat 2 | luonnos, `qa` punainen | 10 pohjan tekstit | hyväksy kahdella pienellä korjauksella |
| 4 | #1353 TSC-ehdotus | luonnos, ristiriita mainin kanssa | ei mitään uutta: B 383 kattaa kaikki kuusi kysymystä | ei kysyttävää |
| 5 | #1373 harjoituskoe | luonnos, ristiriita mainin kanssa | ei mitään uutta: B 397 kohta 3 | ei kysyttävää |
| 6 | #1358 TSC-aikajana | luonnos, ristiriita mainin kanssa | 6 uutta piirrettyä pienoiskuvaa; Play-teksti B 398 puuttuu vielä PR:stä | hyväksy kuvat |
| 7 | #1375 + #1400 FY6 YO | #1375 valmis (ei luonnos), CI punainen, ristiriita; #1400 luonnos | lupa avata #1400 ja merkitä 67 riviä; 8 avointa riviä | hyväksy |
| 8 | #1390, #1392, #1395 CSI | kaikki luonnoksia, ristiriita mainin kanssa | #1390: kuvake; #1392: ei mitään; #1395: käyttöliittymätekstit | hyväksy |

CI-huomio: kaikissa PR:issä `qa` on punainen tai PR on `dirty`; tämä on koordinaattorin ja työntekijöiden asia, ei opettajan. Hyväksyntä ei yhdistä mitään.

---

## 1. #1432 (88.4a) fy4-17 Noste englanniksi ja selkosuomeksi

**Tila.** Luonnos; `qa` punainen; mergeable `blocked`. Odottaa: fi-easyn kolme katselmointia (ei yhtään ajettu), en visuaalinen uusinta (kuvat korjattu, katselmointi uusimatta), fi:n tiede/pedagogiikka full + visuaalinen delta (`figures.py`:n hash muuttui), `round.py --finish`.
**Jo hyväksytty.** B 416 (rivi 88, päätökset 1–9), B 425 "A" (fysiikkavirheen korjaus kolmelle kielelle; kysymystä ei esitetä uudelleen). fi-teksti B 321/347. A1 kattaa en/fi-easy-käännökset, jotka sanovat saman kuin hyväksytty fi.
**Hyväksyttävä.**
- en-termit (vastaavat `lang/en.json`): *buoyant force* / *buoyancy* (symboli `F_\text{buoyancy}`, kuvissa `F_buoyancy`), *Archimedes' principle*, *floats* / *sinks* / *rises*. Luvun otsikko "Buoyancy". Esimerkkilause: "According to **Archimedes' principle**, a body immersed in a liquid or a gas is acted on by a buoyant force whose magnitude is the weight of the liquid or gas that the body displaces."
- fi-easy `key_concepts` (3 kpl, glossary tarjoaa vain nämä):
  1. **noste**: "Noste on voima, jolla neste tai kaasu työntää kappaletta ylöspäin."
  2. **Arkhimedeen laki**: "Noste on yhtä suuri kuin kappaleen syrjäyttämän nesteen tai kaasun paino."
  3. **kelluminen**: "Kappale kelluu, kun noste on yhtä suuri kuin paino ja kappale on levossa osittain veden alla."
- fi-easy sanaselitykset ensiesiintymissä (ei fi:ssä): "alapintaan kohdistuva voima **eli** alapintaan osuva voima"; "ne kumoavat toisensa **eli** ne eivät yhdessä vaikuta mitään"; "kappale **kelluu** eli pysyy levossa osittain veden alla"; "Suhde tarkoittaa tässä jakolaskua: kappaleen tiheys jaetaan nesteen tiheydellä"; "nesteen vastus **eli** neste, joka jarruttaa liikettä"; "pallo on tasapainossa **eli** levossa"; "laivan runko on ontto **eli** sen sisällä on paljon ilmaa"; "Keskitiheys tarkoittaa massaa jaettuna rungon koko tilavuudella…"; "Teräspallo on umpinainen **eli** sen sisällä ei ole ilmaa". Kuvien alt-tekstit kopioitu fi:stä.
- Ei uusia kuvia; fi- ja fi-easy-kuvat pikselitarkasti ennallaan, en-kuvissa vain nimiön siirto (A2).
**Suositus: hyväksy.** Perustelu: sama fysiikka kuin hyväksytyssä fi-tekstissä, selitykset vain sanastoa; katselmoinnit ratkaisevat loput.
**Riski.** Pieni: fi-easy-selitykset voivat osoittautua epätarkoiksi, mutta fi-easyn tiede- ja pedagogiikkakatselmointi tehdään ennen yhdistämistä.

Vastaus: hyväksyn / korjaa: …

---

## 2. #1333 (67.2) FY9:n tunnistuskaaviot riviasetteluun

**Tila.** Luonnos; `qa` punainen; mergeable `blocked`. Haaran viimeinen commit kirjaa 18 riviä `docs/teacher-figures.tsv`:ään lähteellä B 377 (kartta, kartta-2, kartta-3 × 6 jaksoa: mittaaminen, kokeellisuus, voimat, energia, säilymislait, ympyräliike). Kuvat eivät ole muuttuneet sen jälkeen, kun ne tehtiin (2026-12-12). PR-kuvauksen lause "B-rivi puuttuu" on vanhentunut.
**Jo hyväksytty.** B 195 (tunnistuskaaviot kaikkiin FY9-yksiköihin, kuvat hyväksytään PR:ssä), B 300/B 301 (riviasettelu), **B 377**: "tunnistuskaavio on hyvä" (esitetty: energia 360 px ennen/jälkeen, energia ja kokeellisuus 1280 px). Tulkinta B 377:ssä: 67.2:n kuvat hyväksytty.
**Hyväksyttävä (ainoa avoin).** Kaikki kuusi jaksoa ennen/jälkeen: kuvat alla (fi; en-versiot PR:n kansiossa `docs/audits/2026-12-12-fy9-tunnistus-67-2/`). Opettaja näki B 377:ssä vain kaksi kuudesta; vahvista, että "hyvä" koskee kaikkia kuutta (18 kuvaa) – ja yksi tekstimuutos, jota B 377 ei maininnut:
- **fy9-voimat, rivi "alkaa juuri liukua"**: ennen kolme riviä "→ täysin kehittynyt / lepokitka / eli lähtökitka"; nyt yksi rivi **"→ lähtökitka"** (rivit() tukee yhtä riviä). Kuvalause (`aria-label`) nimeää edelleen "täysin kehittynyt lepokitka eli lähtökitka". Muut tekstit ja kaavat ennallaan; säilymislait: kaksi pisintä kaavaa `\small`-kokoisia.

**mittaaminen** · ennen 360 px: ![](b-fy9-mittaaminen-ennen-360.png) · jälkeen 360 px: ![](b-fy9-mittaaminen-jalkeen-360.png)

![](b-fy9-mittaaminen-jalkeen-1280.png)

**kokeellisuus** · ennen 360 px: ![](b-fy9-kokeellisuus-ennen-360.png) · jälkeen 360 px: ![](b-fy9-kokeellisuus-jalkeen-360.png)

![](b-fy9-kokeellisuus-jalkeen-1280.png)

**voimat** · ennen 360 px: ![](b-fy9-voimat-ennen-360.png) · jälkeen 360 px: ![](b-fy9-voimat-jalkeen-360.png)

![](b-fy9-voimat-jalkeen-1280.png)

**energia** · ennen 360 px: ![](b-fy9-energia-ennen-360.png) · jälkeen 360 px: ![](b-fy9-energia-jalkeen-360.png)

![](b-fy9-energia-jalkeen-1280.png)

**sailymislait** · ennen 360 px: ![](b-fy9-sailymislait-ennen-360.png) · jälkeen 360 px: ![](b-fy9-sailymislait-jalkeen-360.png)

![](b-fy9-sailymislait-jalkeen-1280.png)

**ympyraliike** · ennen 360 px: ![](b-fy9-ympyraliike-ennen-360.png) · jälkeen 360 px: ![](b-fy9-ympyraliike-jalkeen-360.png)

![](b-fy9-ympyraliike-jalkeen-1280.png)

**Suositus: hyväksy.** Perustelu: sama asettelu, jonka opettaja jo hyväksyi pilottikuvista; sisältö ennallaan lukuun ottamatta yhtä sanaa lyhennettynä.
**Riski.** Pieni: "lähtökitka" yksin on talon sanasto (CLAUDE.md: täysin kehittynyt lepokitka eli lähtökitka), mutta nimi "täysin kehittynyt lepokitka" ei näy kuvassa vaan vain kuvalauseessa.

Vastaus: hyväksyn / korjaa: …

---

## 3. #1419 (69.6b) FY9:n rutiinipohjat, toinen erä (lämpö, kaasut, voimat)

**Tila.** Luonnos; `qa` punainen; mergeable `blocked`. Katselmoinnit: kierros 3 PASS kaikilla (tiede, pedagogiikka, ulkoasu). Sivua ei voitu renderöidä (FY9 ei ole `curriculum.json`issa), 360 px ei tarkistettu. Pohjat julkaistaan vasta kun 46.9 on mainissa. Kulutus ≈ 1,7 M (yli 400 k:n kovan rajan).
**Jo hyväksytty.** B 371 (rutiinipilotti läpäisty, FY9:n pohjat saa aloittaa), B 230/231 (rutiiniharjoitusten päätökset ja käyttöliittymätekstit T1–T7; eivät kata pohjien omia tekstejä), B 322/323 (FY9-pankki). Pohjien tekstejä ei ole hyväksytty.
**Hyväksyttävä.** 10 pohjaa, 37 varianttia, 3 kontekstia per variantti, vain `numero`-tyyppi, ei kuvia, ei `lang/`-muutoksia. Per pohja: nimi (fi/en/fi-easy), tilannetekstit, kysymykset, seitsenvaiheiset ratkaisut ja virhepalautteet. Koko sanamuoto: `content/<kieli>/FY9/rutiinit/<id>.json`. Ratkaisun askeleet kaikissa: Annettu ja kysytty · Periaate · Kaava · Muunnokset · Sijoitus · Vastaus · Järkevyys. Alla nimi, kysymykset, esimerkkitilanne ja kaksi virhepalautetta per pohja (luvut {{m}} jne. arvotaan):

**1. `fy9-r-lampomaara` «Lämpömäärä ja lämpötilan muutos»** (en: «Heat and temperature change»; fi-easy: «Lämpömäärä ja lämpötilan muutos»)

- `lampomaara-kj` – kysymys: Laske kappaleeseen siirtyvä lämpömäärä yksikössä $\text{kJ}$.
- `lampomaara-vesi-g` – kysymys: Laske veteen siirtyvä lämpömäärä yksikössä $\text{kJ}$.
- `lampomaara-dt` – kysymys: Laske kappaleen lämpötilan muutos yksikössä $\text{K}$.
- `lampomaara-m` – kysymys: Laske veden massa yksikössä $\text{g}$.

  *Esimerkkitilanne* (`lampomaara-kj`/kupari): Kuparikappaleen massa on ${{m}}\,\text{kg}$ ja sen lämpötila nousee ${{dT}}\,\text{K}$. Kuparin ominaislämpökapasiteetti on $ {{c}}\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}$.
  *Ratkaisun askeleet* (`lampomaara-kj`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (7 kpl): «Tulos on joulejen luku. Kun $c$ on yksikössä $\text{J/(kg·K)}$, $cm\Delta T$ on jouleina, ja kilojouleiksi se muutetaan jakamalla luvulla $1000$.» · «Suhde on väärin päin. Massa on lämpömäärä jaettuna tulolla $c\Delta T$, ei päinvastoin: $m=Q/(c\Delta T)$.»

**2. `fy9-r-olomuodon-lampo` «Olomuodon muutoksen lämpö»** (en: «Heat of a change of state»; fi-easy: «Olomuodon muutoksen lämpö»)

- `olomuoto-sulaminen-q` – kysymys: Laske jäähän siirtyvä lämpömäärä yksikössä $\text{kJ}$.
- `olomuoto-hoyrystyminen-q` – kysymys: Laske veteen siirtyvä lämpömäärä yksikössä $\text{kJ}$.
- `olomuoto-hoyrystyminen-mj` – kysymys: Laske veteen siirtyvä lämpömäärä yksikössä $\text{MJ}$.
- `olomuoto-sulaminen-m` – kysymys: Laske sulaneen jään massa yksikössä $\text{g}$.

  *Esimerkkitilanne* (`olomuoto-sulaminen-q`/jaapala): Jääpalat, joiden massa on yhteensä ${{m}}\,\text{g}$, sulavat sulamispisteessään. Jään ominaissulamislämpö on $ {{s}}\,\dfrac{\text{kJ}}{\text{kg}}$.
  *Ratkaisun askeleet* (`olomuoto-sulaminen-q`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (8 kpl): «Massa on vielä grammoina. Kun $s$ on yksikössä $\text{kJ/kg}$, massa muunnetaan kilogrammoiksi jakamalla luvulla $1000$.» · «Suhde on väärin päin. Massa on lämpömäärä jaettuna ominaissulamislämmöllä, ei päinvastoin: $m=Q/s$.»

**3. `fy9-r-paine` «Paine»** (en: «Pressure»; fi-easy: «Paine»)

- `paine-kpa` – kysymys: Laske paine yksikössä $\text{kPa}$.
- `paine-pa` – kysymys: Laske paine yksikössä $\text{Pa}$.
- `paine-voima` – kysymys: Laske pinta-alaan kohdistuvan voiman suuruus yksikössä $\text{N}$.

  *Esimerkkitilanne* (`paine-kpa`/jalka): Retkeilijä seisoo yhdellä jalalla. Hän painaa maata voimalla $ {{F}}\,\text{N}$, ja kengän pohjan pinta-ala on $ {{A}}\,\text{cm}^{2}$.
  *Ratkaisun askeleet* (`paine-kpa`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (7 kpl): «Tulos on yksikössä $\text{N/cm}^{2}$, ei kilopascaleina. Muunna pinta-ala neliömetreiksi ($1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$) ja paine kilopascaleiksi ($1\,\text{kPa}=1000\,\text{Pa}$).» · «Voima saadaan kertomalla paine pinta-alalla, ei jakamalla: $F=pA$.»

**4. `fy9-r-hydrostaattinen-paine` «Hydrostaattinen paine»** (en: «Hydrostatic pressure»; fi-easy: «Paine nesteessä»)

- `hp-kpa` – kysymys: Laske nesteen hydrostaattinen paine pohjalla yksikössä $\text{kPa}$.
- `hp-vesi` – kysymys: Laske veden hydrostaattinen paine kyseisellä syvyydellä yksikössä $\text{kPa}$.
- `hp-syvyys` – kysymys: Laske syvyys veden pinnasta yksikössä $\text{m}$.

  *Esimerkkitilanne* (`hp-kpa`/bensiini): Bensiinitankissa on bensiiniä, jonka tiheys on $ {{rho}}\,\text{kg/m}^{3}$. Tankin pohja on syvyydellä $ {{h}}\,\text{m}$ bensiinin pinnasta. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
  *Ratkaisun askeleet* (`hp-kpa`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (9 kpl): «Putoamiskiihtyvyys $g$ puuttuu laskusta. Hydrostaattinen paine on $p=\rho g h$, ei $\rho h$.» · «Putoamiskiihtyvyys $g$ puuttuu laskusta. Syvyys saadaan kaavasta $h=\dfrac{p}{\rho g}$.»

**5. `fy9-r-tilanyhtalo` «Ideaalikaasun tilanyhtälö»** (en: «Ideal gas law»; fi-easy: «Kaasun tilanyhtälö»)

- `ty-p` – kysymys: Laske kaasun paine yksikössä $\text{kPa}$.
- `ty-v` – kysymys: Laske kaasun tilavuus yksikössä $\text{L}$.
- `ty-n` – kysymys: Laske kaasun ainemäärä yksikössä $\text{mol}$.

  *Esimerkkitilanne* (`ty-p`/astia): Suljetussa astiassa on ideaalikaasua $ {{n}}\,\text{mol}$. Kaasun lämpötila on $ {{T}}\,\text{K}$ ja astian tilavuus $ {{V}}\,\text{L}$. Kaasuvakio on $R={{R}}\,\text{J}/(\text{mol}\cdot\text{K})$.
  *Ratkaisun askeleet* (`ty-p`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (9 kpl): «Tilavuus on vielä litroina. Muunna se kuutiometreiksi: $1\,\text{L}=0{,}001\,\text{m}^{3}$.» · «Kaasuvakio $R$ puuttuu laskusta. Tilanyhtälö on $pV=nRT$, josta $n=\dfrac{pV}{RT}$.»

**6. `fy9-r-kaasun-tyo` «Kaasun tekemä työ»** (en: «Work done by a gas»; fi-easy: «Kaasun tekemä työ»)

- `tyo-j` – kysymys: Laske laajenevan kaasun tekemä työ yksikössä $\text{J}$.
- `tyo-kj` – kysymys: Laske laajenevan kaasun tekemä työ yksikössä $\text{kJ}$.
- `tyo-cm3` – kysymys: Laske laajenevan kaasun tekemä työ yksikössä $\text{J}$.
- `tyo-dv` – kysymys: Laske kaasun tilavuuden muutos yksikössä $\text{L}$.

  *Esimerkkitilanne* (`tyo-j`/ilmapallo): Ilmapallo paisuu vakiopaineessa $ {{p}}\,\text{kPa}$, ja sen tilavuus kasvaa $ {{dV}}\,\text{L}$.
  *Ratkaisun askeleet* (`tyo-j`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (11 kpl): «Tilavuuden muutos on vielä litroina. Muunna se kuutiometreiksi: $1\,\text{L}=0{,}001\,\text{m}^{3}$.» · «Tulos on kuutiometreinä. Muunna se litroiksi: $1\,\text{m}^{3}=1000\,\text{L}$.»

**7. `fy9-r-kaasulaki-vakio` «Tilanyhtälö vakioainemäärälle»** (en: «Combined gas law»; fi-easy: «Kaasun tila muuttuu»)

- `kl-isobaari-v` – kysymys: Laske kaasun tilavuus lämmityksen jälkeen yksikössä $\text{L}$.
- `kl-isobaari-t` – kysymys: Laske kaasun lämpötila lämmityksen jälkeen yksikössä $\text{K}$.
- `kl-isokoori-p` – kysymys: Laske kaasun paine lämpenemisen jälkeen yksikössä $\text{kPa}$.
- `kl-isoterminen-p` – kysymys: Laske kaasun paine lopussa yksikössä $\text{kPa}$.

  *Esimerkkitilanne* (`kl-isobaari-v`/ilmapallo): Ilmapallo tuodaan kylmästä lämpimään. Sen tilavuus on aluksi $ {{va}}\,\text{L}$ ja lämpötila $ {{ta}}\,\text{K}$. Lämpimässä ilman lämpötila on $ {{tb}}\,\text{K}$. Paine pysyy vakiona ja ilmamäärä ennallaan.
  *Ratkaisun askeleet* (`kl-isobaari-v`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (6 kpl): «Suhde on väärin päin. Vakiopaineessa tilavuus on suoraan verrannollinen lämpötilaan, joten $V_2=V_1\cdot\dfrac{T_2}{T_1}$.» · «Suhde on väärin päin. Vakiolämpötilassa paine on kääntäen verrannollinen tilavuuteen: kun tilavuus pienenee, paine kasvaa. Siksi $p_2=p_1\cdot\dfrac{V_1}{V_2}$.»

**8. `fy9-r-painovoima` «Painovoima»** (en: «Gravitational force»; fi-easy: «Painovoima»)

- `g-kg` – kysymys: Laske painovoima yksikössä $\text{N}$.
- `g-g` – kysymys: Laske painovoima yksikössä $\text{N}$.
- `g-kn` – kysymys: Laske painovoima yksikössä $\text{kN}$.
- `g-massa` – kysymys: Laske massa yksikössä $\text{kg}$.

  *Esimerkkitilanne* (`g-kg`/kirja): Paksun kirjan massa on ${{m}}\,\text{kg}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
  *Ratkaisun askeleet* (`g-kg`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (10 kpl): «Putoamiskiihtyvyys $g$ puuttuu laskusta. Painovoima on $G=mg$, ei pelkkä massan lukuarvo.» · «Painovoima ja massa eivät ole sama luku. Jaa painovoima putoamiskiihtyvyydellä: $m=G/g$.»

**9. `fy9-r-newton2` «Newtonin II laki»** (en: «Newton's second law»; fi-easy: «Newtonin II laki»)

- `n2-f` – kysymys: Laske kokonaisvoima yksikössä $\text{N}$.
- `n2-a` – kysymys: Laske kiihtyvyys yksikössä $\text{m/s}^{2}$.
- `n2-m` – kysymys: Laske kappaleen massa yksikössä $\text{kg}$.
- `n2-kn` – kysymys: Laske kokonaisvoima yksikössä $\text{kN}$.

  *Esimerkkitilanne* (`n2-f`/karry): Ostoskärryn massa on ${{m}}\,\text{kg}$ ja se kiihtyy tasaisella lattialla kiihtyvyydellä ${{ak}}\,\text{m/s}^{2}$.
  *Ratkaisun askeleet* (`n2-f`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (9 kpl): «Massan ja kiihtyvyyden summa ei ole voima. Newtonin II laki on $\Sigma F=ma$: kerro massa kiihtyvyydellä.» · «Tonni on $1000\,\text{kg}$, ei $1\,\text{kg}$. Massa pitää muuntaa kilogrammoiksi ennen laskua: $1\,\text{t}=1000\,\text{kg}$.»

**10. `fy9-r-resultantti` «Kokonaisvoima samalla suoralla»** (en: «Net force along a line»; fi-easy: «Kokonaisvoima samalla suoralla»)

- `res-n` – kysymys: Laske kokonaisvoiman suuruus yksikössä $\text{N}$.
- `res-kn` – kysymys: Laske kokonaisvoiman suuruus yksikössä $\text{kN}$.
- `res-sama` – kysymys: Laske näiden kahden voiman kokonaisvoiman suuruus yksikössä $\text{N}$.
- `res-tuntematon` – kysymys: Laske vastakkaiseen suuntaan vaikuttavan voiman $F_2$ suuruus yksikössä $\text{N}$.

  *Esimerkkitilanne* (`res-n`/laatikko): Laatikkoa työnnetään vaakasuoraan lattialla voimalla ${{f1}}\,\text{N}$ oikealle. Liukukitka vastustaa liikettä voimalla ${{f2}}\,\text{N}$ vasemmalle. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.
  *Ratkaisun askeleet* (`res-n`): Annettu ja kysytty. Periaate. Kaava. Muunnokset. Sijoitus. Vastaus. Järkevyys.
  *Virhepalaute-esimerkit* (7 kpl): «Vastakkaisten voimien suuruuksia ei lasketa yhteen. Kun voimat vaikuttavat vastakkaisiin suuntiin, vähennä pienempi voima suuremmasta: $\Sigma F=F_1-F_2$.» · «Kokonaisvoima puuttuu laskusta. Vastakkainen voima on se osa $F_1$:stä, joka ei tule kokonaisvoimaksi: $F_2=F_1-\Sigma F$.»


**Huomatut kielenhuoltokohdat (ei estä, ehdotan korjausta):**
- Pohja 1 `lampomaara-kj-ei-kilo`: "Tulos on joulejen luku." → ehdotus: "Tulos on jouleina."
- Pohja 10 `res-tuntematon` -palaute: "Vastakkainen voima on se osa $F_1$:stä, joka ei tule kokonaisvoimaksi" on epäselvä → ehdotus: "Vastakkainen voima on ero: $F_2=F_1-\Sigma F$."
- Pohjat jättävät pois: `fy9-r-lampolaajeneminen` ja `fy9-r-liukukitka` (generaattorin raja; ehdotus yhdestä jaetusta PR:stä: dimensioton yksikkö ja `1/K`, sama avaa hyötysuhteen 46.9).
**Suositus: hyväksy** tekstit sillä ehdolla, että kaksi yllä olevaa korjausta tehdään. Perustelu: kolme katselmointikierrosta, kaikki PASS; yhtenäinen seitsenvaiheinen malli.
**Riski.** Pieni–keskisuuri: 10 pohjaa × 3 kieltä on paljon tekstiä; opettajan lukema on näyte (yksi variantti per pohja), loput generoidaan samasta mallista. Sivu ei ole vielä näkynyt oikeassa asettelussa; tarkistetaan kun 46.9 on mainissa.

Vastaus: hyväksyn / korjaa: …

---

## 4. #1353 (75.G) TSC:n avaruussimulaatioehdotus (vaihe 1, vain ehdotus)

**Tila.** Luonnos; ristiriita mainin kanssa (`dirty`); `qa` punainen, `figure units 1/2` peruttu. Vain `docs/`; ei sisältöä.
**Jo hyväksytty.** **B 383** (2026-12-12): "Hyvä" ja "1-6 ok": ehdotus ja kaikki kuusi oletusta: (1) aikajana ensin; (2) vain NASA:n tai ESA:n vahvistamat tiedot; (3) kello ≈ 40 s ja skrollaus; (4) Newtonin tykki sallittu; (5) Spin Habitat L2:ssa valinnaisena; (6) NASA-valokuvat lähderivin kanssa. B 353/B 356 voimassa.
**Tiivistelmä (EHDOTUS.md).** Nykytilan auditointi ja viisi simulaatiota: Orbit Lab (L3, $v=\sqrt{GM/r}$, $T$), Signal Delay (L4, $t=s/c$), Power Budget (L10, $P=UI$, $E=Pt$), Spin Habitat (L2, $a_n=\omega^2 r$), Rocket & ΔV (valinnainen, ei ennen 1–3). Suositusjärjestys: aikajana → Orbit Lab → Signal Delay → Power Budget → Spin Habitat. Jokainen simulaatio 1–2 PR, ≈ 1,5–3 pv, kolme katselmointia. Mockupit: ![](d-mockup-timeline-1280.webp) ![](d-mockup-orbit-1280.webp) ![](d-mockup-delay-1280.webp)
**Mitä opettajalta pyydettiin:** kuusi avointa kysymystä (yllä), kaikki vastattu B 383:ssa. **Uutta kysyttävää ei ole.**
**Suositus: ei uutta hyväksyntää.** Perustelu: B 383 kattaa jokaisen kysymyksen. Koordinaattori korjaa ristiriidan ja voi yhdistää docs-only-poikkeuksella (B 330). Ainoa tarkennus: kysymys 2 kysyi myös Intia/Kiina-tapahtumia; B 383 vastasi "vain NASA/ESA-vahvistetut", joten niitä ei oteta mukaan.
**Riski.** Ei: ei sisältömuutosta.

Vastaus: (ei tarvita) / korjaa: …

---

## 5. #1373 (76.5-E) harjoituskoe ja vastaustekniikka yhteneviksi

**Tila.** Luonnos; `dirty`; `qa` punainen. Puuttuu: katselmoinnit (fi full, en ja fi-easy delta) ja asettelutarkistus, ajetaan hyväksynnän jälkeen.
**Jo hyväksytty.** B 375 kohta E ja B 392 kohta 2 (saa tehdä), **B 397 kohta 3**: "3 ok" = "harjoituskokeen uusi lause (fi/en/fi-easy) ja aikasuunnitelma-kuva (`plan`) hyväksytty". Lause ja kuva ovat samat kuin PR:n kuvauksessa; kysymystä ei esitetä uudelleen.
**Mitä tarkalleen muuttuu** (fi, en, fi-easy, `fy9-harjoituskoe` unit.md ja teacher.md, `figures.py` PLAN):

| | ennen | nyt |
|---|---|---|
| Lue ja valitse | 15 min | 25 min |
| Osa I | 50 min (noin 5 min/kohta) | 60 min (noin 6 min/kohta) |
| Osa II | 160 min (4 × noin 40) | 140 min (4 × noin 35) |
| Osa III | 110 min (2 × 55) | 110 min |
| Tarkistus | 25 min | 25 min |
| Yhteensä | 360 min | 360 min |

Uusi lause Rakenne-kappaleessa (fi): "Oikeassa kokeessa Osassa II on seitsemän tehtävää, joista valitaan neljä. Tässä harjoituskokeessa tehtäviä on kahdeksan, jotta valinnanvaraa on enemmän." en: "In the real exam Part II has seven problems, of which you choose four. This practice exam has eight, so that there is more to choose from." fi-easy: "Oikeassa kokeessa Osassa II on seitsemän tehtävää, ja niistä valitaan neljä. Tässä harjoituskokeessa tehtäviä on kahdeksan, jotta valinnanvaraa on enemmän." Lisäksi `plan`-kuva piirretty uudelleen mittakaavassa (tekstivaihtoehto päivitetty, 12,5 min:n jakoviiva), opettajan ohje: 25 / 60 / 35 / 55 min ja "kuusi minuuttia kuhunkin". Kuvan esikatselu on PR:n `site-preview`-artefaktissa (ei kuvaa tässä).
**Suositus: ei uutta hyväksyntää (B 397:ssä jo).** Perustelu: sama teksti ja kuva. Pyydä vain, että opettaja vahvistaa, että B 397:n "3 ok" koski juuri tätä 25 + 60 + 4·35 + 2·55 + 25 -jakoa (B 375 E mainitsi 50+60+4·35+2·55; ero: lue ja valitse 25, tarkistus 25).
**Riski.** Pieni: ajat ovat oppaita, ei sääntöä.

Vastaus: vahvistan jaon / korjaa: …

---

## 6. #1358 (75.G PR A) TSC lessonin 1 animoitu aikajana

**Tila.** Luonnos; `dirty`; `qa` punainen. Katselmoinnit (tiede, pedagogiikka, visuaalinen) PASS. 25 tapahtumaa 1957–2026, kellotila (≈ 40 s), teemasuodatus, skrollaus, reduced motion, 360 px.
**Jo hyväksytty.** B 383 (ehdotus ja kuusi oletusta), B 389 ja B 397 kohta 7 (Play-kysymys saa lisätä), **B 398** (teksti sanatarkasti: "joo"). **Huomio: B 398:n teksti ei ole vielä PR:ssä** (haaran tiedostoista ei löydy lausetta; vain pedagogiikkakatselmointi mainitsee puutteen). Työntekijän on lisättävä se (yksi push, main yhdistettynä).
B 398, en, lisättävä aikajanan johdantokappaleen viimeiseksi kappaleeksi: "Before you press Play, make a guess: in which decade do you think the most events happened? Write it down. Then check your guess with the bar at the top of the timeline."
**Hyväksyttävä (ei B-riviä löytynyt).**
- Kuusi uutta piirrettyä pienoiskuvaa `assets/sims/transatlantic/space-timeline/img/p-*.svg` (capsule, lander, probe, rover, satellite, shuttle; lisäksi kolme aiempaa piirrosta ja kolme aiempaa NASA-valokuvaa ennallaan). Ei logoja, ei henkilöitä, ei uusia valokuvia. ![](f-uudet-piirrokset.webp)
- Tapahtumakorttien englanninkieliset tekstit (25 kpl, 1–2 lausetta, päivämäärä, lähderivi NASA/ESA-sivu "checked 12 December 2026") ja uudet lessonin 1 tekstit (`timeline-intro`, `sim-timeline`: lead, howto, model, calc, kuvateksti, lähdelista). Esimerkki: "On 12 April 1961, a Soviet cosmonaut flew around Earth in the spacecraft Vostok 1. He was the first person to orbit Earth. The flight lasted about 108 minutes." Vahvistamattomia tapahtumia ei ole mukana (Luna 9, Salyut 1, ensimmäinen avaruuskävely, Falcon 9:n laskeutuminen, Chandrayaan-3 jätetty pois).
- Kuvakaappaukset: ![](f-aikajana-1280-start.webp) ![](f-aikajana-360-playing.webp)
**Suositus: hyväksy** piirrokset ja tekstit. Perustelu: B 383 hyväksyi sisällön rajaukset (vain NASA/ESA); kolme katselmointia PASS.
**Riski.** Pieni: yksittäinen tapahtumapäivä voi olla epätarkka (esim. Curiosity: sivun päivä ilman aikavyöhykettä; Spirit/Opportunity NASAn sivun päivät) – lähderivi sanoo sen.

Vastaus: hyväksyn / korjaa: …

---

## 7. FY6 YO: #1375 (47.4 luvun lopun lohko) ja #1400 (FY6:n YO-rivit tarkistettu)

**Tila.** #1375: ei luonnos (ready), `dirty`, `qa` ja `checks-1/2/3/5` punaisia; ei muuta yhtään julkaistua sivua, koska kaikki 224 riviä ovat vielä `luonnos`. #1400: luonnos, `qa` punainen, mergeable `blocked`; muuttaa vain `yo/tehtavat.json`:n (67 riviä `tarkistettu`, 157 `luonnos`), `test_yo_index.py`:n odotuksen ja jonon; näkyy sivuilla vasta kun #1375 on mainissa.
**Jo hyväksytty.** B 232/233 (lohko *Testaa ja arvioi* -vaiheen viimeisenä; T1–T4 sellaisinaan, en ja fi-easy A1), B 289 (YO-vastaavuus), B 343 (toinen lukija), **B 394** ("suositusten mukaan": D1 aurinkopaneeli 11.1–11.4 fy6-14:ään; A1 pääluvut; B ei rivejä fy6-12:lle; A2–A3 toisen lukijan sivuluvut kun perustelu selvä), B 392 kohta 1, B 420 (yöllä EI merkitä FY6:n YO-rivejä `hyväksytty`-tilaan ilman katselmointia). #1375:n lohkon tekstit ovat B 233:n T1–T4: "Näin tätä on kysytty YO-kokeessa" / "How this has been asked in the matriculation exam"; "Avaa YTL:n sivulla" / "Open on YTL's site"; lisäksi `hint` "Yritä ensin itse; YTL:n sivulla on tehtävä ja hyvän vastauksen piirteet." / "Try it yourself first; YTL's page has the task and the features of a good answer." ja "tehtävä {{n}}", "Kevät {{y}}", "Syksy {{y}}" (nämä vastaavat T1–T4:ää; tarkistettu T1 ja T3 sanatarkasti suunnitelmasta).
**Hyväksyttävä.**
1. **Lupa avata #1400 valmiiksi katselmoitavaksi** vasta, kun ulkoasun delta-katselmointi on tehty muuttuneille FY6-sivuille (fy6-2…15 paitsi fy6-1 ja fy6-16). Ilman tätä rivit eivät saa mennä `tarkistettu`-tilaan (B 420).
2. **Kahdeksan riviä, joissa toinen lukija muutti lukuja** (B 394 kattaa; näytetään tarkistukseksi): 2025-03-21 t6 6.3 → fy6-2 (pääluku), fy6-3, fy6-8; 2026-03-25 t6 6.4 → +fy6-3; 2018-09-28 t3 3.2 → +fy6-5; 2023-09-13 t4 4.2 → +fy6-4; 2025-09-17 t6 6.2 → +fy6-11; 2026-03-25 t6 6.1 → vain fy6-2; 2023-09-13 t4 4.7 → vain fy6-6; 2019-09-26 t3 3.3 → fy6-4 ja fy6-14.
3. **Jäävät `luonnos`-tilaan, jos et päätä toisin**: 2018-09 t8 ja 2020-03 t9 (ei fy6-12:lle, B 394); neljä A3-riviä, joissa lisäluvun perustelu ei ole selvä (2019-03 t9 9.2, 2020-03 t11 11.3, 2020-09 t3 3.2 [siirtäisi rivin fy6-12:een], 2024-03 t6 6.2); A4 2026-09 t6 6.2; D1 11.5. Voit päättää: merkitäänkö nämä, ja jos, millä luvuilla.
Rivejä per luku (näytettävät): fy6-2 1, -3 1, -4 4, -5 6, -6 5, -7 1, -8 2, -9 4, -10 6, -11 4, -12 1, -13 6, -14 6, -15 4; fy6-1 ja fy6-16 eivät saa lohkoa. Alle kolme riviä sallitaan.
**Suositus: hyväksy** (1) ja (2); (3) jätä toistaiseksi luonnokseksi. Perustelu: kaikki merkityt rivit ovat B 394:n mukaisia ja lohkon tekstit B 233:n mukaisia; epäselvät rivit eivät hyödytä oppilasta ennen selvitystä.
**Riski.** Pieni–keskisuuri: lohko näyttää linkin YTL:n sivulle; väärä luku ohjaa oppilaan väärälle sivulle. Linkkivalvonta ja `check --online` PASS.

Vastaus: hyväksyn / korjaa: …

---

## 8. CSI: #1390 (B1), #1392 (B3 Tutkintakansio), #1395 (B5a Kuvamittari)

### 8a. #1390 (81.1 B1) teema, kurssikuvake ja pilotti-tila
**Tila.** Luonnos; `dirty` (jaettu muutos: `templates/site.css`, `scripts/`, `lang/`); `qa` punainen. Selainkokeet (360 px, `test_home`) ajamatta Playwrightin puutteen vuoksi.
**Jo hyväksytty.** B 381, B 388 ("Csi saa julkaista"), B 392 kohta 5 ("voi julkaista, tee ikoni etusivulle"), **B 397 kohta 5**: "CSI-pilotin merkintä 'Pilotti' ja huomautusteksti hyväksytty". Tekstit samat kuin PR:ssä: fi "Pilotti" / "Tämä on kurssin pilotti: kurssi on kehitteillä ja ensimmäiset luvut ovat vasta tulossa. Laajuus ja sisältö ovat suunniteltuja ja vahvistettavia."; en "Pilot" / "This is a pilot: the course is in development and the first chapters are still to come. The scope and content are planned and to be confirmed."; fi-easy "Pilotti" / "Tämä on kurssin pilotti: kurssi on tekeillä ja ensimmäiset luvut tulevat vasta myöhemmin. Laajuus ja sisältö on suunniteltu, ja ne vahvistetaan vielä." Ei lupaa opintopisteitä.
**Hyväksyttävä.** Itse kuvake `assets/shared/module-icons/csi.svg` (suurennuslasi, asteikko, todistemerkki; samaa tyyliä kuin FY-kuvakkeet). B 392 antoi toimeksiannon, mutta kuvaketta ei ole esitetty eikä sille ole B-riviä: ![](h-csi-kuvake.webp) Teema: grafiitinharmaa, tummansininen, hillitty turkoosi; kontrastit 12,2 / 10,4 / 5,2 : 1 (AA); etusivun laattoihin ei kosketa (85.1).
**Suositus: hyväksy** kuvake. Perustelu: kuvake sopii tyyliin ja aiheeseen (tutkinta, mittaus). **Riski.** Pieni; vaihdettavissa myöhemmin. Kuvakaappaus kokonaisuudesta puuttuu, kunnes selainkokeet on ajettu.

Vastaus: hyväksyn / korjaa: …

### 8b. #1392 (81.1 B3) Tutkintakansio
**Tila.** Luonnos; `dirty`; yksikään tarkistus ei ole punainen (viimeisin ajo). Oma kansio `tyokalut/csi/`; yksi `ci_scope.py`-rivi ja yksi workflow-askel (jaettu: ajetaan yksin).
**Jo hyväksytty.** B 397 kohta 6; **B 401** (nimikkeet), **B 402** (tallennus-, virhe- ja vahvistusilmoitukset), **B 403** (kenttien nimet, H1–H5, otsikot ja ohjetekstit, "Ju" = joo). Todistekorttien sisältö = B2 §6:n teksti sellaisenaan (B 385). Ratkaisuavainta ei ole; avainvartija vihreä; ei verkkopyyntöjä.
**Jäljellä hyväksyttävää: ei mitään.** Tekstit, joita B 401–403 ei maininnut, ei ole; PR:n kuvauksen "hyväksymättömät"-osiot on hyväksytty sellaisenaan. Jäljellä vain tekniset: ristiriidan korjaus, jaettu muutos yksin ja katselmoinnit.
**Suositus: ei uutta hyväksyntää.** **Riski.** Pieni: sivu ei ole linkitetty mistään.

Vastaus: (ei tarvita)

### 8c. #1395 (81.1 B5a) Kuvamittari
**Tila.** Luonnos; `dirty`; `qa` punainen. Simulaatiolla ei ole vielä sivua (B5b/B5c upottaa); `test_sims.py` ja `test_i18n.py` ajetaan upotuksen jälkeen. 33 mallin ja 14 selaintarkistusta läpi.
**Jo hyväksytty.** B 381 (pilotti: kuvamittari kuuluu simulaatioihin), B 388. Käyttöliittymätekstejä (`sims.kuvamittari`) ei ole hyväksytty (yleislinja 2026-11-14: uusi teksti vaatii luvan).
**Hyväksyttävä (fi, ehdotukset sanatarkasti).** Avaa kuva · Mitattava (pituus / Rf (kromatogrammi)) · Yksikkö · Tunnettu pituus kalibroinnissa · Lukutarkkuus (yhden pisteen virhe) · Kumoa piste · Tyhjennä pisteet · Kopioi taulukko · "Kuva pysyy vain tämän sivun muistissa: sitä ei tallenneta eikä lähetetä." · ohjerivit "Osoita kaksi pistettä, joiden etäisyys tiedetään." / "Osoita mitattavan matkan alku- ja loppupiste." · taulukon otsikot Tulos, Epävarmuus, Yksikkö. (en ja fi-easy samoissa avaimissa `lang/*.json`.) Käyttötarkoitus: Rf ja kuidun halkaisija (µm); tulos `arvo ± u`, u pyöristetty yhteen merkitsevään numeroon.
**Avoimet koordinaattorille (ei opettajalle):** kansio `assets/sims/csi/` vs yksiköiden polku; `STATIC`-listaus (jaettu).
**Suositus: hyväksy** tekstit. Perustelu: minimaaliset, työkalun omia tarpeita; tietosuoja-rivi on tärkeä (kuva ei lähde minnekään). **Riski.** Pieni: kaikki oppilaan käyttöliittymä on uutta tekstiä, mutta neutraalia; `Rf` voi vaatia fi-easy-selityksen.

Vastaus: hyväksyn / korjaa: …
