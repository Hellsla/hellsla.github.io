# Kuvavaihtoehdot, FY1-pilotti: tarkka lista (työjono 61.1)

Perusta: `2026-12-06-kuvavaihtoehdot-suunnitelma.md` ja opettajan päätökset B 288 (pilotti FY1; luvun monivalinnat ja
tehtäväpankki; puhelimella nykyinen asettelu; perustelulliset ja samaa kuvaa vastaavat vaihtoehdot jäävät tekstiksi;
vanhat 22 tehtävää ennallaan; FY9 ja kokeet myöhemmin).

Luettu: FY1:n kaikki monivalinnat, yhteensä 94: 67 luvun `inquiry.json`-tehtävää (fy1-1…fy1-8; `kertaus`, `ennuste`,
`tutki`, `sovella`, `tarkista`) ja 27 tehtäväpankin monivalintaa. Jokaiselta kysyttiin suunnitelman kolme ehtoa: (1)
vaihtoehdot eroavat piirrettävällä asialla, (2) jokainen vaihtoehto saa eri kuvan, (3) kuva ei kerro oikeaa vastausta.
Lisäksi: vaihtoehdon teksti ja järjestys eivät muutu, `reveal`, `justify` ja palautteet ennallaan.

## Valitut: 6 tehtävää, 22 uutta kuvaa

| # | Tehtävä | Vaihe / tyyppi | Vaihtoehdot ja kuvat | Miksi sopii |
|---|---|---|---|---|
| 1 | fy1-4 `ennuste-1` (Mikä viiva kuvaa kärryä) | Ennusta | murtoviiva · origon kautta kulkeva suora pisteiden keskellä · suora origon ja 1. pisteen kautta; `opt-poly`, `opt-fit`, `opt-first` | vaihtoehdot ovat kolme eri viivaa samoilla kuudella pisteellä; kuvat eroavat vain viivan osalta |
| 2 | fy1-5 `ennuste-1` (kuvaajan muoto) | Ennusta | suora, jonka alku on origon yläpuolella · täsmälleen origon kautta · lähellä suoraa mutta ei sillä; `opt-offset`, `opt-origin`, `opt-scatter` | kolme erilaista pistejoukkoa samoilla akseleilla; vaaka-akselin ajat 0, 2, 4, 6 s ovat simulaation omat |
| 3 | fy1-6 `check-1` ((t, v)-kuvaaja putoavalle) | Testaa ja arvioi | nouseva suora origosta · vaakasuora · jyrkkenevä käyrä · laskeva suora; `opt-rising`, `opt-flat`, `opt-curve`, `opt-falling` | neljä eri kuvaajan muotoa samoilla akseleilla, ei kulmakertoimen arvoa kuvassa |
| 4 | fy1-7 `ennuste-2` (kaksi ainetta samassa koordinaatistossa) | Ennusta | yksi yhteinen suora · kaksi suoraa origosta, rauta jyrkempi · kaksi suoraa origon yläpuolelta · rauta loivempi; `opt-same`, `opt-steeper`, `opt-offset`, `opt-shallower` | neljä eri suoraparia; alumiini yhtenäisellä, rauta katkoviivalla ja kummallakin nimiö, joten väri ei ole ainoa tunnus |
| 5 | fy1-4-L1-06 (tehtäväpankki) | Taso 1 | suora keskeltä · suora kolmen pisteen kautta · suora ensimmäisen ja viimeisen kautta · murtoviiva; `pick-centre`, `pick-most`, `pick-ends`, `pick-polyline` | neljä eri viivaa samoilla kuudella hajapisteellä |
| 6 | fy1-6-L1-06 (tehtäväpankki, ydintehtävä) | Taso 1 | vasara ja höyhen Kuussa: höyhen ensin maassa · vasara ensin · yhtä aikaa · kumpikaan ei putoa; `opt-feather-first`, `opt-hammer-first`, `opt-together`, `opt-stay` | tilanne: sama maa ja sama katkoviivalla merkitty lähtökorkeus, vain kappaleiden paikka eroaa |

Kuvat ovat `lessons/FY1/fy1-<n>/figures.py`:ssä (`_line_option`, `_opt_st`, `_opt_vt`, `_opt_mv`, `_drop_option`;
fy5-3:n `_option`-mallin mukaan); jokaiselle on rivi `REUSE`-sanakirjassa ("safe: one option …, no verdict").
Kuvatekstit ovat kolmella kielellä (`figures.json`: en ja fi-easy). Uusia käyttöliittymätekstejä ei ole.
`figcat.py find` ei löytänyt yhtään uudelleenkäytettävää ("safe") kuvaa näihin: FY1:n olemassa olevat kuvaajat ovat
"reveals" (`fy1-5/graph`, `fy1-6/vt-graph`, `fy1-7/graph`, `fy1-4/scatter`) tai koko aineiston kuvia.

### Tarkistus: paljastuuko oikea vaihtoehto?

- Kuvissa ei ole oikeaa vastausta merkitsevää nimikettä, väriä, tarkempaa piirtotapaa eikä lisämerkintää; kaikilla
  saman tehtävän vaihtoehdoilla on sama pohja, sama mittakaava ja sama viivapaksuus. Kuvatekstit kertovat vain, mitä
  on piirretty.
- Tehtävien 1 ja 5 (suoran sovitus) kuvat näyttävät pisteet ja viivan. Sovitus *on* tehtävän asia, ja sama aineisto
  on jo tehtävänannossa; kuva ei kerro mitään sellaista, mitä tekstistä ei voisi päätellä. Lisäksi `reveal` pitää
  Ennusta-tehtävän palautteen kiinni, kunnes opiskelija on tehnyt kokeen. Katselmoijat arvioivat tämän erikseen.
- Tehtävissä 2, 3, 4 ja 6 kuva ei sisällä lukuarvoja eikä kulmakertoimia, joten vastaus on pääteltävä fysiikasta.

## Hylätyt (mitä ei tehty ja miksi)

| Ryhmä | Tehtävät | Syy |
|---|---|---|
| Lukuarvot, laskennallinen | fy1-1 `kertaus`, `pred-1`, `pred-2`, `check-1`, `check-c2`, L1-11; fy1-2 `kertaus`, `ennuste-2`, `merkitsevat`, `tarkistus-1`, `check-c2`, L2-09; fy1-3 L1-10; fy1-5 `ennuste-2`, L2-09; fy1-6 `pr-matka`, `pred-1`, L1-10, L2-08; fy1-7 `kertaus`, `ennuste-1`, L1-10; fy1-8 `kertaus` | vaihtoehdot ovat lukuja tai suuruusluokkia |
| Syyn, väitteen tai virheen valinta | `question`-kohdat (taulukon tulkinta), `virhe`, `sovella`, `tarkista`-väitteet, esim. fy1-2 ennuste-1, fy1-3 `pred-1`, `pred-2`, `check-1`, fy1-5 `tarkistus-1`, `check-c2`, fy1-6 `check-c2`, fy1-7 `check-c2`, fy1-8 koko luku | vaihtoehdot eroavat selityksellä, ei piirrettävällä asialla |
| Annetun aineiston lukeminen | fy1-4 `/activities[7]` (sopiiko suora), fy1-5 `/activities[8]`, fy1-7 `/activities[4]`, `[6]`, fy1-3 `[5]`, `[8]` | kuva olisi taulukko tai annettu kuvaaja; tehtävä pitää tekstinä |
| Perustelulliset ja samaa kuvaa vastaavat (B 288) | fy1-4 `ennuste-2` (mihin suora osuu pystyakselilla; "koska …" ja sovitettu suora näkyisi parhaana), fy1-4 `check-c2` (sama asia kuin L1-06, jo valittu), fy1-7-L1-07 (öljy ja vesi: vaihtoehdot 2 ja 4 saisivat saman kuvan), fy1-7-L1-06 (tiheys, ei piirrettävää) | tekstiksi |
| Määritelmä, yksikkö, menetelmä | fy1-1 L1-06, fy1-2 L1-06, L1-08, L1-09, fy1-3 L1-06, fy1-4 L1-07 (kulmakertoimen yksikkö), L2-08, fy1-5 L1-06, fy1-6 L1-07, fy1-8 L1-06…L2-06 | ei piirrettävää tai tekstimuotoinen laskurivi |
| Jo kuvina (ennallaan, B 288) | fy1-1-L1-09, fy1-5-L2-08 | vanhat tehtävät, ei muuteta |

Mitta-arvio: suunnitelman arvio FY1:lle oli 6–9 tehtävää; valitut 6 ovat arvion alarajalla, koska FY1:n monivalinnat ovat
enimmäkseen laskennallisia tai tulkinta-/selitystehtäviä. Yhtään tehtävää ei otettu mukaan ilman kolmea ehtoa.
