# TSC:n kalvot, erä 2: oppitunnit 5–9 (työjono 120.2)

Sama tyyli ja rakenne kuin erässä 1: englanti + suomalainen sanastopalkki, T näyttää suomeksi, ”Vihko”-tyyli.
Verkkosivuista muutettiin vain oppitunnin 9 esimerkkilämpötilat. Faktat, luvut ja tehtävät ovat oppitunnin omasta sisällöstä, eikä koulun
pajan laitteita tai määriä nimetä. **Mitään ei julkaista ennen kuin olet katsonut kuvat ja termit;** PR pidetään
luonnoksena.

Kuvat: `<id>-kaikki.jpg` (kaikki vaiheet näkyvissä) ja `<id>-T.jpg` (suomeksi); uudet termit `termit.md`,
suomennokset `suomennokset.md`.

## Kalvot
| Oppitunti | Esitys | Kalvoja | Kynäkalvot |
|---|---|---|---|
| 5 | Engineering Toolkit | 16 | 4, 7, 16 |
| 6 | Mission Design | 16 | 6, 13, 16 |
| 7 | Engineering Lab I: Build | 16 | 3, 8, 14 |
| 8 | Engineering Lab II: Test | 16 | 4, 7 |
| 9 | Data Lab | 16 | 6, 11, 13 |

Piirrokset ovat uusia, paitsi oppitunnin 9 pieni osa sivun omista kuvista. Sivun kuvien suurennetut tekstit
menivät kalvolla päällekkäin, joten kytkentä-, vuokaavio- ja pistekuvaajat on piirretty esityksille uudestaan.
Oppitunnin 9 esimerkkilämpötilat on laskettu sivulla ja kalvoilla 10 astetta (B 1175), koska oppitunnin 6 turvaohje rajaa veden 50 °C:seen; tiedekatselmus `katselmointi-science.md`. Kaikkia sivun tehtäviä ei ole kalvoilla; ne jäävät sivulle.

## Testit
`test_oppituntikalvot.py --deck`: oppitunnit 5–9 kukin 323/0. `--shard common`: 949/0. Kalvojen testit ajettu uudelleen korjausten jälkeen. Yksi varoitus: oppitunnin 5
kalvosta 10 on 46 % tyhjää. Olen katsonut kaikkien kalvojen kuvat englanniksi ja suomeksi.

## Avoimet asiat
1. **Epävarmat suomennokset:** ulostulo (output), turvamarginaali (margin);
   ks. `termit.md`.
2. **T-näkymä:** kuvien tekstit ja puhekehykset (”I predict that …”) jäävät englanniksi kuten erässä 1.
3. Kalvoille ei ajettu arvioijia (tiede, visuaalinen).
