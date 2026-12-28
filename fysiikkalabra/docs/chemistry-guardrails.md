# Kemian sisältö- ja merkintäohje (chemistry guardrails)

Jokainen kemian kirjoittaja ja `chemistry-reviewer` käyttää tätä. Fysiikan vastine on `docs/physics-guardrails.md`; merkitsevät numerot, LaTeX,
desimaalipilkku ja mallien ehtojen sanominen ovat samat kuin `CLAUDE.md`:ssä. Turvallisuus- tai sisältöväite kirjoitetaan samoin sanoin joka paikassa
(teoria, tiivistelmä, vaihtoehdot ja palaute, ratkaisut, kuvatekstit, simulaatio).

## Lähdemerkinnät

| Merkki | Lähde |
|---|---|
| T r. N | OPH:n ja MAOL:n tukimateriaali, rivi N (`docs/lops2019/kemia/oph-kemian-tukimateriaali-lops2019.txt`) |
| YTL | Kemian hyvän vastauksen piirteiden yleisohje, [kevät 2026](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-03-20_KE_fi/grading-instructions.html) (luettu 2026-12-28) |
| SI, IUPAC, CLP | BIPM:n SI-esite (9. p.), IUPAC Green Book ja Red Book, asetus (EY) N:o 1272/2008. **Asiakirjoja ei ole avattu tätä ohjetta kirjoitettaessa**; kohta on vakiintunutta tietoa, ja asiantuntija tarkistaa sen tarvittaessa |
| K | Kemian perustieto ilman nimettyä asiakirjaa |
| Talo | Repon oma sääntö |
| **AVOIN** | Ei varmistettu tai vaatii opettajan päätöksen. Ei arvata: kirjoittaja kysyy |

## Löydösten luokat
**A** virhe (väärä väite, kaava, yhtälö, luku tai syy). **B** väite pätee vain ehdolla, jota teksti ei sano. **C** tasoon sopiva yksinkertaistus, joka
ei jätä väärää kuvaa; se pidetään. (Talo, sama kuin fysiikassa.)

## 1. Kaavat ja reaktioyhtälöt
- Alkuaineen merkit ja kaavat pystyyn (ei kursiivia); suureet (*n*, *m*, *M*) kursiivilla. (IUPAC)
- Alaindeksi on atomien lukumäärä kaavassa, kerroin kaavan edessä kertoo kaavayksiköiden määrän. Tasapainottaessa muutetaan vain kertoimia. (K)
- Atomit ja kokonaisvaraus säilyvät. (K)
- Epäorgaaniset reaktioyhtälöt: pienimmät kokonaislukukertoimet, olomuodot (s), (l), (g), (aq) ja ei hapetuslukuja. (YTL)
- Orgaaniset reaktioyhtälöt: rakennekaavat; olomuotoja ei tarvitse merkitä. Rakennekaavojen eri esitystavat kelpaavat. (YTL)
- Reaktionuoli →, tasapaino ⇌. ↔ ei ole reaktionuoli (se merkitsee resonanssia). (IUPAC)
- Vesiliuoksessa (aq) tarkoittaa veteen liuennutta; puhdas vesi on (l), ei (aq). (K)
- Reaktion olosuhteet ja katalyytti nuolen päälle tai alle, eivät lähtöaineeksi. (K)
- KE1–KE3:ssa reaktioyhtälöä ei vaadita ainemäärälaskuihin; stoikiometria on KE4:ssä. (T r. 620–621, r. 270–271; `docs/KEMIA_PLAN.md`)
- Ennen KE5:tä päätetään poikkeus kokonaislukukertoimiin: muodostumisentalpian yhtälöissä tarvitaan murtolukuja (½ O₂). (K)

## 2. Ionit ja ioniyhdisteet
- Varaus yläindeksiin, luku ennen merkkiä: Na⁺, Ca²⁺, SO₄²⁻. (IUPAC)
- Ioniyhdisteen kaava (NaCl, CaCl₂) on suhdekaava: hilassa ei ole NaCl-molekyylejä. Sanotaan *kaavayksikkö*, ei *molekyyli*. (K)
- Atomien määrä sulkujen kanssa: Ca(OH)₂ sisältää 2 O- ja 2 H-atomia. Kidevesi: CuSO₄ · 5 H₂O; kidevesi kuuluu moolimassaan. (K)
- Liuenneen ioniyhdisteen ionien ainemäärät seuraavat kaavasta: 1 mol CaCl₂:a sisältää 1 mol Ca²⁺- ja 2 mol Cl⁻-ioneja. (K)

## 3. Suureet ja yksiköt

| Suure | Tunnus | Yksikkö | Huomio |
|---|---|---|---|
| ainemäärä | *n* | mol | ei "moolimäärä" (K) |
| lukumäärä (hiukkaset) | *N* | 1 | sano aina, mitä hiukkasia: atomit, molekyylit, ionit, kaavayksiköt (SI) |
| Avogadron vakio | *N*_A | 1/mol | 6,02214076 · 10²³ 1/mol, tarkka (SI); laskuissa 6,022 · 10²³ 1/mol |
| massa | *m* | g, kg | ei "paino" (Talo) |
| moolimassa | *M* | g/mol | ei "moolipaino" eikä "molekyylipaino" (K) |
| konsentraatio | *c* | mol/l (= mol/dm³) | liuoksen, ei liuottimen tilavuutta kohti; yksikköä "M" ei käytetä (K). YTL:n arvostelutekstit käyttävät pääosin muotoa mol/l |
| tilavuus | *V* | l, dm³, ml | **AVOIN:** l vai L; ehdotus pieni l kuten fysiikassa |
| massaprosentti | **AVOIN** tunnus | % | liuenneen massa / koko liuoksen (seoksen) massa (T r. 272–273) |
| moolitilavuus | *V*_m | dm³/mol tai l/mol | aina olosuhde; ideaalikaasun arvo NTP:ssä (273,15 K, 101,325 kPa) on 22,41 dm³/mol. KE4 (NTP T r. 723–724, *n* = *V*/*V*_m T r. 624–626). IUPAC:n STP (100 kPa) on eri olosuhde (IUPAC) |

- Perusyhtälöt: $n = \dfrac{N}{N_\mathrm{A}}$, $n = \dfrac{m}{M}$, $c = \dfrac{n}{V}$; kaasulle $n = V/V_\mathrm{m}$. (K, SI)
- Atomimassa (yksikkö u) on yhden atomin massa; suhteellinen atomimassa on paljas luku; moolimassa (g/mol) on yhden moolin massa. Lukuarvot ovat (lähes) samat, suureet eivät. (IUPAC)
- Jaksollisen järjestelmän atomimassa on alkuaineen isotooppien painotettu keskiarvo, ei yleensä minkään yksittäisen atomin massa; jos alkuaineella on luonnossa vain yksi isotooppi (Al, Na, F), se on sen atomin massa. (K)
- Alkuaineen kohdalla sanotaan, tarkoitetaanko atomeja vai molekyylejä: *M*(O) = 16,00 g/mol, *M*(O₂) = 32,00 g/mol. (K)

## 4. Luvut ja merkitsevät numerot
- Säännöt kuten `CLAUDE.md`:ssä (P7): kokonaisluvun loppunollat yleensä eivät merkitse, desimaaliluvun merkitsevät. (Talo)
- Lopputulos lähtöarvojen tarkkuudella, yksikön kanssa; välituloksia ei pyöristetä. (YTL; Talo)
- Kaavan alaindeksit, kertoimet ja yksitellen lasketut lukumäärät ovat tarkkoja eivätkä rajoita tarkkuutta; mitattu tai laskettu *N* (esim. 8,36 · 10²⁴) noudattaa lähtöarvojen tarkkuutta. (K)
- Atomimassat ja vakiot MAOL:n taulukoista (Talo: "MAOL, jos siellä on arvo"). **AVOIN:** MAOL:n kemian taulukkoa ei ole repossa. YTL:n arvostelutekstissä näkyvät 1,008 · 12,01 · 14,01 · 16,00 g/mol; muut arvot vahvistetaan taulukosta ennen julkaisua.
- **AVOIN:** yhteen- ja vähennyslaskun pyöristys (desimaalien mukaan) moolimassasummissa: ehdotus on laskea moolimassa vähintään yhtä tarkkana kuin muut lähtöarvot, mieluiten taulukon tarkkuudella, eikä pyöristää sitä kesken laskun.

## 5. Nimistö
- Alkuaineiden ja yhdisteiden nimet pienellä alkukirjaimella, merkit isolla (natrium, Na). (K)
- Ioniyhdiste: kationi + anioni yhteen (natriumkloridi, kalsiumhydroksidi). Vaihtelevan varauksen metalli: hapetusluku roomalaisin numeroin sulkeissa heti nimeen, rauta(III)oksidi. (IUPAC Red Book)
- **AVOIN:** yhdyssanojen ja sulkeiden suomalainen oikeinkirjoitus Kielitoimiston ohjeesta (ei löydetty haulla 2026-12-28).
- Molekyyliyhdisteet: lukumääräetuliitteet (hiilidioksidi, dityppitetraoksidi). (IUPAC)
- Vakiintuneet nimet kelpaavat (vesi, ammoniakki). Orgaaninen nimistö täsmennetään ennen KE3:a. (K; T r. 449)
- Uudet termit lisätään sanastoon (**AVOIN:** kemian sanaston paikka: oma tiedosto vai `glossary.json`).

## 6. Yleiset virhekäsitykset (tarkista, ettei teksti vahvista niitä) (K)
- "Mooli on molekyyli" tai "mooli on massa". Mooli on ainemäärän yksikkö: 1 mol sisältää 6,022 · 10²³ hiukkasta.
- "Sama massa, sama määrä hiukkasia."
- Alaindeksi ja kerroin sekaisin; O₂:n ja O:n moolimassa sekaisin.
- "Ioniyhdisteessä on molekyylejä."
- "Atomit muuttuvat liuetessaan, sulaessaan tai reaktiossa toisiksi alkuaineiksi"; "massa häviää, kun muodostuu kaasua".
- "Vahva happo = väkevä happo" (KE6); "sidoksen katkeaminen vapauttaa energiaa" (KE5); "olomuodon muutos katkaisee molekyylin sisäiset sidokset" (KE2).
- "Liuoksen tilavuus = veden tilavuus."

## 7. Turvallisuusohjeiden kirjoittaminen
- **Turvallisuusohjetta ei julkaista ilman opettajan lupaa** (B 1127, `docs/KEMIA_PLAN.md`). (Talo)
- Vaaratiedot kyseisen tuotteen käyttöturvallisuustiedotteesta, ei muistista; huomiosanat ovat *Vaara* ja *Varoitus*, varoitusmerkit CLP:n mukaiset. (CLP)
- Ohje sanoo: aine ja pitoisuus, vaara ja suojaus (T r. 164–174), vähintään suojalasit labratyössä, toiminta vahingossa (Talo) ja jätteen käsittely (`docs/KEMIA_PLAN.md`).
- Opiskelija harjoittelee luotettavaa tietoa: LD50- ja ADI-arvot, varoitusmerkinnät, pitoisuus, annostus. (T r. 164–174)
- Yksinkertaistettua mallia ei esitetä täydellisenä turvallisuusneuvona. (Talo)
- Ehdotus (**AVOIN**, opettaja): kotitutkimuksessa vain elintarvikkeita ja talousvaakaa, ei kuumennusta eikä kemikaalien sekoittamista, mitään ei maisteta.

## 8. Ladonta: mitä nykyinen järjestelmä osaa (tarkistettu 2026-12-28)

| Asia | Nyt |
|---|---|
| KaTeX 0.16.11 (`templates/vendor/katex/`) | Ydin ja auto-render; **mhchem puuttuu**: `\ce{…}` ja `\pu{…}` antavat virheen |
| Kaavat ilman mhchemiä | Onnistuvat: `\mathrm{H_2O(l)}`, `\mathrm{SO_4^{2-}}`, `{}^{14}_{6}\mathrm{C}`, `\rightarrow`, `\rightleftharpoons` |
| `scripts/mathlayout.py` | Jakaa ketjut vain merkkien = ≈ < > ≤ ≥ ≠ kohdalta. **Reaktioyhtälöä ei rivitetä nuolen kohdalta**: pitkä yhtälö voi vuotaa 360 px:n näytöllä (`check_layout.py` huomaa sen) |
| `templates/virhe.js` (vastausyksiköt) | Tuntee mol, g, l ja etuliitteet, joten g/mol ja mol/l luetaan. |
| `scripts/check_latex.py` | Käyttää pelkkää KaTeX-ydintä |
| Ääneenluku (`templates/readaloud.js`) | Ei kemian ääntämistä: kaava voi kuulua kirjaimina. Ei testattu |
| Rakennekaavat | Ei tukea; tehdään SVG-kuvina (KE3 ja myöhemmin) |

**Ehdotus, pienin muutos (ei toteutettu):**
1. Ke1-7 ei tarvitse mitään muutosta, jos kaavat kirjoitetaan `\mathrm{…}`-muodossa.
2. Vaiheen 3 jaetussa PR:ssä lisätään yksi tiedosto `templates/vendor/katex/contrib/mhchem.min.js` (noin 34 kB, samasta KaTeX-versiosta). Se ladataan `katex.min.js`:n jälkeen
   kemian sivuilla (`templates/lesson.html`, `scripts/build.py`:n oma KaTeX-lataus, tarvittaessa haku ja kortit) ja otetaan käyttöön `check_latex.py`:ssä. Silloin kaavat
   kirjoitetaan alusta asti `\ce{…}`-muodossa eikä niitä tarvitse myöhemmin muuntaa. Suositus: tehdään ennen ke1-7:n kirjoittamista.
3. Nuolen kohdalta rivitys ja ääneenluku ratkaistaan ennen KE4:ää.
