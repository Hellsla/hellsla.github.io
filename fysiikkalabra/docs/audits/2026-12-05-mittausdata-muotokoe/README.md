# Mittausdatan muotokoe: aukeaako CSV Graphical Analysis Prossa?

Päiväys 2026-12-05. Työjono 52.0. Suunnitelma: `docs/audits/2026-12-05-mittausdatan-vienti-suunnitelma.md` (luvut 3, 4 ja 8 PR 0).
Tämä on pelkkä koe: sivustolla ei ole vielä mitään vientiä, eikä tähän kansioon tule koodia.

## Mitä koe selvittää

Suunnitelman tiedot Vernierin tiedostomuodosta ovat oletuksia, joita ei ole voitu tarkistaa. Koe kertoo, millaisen CSV-tiedoston
Graphical Analysis Pro (GA Pro) avaa, jotta sivun lataama tiedosto voidaan tehdä oikeanlaiseksi ennen kuin yhtään koodia kirjoitetaan.

## Tiedostot (kansiossa)

Molemmissa on sama data: fy3-4:n Kuolleenmeren veden tiheys -koe, $\rho = 1240\,\text{kg/m}^3$, syvyydet $4$–$20\,\text{m}$, paine
kPa. Mukana on sisäänrakennettu simuloitu hajonta (σ = 1,0 kPa, rajaus ±2σ, deterministinen). Odotettu sovitus: kulmakerroin
$12{,}165\,\text{kPa/m}$, vakiotermi $101{,}34\,\text{kPa}$, jäännöskeskihajonta $1{,}57\,\text{kPa}$.

| Tiedosto | Sisältö |
|---|---|
| `ruukkilabra-fy3-4-koe3-simuloitu-hajonta.csv` | otsikkorivi `Data Set 1: h(m),Data Set 1: p(kPa)` ja 5 datariviä, **ei** metariviä |
| `ruukkilabra-fy3-4-koe3-metarivi-simuloitu-hajonta.csv` | sama, mutta ensimmäisenä rivinä `# simuloitu data, ruukkilab.fi, mittausvirhe: kyllä` |

Muoto: UTF-8 ilman BOM:ia, rivinvaihto LF, erotin pilkku, desimaalierotin piste.

| h (m) | p (kPa) |
|---|---|
| 4 | 151,7 |
| 8 | 196,8 |
| 12 | 246,6 |
| 16 | 296,2 |
| 20 | 345,3 |

## Tee näin

Aloita **ilman metariviä** olevasta tiedostosta, sitten metarivillinen. Jos käytettävissä on useita laitteita, kokeile ainakin
työpöytä tai web (pääohjelma); puhelin on toissijainen.

1. Avaa Graphical Analysis Pro ja tuo tiedosto (esim. Tiedosto → Avaa tai Uusi koe → Valitse tiedosto; oikea reitti on osa kokeen tulosta).
2. Katso:
   - **Aukeaako?** Tuleeko virheilmoitus, tyhjä taulukko vai kaksi saraketta ja 5 riviä?
   - **Sarakkeiden nimet ja yksiköt.** Näkyykö `h` yksikkönä `m` ja `p` yksikkönä `kPa`? Onko nimessä esim. `Data Set 1:` mukana?
   - **Desimaalierotin.** Onko `151,7` luettu lukuna 151,7 (ei 1517 eikä tekstinä)? Vaikuttaako laitteen kieliasetus (suomi)?
   - **`#`-rivi.** Ohittaako GA metarivin hiljaa, näyttääkö sen datana tai otsikkona vai estääkö se avaamisen?
   - **X ja Y.** Onko `h` valittu valmiiksi x-akselille ja `p` y-akselille?
3. Sovita suora: **Käyrän sovitus** → **Lineaarinen**. Kirjaa kulmakerroin ja vakiotermi. Odotus: noin $12{,}165$ ja noin $101{,}34$.
4. Jos tiedosto ei aukea: kokeile avata se myös tavallisella taulukko-ohjelmalla ja kerro, näkyykö siellä oikein. Voit myös kokeilla
   liittää arvot GA:han leikepöydän kautta (kopioi taulukko).

## Lomake tuloksille (kopioi vastaukseksi)

```
Laite ja ohjelma (esim. Windows, GA Pro 5.x / web / iPad): 
Tiedosto 1 (ilman metariviä):
  aukesi (kyllä / ei / virhe, mikä):
  sarakkeiden nimet ja yksiköt (näkyvät sellaisenaan / muuten, miten):
  desimaalit oikein (kyllä / ei, miten väärin):
  X/Y oikein valittu (kyllä / ei):
  sovitus: kulmakerroin = , vakiotermi = 
Tiedosto 2 (metarivi):
  aukesi (kyllä / ei / virhe):
  metarivi (ohitettiin / näkyy datana / näkyy otsikkona / esti avauksen):
  muut erot tiedostoon 1 verrattuna:
Avaamisen reitti (valikot, jotka painoit):
Oliko mitään yllättävää? (esim. tiedoston nimi muuttui, GA kysyi erotinmerkkiä):
```

## Mitä tuloksella tehdään

- Ilman metariviä aukeaa ja `#`-rivin kanssa myös: tiedostoon lisätään metarivi (B 261, suunnitelman P1).
- Ilman metariviä aukeaa, mutta `#`-rivi rikkoo: ei metariviä, rehellisyysmerkintä vain tiedoston nimessä ja tilarivillä.
- Vain jokin toinen muoto aukeaa (otsikko ilman `Data Set 1:`, erotin `;` ja desimaalipilkku, TSV): kerro, niin tehdään niistä uusi koe
  (suunnitelman luku 4.2, V2–V4).
- Kumpikaan ei aukea mutta leikepöydältä liittäminen toimii: painike muutetaan kopiointiin tai tiedostomuoto vaihdetaan.
- Tulos kirjataan tähän kansioon tiedostoon `tulos.md` (koordinaattori), ja suunnitelman luku 3 päivitetään siitä.
