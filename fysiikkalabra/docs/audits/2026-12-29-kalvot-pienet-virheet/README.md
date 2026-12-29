# Oppituntikalvojen pienet virheet (työjono 117.14 ja 122.1)

Vain kalvojen omat lähteet muuttuivat. Oppituntisivut, yhteiset skriptit, css, js ja `sanasto.json` ovat ennallaan.
Kuvaparit (NYT vasemmalla, UUSI oikealla, 1920 × 1080 pienennettynä) ovat tässä kansiossa.

## Korjattu

| Kohta | Muutos | Kuva |
|---|---|---|
| fy4-5 otsikko | "An lift" → "A lift" | `fy4-5-en-09` |
| fy2-7 `vertailu` | suomeksi "Lähteet:" → "Lähde:" (lähteitä on yksi, englanti sanoo "Source:") | `fy2-7-09` |
| fy5-5 `miksi` | englanti 2,0 N → **1.96 N**, kuten suomi; turhaksi käynyt `same`-poikkeus poistettu | `fy5-5-en-15` |
| fy5-14 kalvo 6 | "20 Hz" ja "20 kHz" olivat päällekkäin | `fy5-14-en-06` |
| fy5-13 kalvo 10 | "ilman siirtymä" ja "molemmat päät auki" olivat päällekkäin (fi, en, en+fi); kalvolla on nyt oma kuva `kalvo/putket` | `fy5-13-10`, `fy5-13-en-10` |
| fy1-6 kalvo 7 | englanniksi "weight" ja "air resistance" osuivat toisiinsa; vasaran "paino" nousi ylemmäs | `fy1-6-en-07` |
| fy4-3 raketti | englanniksi F_KR, F_RK → F_ER, F_RE | `fy4-3-en-13` |
| fy4-8 kansi | E_k-pylväät oransseiksi (B 1039); samalla \|W\| violetiksi kuten oppituntisivun kuvassa, koska se oli sama oranssi | `fy4-8-en-fi-01` |
| fy6-10 kansi (en+fi) | pitkä termi "law of conservation of charge" pois kannen palkista; se on edelleen kalvon `sailyminen` palkissa | `fy6-10-en-fi-01` |

**fy5-5: miksi 1,96 N.** Oppituntisivu sanoo kummallakin kielellä 1,96 N, ja `lesson-answers.py` laskee 1,9596 N.

**fy4-3: miksi E eikä G.** Kalvon käännöstiedostossa oli jo parit `KR → ER` ja `RK → RE` (exhaust gases), mutta ne eivät
osuneet kaavaan. G sekoittuisi painoon. Kuvassa lukee edelleen "gases".

## Oli jo kunnossa

Katsottu kuvina (1920 × 1080) ja lisäksi verrattu koneellisesti nimien päällekkäisyyttä:

- Päällekkäiset nimet: fy3-11 ("T2"), fy4-9, fy4-11 (x-akselin luvut ovat tiiviit mutta erillään), fy5-17, fy6-6, fy6-9,
  fy6-14, fy6-16, fy7-1, fy7-7, fy8-11 ja fy8-12. En muuttanut niitä.
- fy5-5: puu ja kuu eivät leikkaudu.
- fy9-mittaaminen: "k = Δy/Δx" on lähellä x-akselia mutta sen yläpuolella.
- fy9-lampo: simulaation lukema ja valikot näkyvät kokonaan (1920 × 1080 ja 1280 × 720).

## Ei tehty

- **fy9-kaasut, simulaation valikko:** englanniksi "isothermal (temperature constant)" katkeaa valikossa (koko teksti
  näkyy heti sen alla). Korjaus vaatii muutoksen simulaation tyyliin tai `lang/en.json`-tekstiin.
- **fy4-13 kalvo 14 ja fy5-2 kalvo 15, sanastopalkki:** kokeilin palkin kanssa sarakeleveyksiä, `tight`-luokkaa ja kuvan
  rajauksia. Sisältö ylittää tilan joka kerta 3–4 px, joten testi hylkää dian. Vaatii tyylimuutoksen (`oppitunti.css`),
  kuten #2197:n raportti totesi. Kalvot ovat ennallaan.
- **Huomio oppituntisivusta (ei muutettu):** fy5-13:n putkikuva `putket` piirretään sivun `figures.py`:ssä niin, että
  "ilman siirtymä" ja "molemmat päät auki" ovat lähes samalla korkeudella. Sivun näkymää en tarkistanut.
- #2169:n raportin desimaalipilkku englanninkielisissä simulaatioissa (fy2-1–2-3, fy3) ei kuulunut tähän tehtävään.

## Tarkistukset

- `test_oppituntikalvot.py --deck` yhdeksälle muutetulle esitykselle (fy1-6, fy2-7, fy4-3, fy4-5, fy4-8, fy5-5, fy5-13,
  fy5-14, fy6-10): 0 virhettä. Testi vaatii EN+FI-dioilta 12 px tyhjää.
- `test_oppituntikalvot.py --shard common`: 949 läpi, 0 virhettä.
- Koko sivustoa ei rakennettu.
