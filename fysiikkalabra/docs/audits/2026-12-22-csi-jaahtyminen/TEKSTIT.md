# Jäähtymissimulaatio: uudet tekstit (odottavat opettajan hyväksyntää)

Simulaatio `assets/sims/csi/jaahtyminen` ei ole vielä millään sivulla. `{{…}}` täyttyy luvulla yksikköineen. Lisäksi valikon arvot `± 0 °C`, `± 1 °C`, `± 2 °C` ja kuvan merkinnät $t$, $T$, $T_\mathrm{m}$, $\tau$.

| Avain | fi | fi-easy | en |
|---|---|---|---|
| `tauko` | Tauko | Tauko | Pause |
| `jatka` | Jatka | Jatka | Resume |
| `alusta` | Alusta | Alusta | Restart |
| `nopeus` | Nopeus | Nopeus | Speed |
| `hidas` | hidas | hidas | slow |
| `normaali` | normaali | normaali | normal |
| `nopea` | nopea | nopea | fast |
| `alku` | Alkulämpötila {{v}} | Lämpötila alussa {{v}} | Starting temperature {{v}} |
| `ymp` | Ympäristön lämpötila {{v}} | Ympäristön lämpötila {{v}} | Temperature of the surroundings {{v}} |
| `tau` | Aikavakio {{v}} | Aikavakio {{v}} | Time constant {{v}} |
| `lukema` | Lämpötilalukema {{v}} | Mitattu lämpötila {{v}} | Temperature reading {{v}} |
| `epavarmuus` | Ympäristön lämpötilan epävarmuus | Ympäristön lämpötilan epävarmuus | Uncertainty of the surroundings' temperature |
| `kuvaaja` | Kuvaaja | Kuvaaja | Graph |
| `k_lampotila` | lämpötila | lämpötila | temperature |
| `k_ln` | lämpötilaeron logaritmi | lämpötilaeron logaritmi | logarithm of the temperature difference |
| `ymp_ala` | ymp | ymp | surr |
| `lukemat` | {{t}} · {{T}} | {{t}} · {{T}} | {{t}} · {{T}} |
| `luettu` | Lämpötila on {{Tm}} hetkellä {{t}}. | Lämpötila on {{Tm}} hetkellä {{t}}. | The temperature is {{Tm}} at {{t}}. |
| `vali` | Jos {{Ta}} ja muut arvot ovat tarkkoja, mallin mukaan lämpötila {{Tm}} saavutetaan välillä {{lo}} – {{hi}}. | Jos {{Ta}} ja muut arvot ovat tarkkoja, lämpötila {{Tm}} saavutetaan mallin mukaan aikavälillä {{lo}} – {{hi}}. | If {{Ta}} and the other values are exact, the model says the temperature {{Tm}} is reached between {{lo}} and {{hi}}. |
| `vahintaan` | Jos {{Ta}} ja muut arvot ovat tarkkoja, mallin mukaan lämpötila {{Tm}} saavutetaan aikaisintaan hetkellä {{lo}}. Ylärajaa ei ole. | Jos {{Ta}} ja muut arvot ovat tarkkoja, lämpötila {{Tm}} saavutetaan mallin mukaan aikaisintaan hetkellä {{lo}}. Viimeistä mahdollista hetkeä ei ole. | If {{Ta}} and the other values are exact, the model says the temperature {{Tm}} is reached no earlier than {{lo}}. There is no upper limit. |
| `ei_koskaan` | Vesi ei jäähdy lämpötilaan {{Tm}}. | Vesi ei jäähdy lämpötilaan {{Tm}}. | The water never cools to {{Tm}}. |
| `yli` | Lukema on korkeampi kuin alkulämpötila. | Mitattu lämpötila on suurempi kuin lämpötila alussa. | The reading is higher than the starting temperature. |
| `ei_keskella` | Jos {{Ta}}, vesi ei jäähdy lämpötilaan {{Tm}}. | Jos {{Ta}}, vesi ei jäähdy lämpötilaan {{Tm}}. | If {{Ta}}, the water never cools to {{Tm}}. |
| `aikavali` | aikaväli | aikaväli | time range |
| `lampoa` | lämpöä | lämpöä | heat |

## Kuvat (390, 1280 ja 1920 px)

`alku`: lähtötila; 1280 ja 1920 px on otettu yksikkösivulta (simulaatio kokeen vieressä), 390 px pelkästä simulaatiosta; `ln`: logaritminen kuvaaja; `ei-ylarajaa`: lukema ympäristön epävarmuuden sisällä. Tiedostot `<nimi>-<leveys>.webp` tässä kansiossa.

## Luvulle CSI.03 (tiedekatselmointi)

"Mallin oletukset": vedellä yksi lämpötila, ympäristö ja aikavakio vakioita, haihtuminen vähäistä (kansi).
