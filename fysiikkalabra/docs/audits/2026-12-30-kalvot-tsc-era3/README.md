# TSC:n kalvot, erä 3: oppitunnit 10–16 (työjono 120.2)

Sama tyyli ja rakenne kuin erissä 1 ja 2: englanti + suomalainen sanastopalkki, T näyttää suomeksi, ”Vihko”-tyyli.
Vain kalvot; verkkosivuja ei muutettu. Faktat, luvut, turvasäännöt ja tehtävät ovat oppitunnin omasta sisällöstä,
eikä koulun laitteita, määriä tai malleja nimetä. **Mitään ei julkaista ennen kuin olet katsonut kuvat ja termit;**
PR pidetään luonnoksena.

Kuvat: `<id>-kaikki.jpg` (kaikki vaiheet näkyvissä) ja `<id>-T.jpg` (suomeksi); uudet termit `termit.md`,
suomennokset `suomennokset.md`.

## Kalvot
| Oppitunti | Esitys | Kalvoja | Kynäkalvot |
|---|---|---|---|
| 10 | Apollo 13: Failure, Innovation and Problem-Solving | 16 | 8, 9, 14 |
| 11 | Space Entrepreneurship | 16 | 5, 8, 9 |
| 12 | Engineering Lab III: Improve | 16 | 5, 7, 10 |
| 13 | Writing Science | 16 | 11, 12 |
| 14 | Science Fiction 2040 | 16 | 3, 9, 13 |
| 15 | The Editorial Room | 16 | 5, 10 |
| 16 | Transatlantic Space Summit | 16 | 7, 10 |

Piirrokset on tehty esityksille. Kaikkia sivun tehtäviä ei ole kalvoilla; ne jäävät sivulle. Kirjapiiri III
(oppitunti 10) ei ole kalvolla, eivätkä oppitunnin 14 videot; Kirjapiiri IV (oppitunti 13) on.

## Testit
`test_oppituntikalvot.py --deck`: oppitunnit 10–16 kukin 323/0. `--shard common`: 949/0. Olen katsonut kaikkien
kalvojen kuvat englanniksi ja suomeksi.

## Avoimet asiat
1. **Epävarmat suomennokset:** elossapitojärjestelmä (life support), rajoitus (limit, sama sana kuin constraint),
   tekninen mahdollisuus (technological possibility), tallennereitti (recorded route); ks. `termit.md`.
2. **T-näkymä:** kuvien tekstit ja puhekehykset jäävät englanniksi kuten erissä 1 ja 2.
3. Oppituntien 10–16 väliltä en löytänyt ristiriitoja. Oppituntien 13 ja 15 jäähtymisarvot ovat oppitunnin 2
   harjoitusarvot; oppitunnin 16 viittaukset oppitunteihin 8 ja 12 pitävät. Erän 2 oppitunnin 9 lämpötilat korjataan
   haarassa claude/kalvot-tsc-era2.
4. Arvioijia (tiede, visuaalinen) ei ajettu.
