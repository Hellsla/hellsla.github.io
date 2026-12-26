# FY1 ja FY2: kuvakorjaukset (jono 117.7, 2026-12-26)

Luonnoksia opettajan hyväksyttäviksi: **kuvia ei ole hyväksytty**. Lähde: `docs/audits/2026-12-23-kuvien-fysiikka/FY1-2.md`.
Arkit (NYT / UUSI, 1280 ja 390 px): `arkki-1-virheet.png`. WebP-muokkaukset tekee `webp.py`, arkit `arkit.py`.

## 1. Virheet

### fy2-7 `grid` (Sähköverkko)

Voimalaitos syöttää nyt muuntajaa eikä linjaa sen ohi; voimalinja on yksi virtapiiri, joka roikkuu eristimissä; sähköasemalla on
muuntaja ja kummallakin jännitteellä oma läpivientinsä; ennen kotia on pylväsmuuntaja (tämä on raportin harhaanjohtava löydös).
Sama korjaus on luvun kalvon piirretyssä kuvassa (`kalvo/grid`), jonka vanha paikkaus poistettiin.

| Kieli | Vaihtoteksti NYT | Vaihtoteksti UUSI |
| --- | --- | --- |
| fi | … voimalaitos ja sen muuntaja, kantaverkon voimalinja (jännite 110 kV:sta 400 kV:iin), sähköasema, jakeluverkon pylväät (20 kV) ja koti (0,4 kV, pistorasiassa 230 V). … | … voimalaitos ja muuntaja, joka nostaa jännitteen; kantaverkon voimalinja (110–400 kV); sähköasema, jonka muuntaja laskee jännitteen 20 kV:iin; jakeluverkon pylväät (20 kV); pylväsmuuntaja, joka laskee jännitteen 0,4 kV:iin; ja koti (pistorasiassa 230 V). … |
| en | … power plant and its transformer, national grid power line (voltage from 110 kV to 400 kV), substation, distribution network poles (20 kV) and home (0.4 kV, 230 V at the socket). … | … power plant and a transformer that raises the voltage; national grid power line (110–400 kV); substation, whose transformer lowers the voltage to 20 kV; distribution network poles (20 kV); pole-mounted transformer that lowers the voltage to 0.4 kV; and home (230 V at the socket). … |
| fi-easy | … voimalaitos ja sen muuntaja, kantaverkon voimalinja (jännite 110 kV:sta 400 kV:iin), sähköasema, jakeluverkon pylväät (20 kV) ja koti (0,4 kV, pistorasiassa 230 V). … | … voimalaitos ja muuntaja, joka nostaa jännitettä; kantaverkon voimalinja (110–400 kV); sähköasema, jonka muuntaja laskee jännitteen 20 kV:iin; jakeluverkon pylväät (20 kV); pylväsmuuntaja, joka on pylväässä ja laskee jännitteen 0,4 kV:iin; ja koti (pistorasiassa 230 V). … |

### fy1-4 `kettle` (Esimerkki 1)

Tehtävänannossa on nyt uusi kuva `kettle-data` (vain kuusi mittauspistettä). Entinen kuva `kettle` on ennallaan ja siirtyi
ratkaisun Tulos-vaiheeseen.

| Kieli | NYT | UUSI |
| --- | --- | --- |
| fi, uusi vaihtoteksti | (ei ollut) | Kuvaaja mittakaavassa: vedenkeittimen veden lämpötila T ajan t funktiona. Kuusi mittauspistettä minuutin välein; lämpötila nousee lähes tasaisesti noin 21 °C:sta noin 60 °C:seen. |
| en | (ei ollut) | Graph drawn to scale: the temperature T of the water in a kettle as a function of time t. Six data points, one minute apart; the temperature rises almost steadily from about 21 °C to about 60 °C. |
| fi-easy | (ei ollut) | Kuvaaja mittakaavassa: vedenkeittimen veden lämpötila T ajan t funktiona. Kuusi mittauspistettä minuutin välein. Lämpötila nousee lähes tasaisesti noin 21 asteesta noin 60 asteeseen. |
| fi, Tunnetut ja kysytty | Kuvaajassa on kuusi mittauspistettä, ja sovitettu suora on piirretty silmämääräisesti … | Kuvaajassa on kuusi mittauspistettä, ja niihin sovitetaan suora silmämääräisesti … |
| en | The graph has six data points, and the fitted line has been drawn by eye … | The graph has six data points, and a line is fitted to them by eye … |
| fi-easy | Sovitettu suora on piirretty silmämääräisesti pisteiden joukon keskeltä. | Pisteisiin sovitetaan suora silmämääräisesti pisteiden joukon keskeltä. |

Opettajalle: tekstimuutos tarvitaan, koska suora näkyy nyt vasta Tulos-vaiheessa.
