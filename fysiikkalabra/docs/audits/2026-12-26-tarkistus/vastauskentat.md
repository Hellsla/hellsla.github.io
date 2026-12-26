# Numeeriset vastauskentät selaimessa (työjono 117.2, QA-05; opettaja 2026-12-26, B 1098)

Sivusto rakennettu omalla koneella (`python scripts/build.py`) `origin/main`-haaran tilasta `dd6c96793`.
Skripti `scripts/vastauskentat.py`; sisältöä ei ole muutettu, eikä skriptiä ole kytketty CI:hin.

## Korjaukset (koordinaattorin hyväksyntä, valtuutus B 910; rivi B 1103) ja uusintaajo

Alempana oleva raportti kuvaa tilan **ennen** korjauksia.

| Kohta | Tila |
|---|---|
| P0-1 `fy3-4` `exp-1` | Kenttää ei muuteta: kysymys on "kuinka monta kilopascalia … jokaista syvyysmetriä kohti", joten 9,8 kPa on oikea. Painetun ratkaisun korjaa FY3–FY4-haara. |
| P0-2…P0-5 FY14 | Korjattu: kaikki yhdeksän LaTeX-yksikköä tekstinä. `lint` hylkää `unit`-kentän, jossa on `$` tai `\`. |
| P1 | Korjattu `templates/inquiry.js`: "Lähellä"-alueella listattu virhe näytetään, kun syöte on lähempänä sitä kuin vastausta eikä listattu arvo itse ole hyväksytty. Testi `test_virhe.py`. |
| P2-1 `fy9-ympyraliike` `s8` b | Korjattu: kenttä näkyy suomeksi. |
| P2-2 `fy8-12-L2-09` | Tehdään FY7–FY8-haarassa (#2160), jossa sama tehtäväsarja on auki. |
| P2-3 kelvin | Korjattu `templates/virhe.js`: kymmenen potenssi on suuruusluokkavirhe, paitsi jos erotus on 273,15 (± 0,5), jolloin se on edelleen kelvinvirhe. |
| P2-4, P2-5 | Ei muuteta. |
| Yöajo | `answer fields`, kahdeksan osaa; vain yöajo ja käsin käynnistetty ajo. Ei ajettu vielä GitHubissa. |

Yhdeksän yksikön kolme katselmointia on uusittu: kaikki PASS. Uusintaajossa 9270/9270 kenttää (yksi enemmän: `s8` b),
**0 P1** ja P0 vain `fy3-4` `exp-1` (kolme kieltä). Ensimmäinen uusintaajo käynnistettiin ennen katselmointien valmistumista,
joten siitä puuttui 11 sivua; ne rakennettiin ja ajettiin erikseen samalla koodilla.

Katselmoijien huomiot, joita tämä muutos ei koske (ei korjattu):
- `fy14-big-machines`: "1960 km/s" hylätään, vaikka nopeus on oikea (tehtävä pyytää yksikössä 10⁶ m/s).
- `fy14-iron-curtain`: "11600000 K" saa listatun virheen palautteen, "1.16·10^7 K" hyväksytään.
- `fy14-secret-fusion`: tallennettu vastaus 430,9, pitäisi olla 431,0 (toleranssin sisällä).
- `fy9-ympyraliike` `s8` b: "piste $a_\mathrm{n} = 3{,}0$" rinnastaa pisteen ja kiihtyvyyden.

## Tulos lyhyesti

- **P0: 5 tehtävää.** Oikea vastaus hylätään: `fy3-4` `exp-1` (fi, en, fi-easy) ja neljä FY14:n englanninkielistä kenttää.
- **P1: 9 tehtävää.** Listattu tyyppivirhe saa palautteen "Lähellä" eikä omaa selitystään.
- Toleranssin rajat, tyhjä ja ei-numeerinen syöte, johdetut virhevihjeet, saman tehtävän kenttien avaimet, vastauksen
  säilyminen sivun päivityksessä ja kokeen päättämisen tarkistus: **ei yhtään poikkeamaa**.

## Kattavuus

Kentät: kokeiltu / yhteensä. 510 sivua, noin 3,7 miljoonaa syötettä.

| Kurssi | fi | en | fi-easy |
|---|---|---|---|
| FY1 | 183/183 | 183/183 | 183/183 |
| FY2 | 189/189 | 189/189 | 189/189 |
| FY3 | 373/373 | 373/373 | 373/373 |
| FY4 | 388/388 | 388/388 | 388/388 |
| FY5 | 377/377 | 377/377 | 377/377 |
| FY6 | 348/348 | 348/348 | 348/348 |
| FY7 | 368/368 | 368/368 | 368/368 |
| FY8 | 362/362 | 362/362 | 362/362 |
| FY9 (yksiköt, tehtäväpankki, minikokeet, harjoituskoe) | 490/490 | 491/491 | 491/491 |
| FY14 (vain englanniksi) | – | 33/33 | – |
| **Yhteensä 9269** | 3078/3078 | 3112/3112 | 3079/3079 |

- Mukana luvut, Sovellat, kokeet, tehtäväpankit, tutkimus ja 362 pitkän tehtävän kenttää.
- Rutiiniharjoitukset: 442/442 numeerista muunnosta joka kielellä, kaikki 129 361 riviä kieltä kohti tarkistussäännöllä
  (`flJudge`) ja jokainen muunnos kerran itse lomakkeen kautta.
- Kokeen päättäminen: 87/87 minikokeiden ja harjoituskokeen lyhyttä kenttää.

**Näin kokeiltiin.** Sivun omat käsittelijät (`form.requestSubmit`), lisäksi yksi kenttä sivua kohti näppäimistöllä.
Oikea arvo luettiin **painetusta ratkaisusta**, ei `data-answer`-kentästä: pilkku ja piste, kentän ja ratkaisun yksikkö,
kymmenen potenssin kirjoitustavat (`·10^`, `×10^{}`, `*10^`, `e`, yläindeksi, `x 10^`, purettu desimaaliluku),
yhdysmerkki ja oikea miinus. Toleranssi: 97 % ja 103 % säännön leveydestä (suurin näistä: 2 %, tehtävän toleranssi,
puoli yksikköä viimeisessä numerossa).

**Ei kokeiltu:** valinta-, väittämä- ja järjestystehtävät, simulaatioiden säätimet (simulaatioskriptit estettiin
ajossa), valmentajasivu, oikea puhelin (vain `inputmode` tarkistettu), Firefox ja Safari.

## P0: oikea vastaus hylätään

### P0-1 `fy3-4`, tutkimus `exp-1` (fi, en, fi-easy)
Kenttä: 9,81, yksikkö `kPa`. Ratkaisun vastaus: "$9{,}8\,\text{kPa/m}$". Kun sen kirjoittaa kenttään, palaute on
"Yksikkö ei sovi tähän suureeseen".
**Korjaus:** `content/{fi,en,fi-easy}/FY3/fy3-4/inquiry.json` (fi rivi 171, en ja fi-easy rivi 175):
`"unit": "kPa"` → `"unit": "kPa/m"`. Sivuvaikutus: tämän jälkeen "9,8 kPa" hylätään yksikön takia; kentän vieressä
näkyy silloin kPa/m.

### P0-2…P0-5 FY14: yksikkö on LaTeXia, eikä tarkistus lue sitä (vain en)
Kun `data-unit` on LaTeXia, yksikön potenssia ei tunnisteta. Koko vastaus kirjoitettuna saa palautteen "väärä
suuruusluokka", ja pelkkä kerroin hyväksytään. Myös väärä yksikkö menee läpi, ja ruudunlukijalle annettu
`aria-label` sisältää raakaa LaTeXia.

| Tiedosto `content/en/units/…/inquiry.json` | Tehtävä | Hylätty oikea vastaus | Nyt | Korjaus |
|---|---|---|---|---|
| `fy14-fotoni` r. 319 | `em-task` | 1,74·10^11 C/kg | `"${\\cdot 10^{11}\\ \\text{C/kg}}$"` | `"· 10¹¹ C/kg"` |
| `fy14-photoelectric` r. 326 | `planck-data` | 6,60·10^-34 J·s | `"${}\\cdot 10^{-34}\\ \\text{J} \\cdot \\text{s}$"` | `"· 10⁻³⁴ J·s"` |
| `fy14-big-machines` r. 239 | `beam-speed` | 1,96·10^6 m/s | `"${}\\cdot 10^{6}\\ \\text{m/s}$"` | `"· 10⁶ m/s"` |
| `fy14-iron-curtain` r. 277 | `kev-kelvin` | 11,6·10^6 K | `"${}\\cdot 10^{6}\\ \\text{K}$"` | `"· 10⁶ K"` |

Ehdotetuilla yksiköillä tarkistussääntö (`flJudge`) hyväksyy koko vastauksen (kokeiltu kaikille neljälle).
Samalla kannattaa muuttaa tekstiksi muutkin LaTeX-yksiköt: `fy14-fotoni` r. 372 `mm`, `fy14-fusion-society` r. 327 `kg`,
`fy14-magnetic-confinement` r. 367 `cm`, `fy14-plasma` r. 208 `s`, `fy14-secret-fusion` r. 261 `eV`.
Estoksi: `lint` hylkää `unit`-kentän, jossa on `$` tai `\`. Sisällön muutos vanhentaa yksikön katselmoinnit.

## P1: tyyppivirheen oma palaute jää näkymättä

Listattu väärä arvo on 2–5 %:n päässä vastauksesta. `templates/inquiry.js` rivi 538 ohittaa tyyppivirheet, kun tila on
"Lähellä", joten opiskelija saa vain "Tarkista pyöristys".

| Sivu | Tehtävä | Arvo | Vastaus |
|---|---|---|---|
| `fy5-14` | `siirto` | 2012 | 2077 Hz |
| `fy6-9` | `siirto` | 1,75 | 1,68 |
| `fy7-10` | `siirto` | 39,9 | 41,7° |
| `fy7-11` | `tarkistus-2` | 2000 | 1946 km/s |
| `fy7-13` | `koe-2` | 17,70 | 18,6° |
| `fy7-15` | `sovitus` | 374 | 360,7 lx |
| `fy9-tasavirta` | `aineisto` | 0,520 | 0,50 µΩ·m |
| `fy9-aallot-pankki` | `p-22` | 65 | 62,0 dB |
| `fy9-aallot-pankki` | `p-24` | 101,2 | 96,5 dB |

**Korjaus (yhteinen, yksi muutos, ei kokeiltu):** `inquiry.js` osa 4: ohita vain tila `ok`; tilassa `close` näytä
listattu palaute, kun syöte on lähempänä listattua arvoa kuin vastausta
(`Math.abs(v - m.value) < Math.abs(v - Number(form.dataset.answer))`).

## P2: muut

1. **`fy9-ympyraliike` Sovella `s8` b): suomenkielisellä sivulla ei ole kenttää, en ja fi-easy -sivuilla on.** Rivin
   "a-kohdan kuvaajan piste" takia `practice.follows_earlier` pitää kohtaa jatkokohtana, vaikka b) ei käytä a-kohdan
   tulosta. **Korjaus:** `content/fi/units/fy9-ympyraliike/sovella/solutions.md` rivi 577: "a-kohdan kuvaajan piste" →
   "kuvaajalle merkitty piste" (kuten a-kohdassa).
2. **`fy8-12-L2-09`: ratkaisun yksikköä ei tunnisteta.** Ratkaisu: "$140\,\text{pulssia/min}$", kentän yksikkö `min⁻¹`;
   "140 pulssia/min" (en "140 pulses/min") antaa "Yksikköä ei tunnistettu". **Korjaus:**
   `content/{fi,en,fi-easy}/FY8/fy8-12/exercises/solutions.md`, vastausrivi: `$140\,\text{min}^{-1}$`.
3. **Kertoimella 10 väärä lämpötila saa kelvin/celsius-palautteen**, kun erotus sattuu olemaan noin 273:
   `fy3-12-L1-03` (300, vastaus 30 K), `fy3-13-L2-06` (−30,2, vastaus −302 °C), `fy9-lampo-pankki` `p-1` (29,8,
   vastaus 298 K), en `fy14-classical-limits` `camera` (30,8, vastaus 308 K). **Korjaus:** `templates/virhe.js`
   `flMistake`: ohita kelvin-sääntö, kun suhde on kymmenen potenssi.
4. **Väärä yksikkö hyväksytään 171 suomenkielisessä kentässä** (suunniteltu varaventtiili): 114 kentässä yksikkö on
   sana, jota taulukko ei lue (kertaa, dB, €, kpl …), 57:ssä yksikkö alkaa kymmenen potenssilla (esim. "3,99 kg"
   hyväksytään kentässä `10¹⁴ m³/s²`, `fy5-5-L2-07`). Potenssiyksiköissä väärän suureen voisi hylätä (`virhe.js`
   `flJudge`, p10-haara); ei ehdoteta muutosta ilman päätöstä.
5. **Pyöristettynä kirjoitettu tyyppivirhe saa yleispalautteen** (suomeksi 72 sivulla, 119 tehtävässä): listattu arvo tunnistetaan
   vain toleranssin sisällä, ja kaksinumeroinen pyöristys voi olla sen ulkopuolella. Ei virhe; vertailuleveydeksi voisi
   ottaa myös puoli yksikköä viimeisessä numerossa. Tehtävät:
   fy1-4: L1-01, L1-08; fy1-6: exp-1; fy2-2: L2-06; fy2-3: L3-01; fy2-4: L1-01, tarkistus-2; fy2-5: L1-01, L2-05, siirto, tarkistus-2; fy2-6: L1-05, L2-05, L3-03, data-viikko; fy2-7: siirto; fy2-8: L1-01, L2-10, L3-03; fy3-1: check-2, siirto; fy3-10: check-2; fy3-16: loyly; fy3-5: check-2; fy3-7: siirto; fy4-12: L2-04; fy4-16: siirto; fy4-5: L1-02, check-2, siirto; fy4-9: L3-01; fy5-10: tarkistus-2; fy5-11: siirto, tarkistus-2; fy5-15: L1-02, L2-03; fy5-16: L2-03, L2-04; fy5-17: L2-09; fy5-4: L1-03, L2-02, L2-03; fy5-5: tarkistus-2; fy5-7: tarkistus-2; fy5-8: L1-03, siirto; fy5-9: L1-01; fy6-1: check-2; fy6-10: L1-05, L2-02, L3-05; fy6-11: L2-04, siirto; fy6-12: L3-02, L3-03, siirto; fy6-13: L1-03, L2-04, L2-07, L2-09, L3-02; fy6-15: L2-02, L3-02; fy6-16: L1-05, L3-03, L3-05, tavat; fy6-5: L2-01; fy6-7: L2-01; fy6-8: L1-04, L2-01, L2-04; fy6-9: L2-06, siirto; fy7-11: siirto; fy7-13: koe-2; fy7-2: tarkistus-3; fy7-3: L2-03, L3-01; fy7-6: L2-03, L3-01; fy7-7: L1-01, L2-01, L3-05; fy7-8: L1-03; fy7-9: tarkistus-2; fy8-12: L1-03; fy8-16: L2-03, L3-01; fy8-3: L2-04; fy8-4: siirto, tarkistus-2; fy9-aallot-pankki: p-21, p-24, p-4, p-5; fy9-aallot: poiju; fy9-energia-pankki: p-14; fy9-energia: pelletti; fy9-kaasut: tarkistus-2; fy9-koe: testi-4; fy9-lampo: amme; fy9-liike-pankki: p-3; fy9-liike: potkulauta, tarkistus-2; fy9-minikoe-m30-aihe-2: amme; fy9-minikoe-m30-aihe-4: poiju; fy9-minikoe-m60-osa2-1: potkulauta; fy9-mittaaminen: tangentti-nopeus; fy9-moderni-pankki: p-22; fy9-sahkokentta-pankki: p-8; fy9-sahkokentta: sahkoauto; fy9-sailymislait-pankki: p-14; fy9-tasavirta-pankki: p-13; fy9-tasavirta: aineisto, keitin; fy9-voimat: tarkistus-2; fy9-ympyraliike-pankki: p-3, p-8

## Käsin luetut poikkeamat, jotka eivät olleet sivun vikoja

Skriptin omia virheitä löytyi ensimmäisissä ajoissa ja ne korjattiin ennen lopullista ajoa (taitetut tehtäväkortit,
simulaatio- ja koetilaskriptien esto, yksikkö ilman välilyöntiä ennen `10⁻²⁷`, "1 mm" luettuna vastaukseksi 0,5).
Painetusta ratkaisusta ei saatu lukua kentän yksikössä kentissä `fy9-kaasut-s9` a (1,85 kJ, kenttä J), `fy9-voimat-s1`
b (1,3 kN, kenttä N), `fy8-16` `siirto` (260 Mpc, avain 256,9) ja en `fy14-fusion-society` `fuel-data` (luku sanoina);
kolme ensimmäistä kokeiltiin käsin ja hyväksytään. `fy9-energia-s1` a (en) on skriptin lukuvirhe (laskulauseke).
Tutkimuksen kysymys, joka näkyy vasta mittausten jälkeen, ei ole puuttuva kenttä.

## Skripti ja ehdotus CI:hin

```
python scripts/build.py
python scripts/vastauskentat.py --jobs 4          # koko sivusto, noin 20 min (4 ydintä)
python scripts/vastauskentat.py --shard 1/8 --jobs 2   # yksi osa, mitattu 4 min 43 s
```

Tulos on `preview/vastauskentat/result.json` (ei versionhallinnassa). Skripti palauttaa virheen, jos yksikin P0 tai P1
löytyy; rivi on skriptin odotuksen ja sivun ero, joten uusi rivi luetaan ennen korjausta.

**Ehdotus (ei tehty):** yöajoon (`full run`) kahdeksan rinnakkaista työtä `--shard k/8 --jobs 2`, noin 5 min kukin.
Pull requesteissa vain muuttuneet sivut (`--pages`). Ennen kytkentää P0- ja P1-kohdat korjataan tai päätetään
hyväksytyiksi, muuten ajo on punainen.
