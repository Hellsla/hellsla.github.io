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
| massaprosentti | ei tunnusta, vaan sanat: massaprosentti(NaCl) = *m*(NaCl) / *m*(liuos) · 100 % (B 1168) | % | liuenneen massa / koko liuoksen (seoksen) massa (T r. 272–273) |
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
- Seuraavat neljä sääntöä koskevat vain kemiaa, eivät fysiikan sivuja (opettaja 2026-12-29, B 1164).
- **Moolimassan lasku on aina oma kaavansa, ei lause** (opettaja 2026-12-29: "Ennemmin kaavana latex ja kertoimet mukaan moolimassan kaavaan"). Näkyvissä ovat vaiheet: kaava kertoimineen, sijoitus kertoimineen ja yksiköineen, tulos. Koskee teoriaa, esimerkkejä, palautteita ja ratkaisuja. Myös pieni kerroin ja sulkujen kerroin kirjoitetaan: `M(\ce{O2}) &= 2 \cdot M(\ce{O}) \\ &= 2 \cdot 16{,}00\,\text{g/mol} \\ &= 32{,}00\,\text{g/mol}`. Pitkä sijoitus jaetaan riveille niin, että se mahtuu 360 px:n leveyteen.
- **Aineen kemiallinen kaava sulkeisiin aina** (opettaja 2026-12-29: "Sulkeisiin aineen kemiallinen kaava aina"): `M(\ce{H2O}) = 2 \cdot M(\ce{H}) + M(\ce{O})`, ei pelkkä `M = …`. Sama merkintä suureille *n*, *m* ja *N*, kun ne kuuluvat nimetylle aineelle: `n(\ce{H2O}) = \dfrac{m(\ce{H2O})}{M(\ce{H2O})}`, `N(\ce{O})`, `m(\ce{Fe})`; ei alaindeksejä `n_v`, `M_\mathrm{Al}`, `N_\mathrm{O}`. Yleinen kaava `n = \dfrac{m}{M}` ilman ainetta jää ennalleen.
- **Sijoituksessa kaava näkyy ensin** (opettaja 2026-12-29: "Sijoituksen tekemisessä kaava näkyviin"): sijoitusrivi alkaa suureyhtälöllä, sitten luvut yksiköineen, sitten tulos: `M(\ce{H2O}) &= 2 \cdot M(\ce{H}) + M(\ce{O}) \\ &= 2 \cdot 1{,}008\,\text{g/mol} + 16{,}00\,\text{g/mol} \\ &= 18{,}016\,\text{g/mol}`. Näin myös silloin, kun kaava on jo edellisessä vaiheessa ("Kaava").
- **Moolimassaa ei pyöristetä koskaan** (opettaja 2026-12-29: "moolimassaa ei pyöristetä koskaan, taulukkokirja tarkkuus"; ratkaisee aiemman AVOIN-kohdan). Alkuaineiden moolimassat otetaan taulukkokirjan tarkkuudella, ja summa kirjoitetaan sellaisenaan: `M(\ce{C12H22O11}) = 342{,}296\,\text{g/mol}`, ei `342{,}30` eikä `\approx`. Koskee tekstiä, ratkaisuja, palautteita, kuvia ja simulaation lukemia. Vain lopputulos (*n*, *m*, *N*) pyöristetään lähtöarvojen mukaan. Mittauksesta tai kuvaajasta **määritetty** moolimassa on tulos, ja se pyöristetään mittausarvojen mukaan.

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
- Kotitutkimuksessa ei kuumennusta eikä kemikaalien sekoittamista, mitään ei maisteta. KE1:ssä hyväksytyt kotitutkimukset (B 1168): luku 1 suljettujen pakkausten etikettien lukeminen, luku 5 hanaveden ja tislatun veden haihdutusjälki, luku 6 vesiliukoinen tussi ja vesi, luku 8 sokeriliuos ja talousvaaka. Muu kotitutkimus kysytään opettajalta, ja jokainen valmis ohje näytetään opettajalle ennen julkaisua.

## 8. Ladonta: mitä nykyinen järjestelmä osaa (tarkistettu 2026-12-28)

| Asia | Nyt |
|---|---|
| KaTeX 0.16.11 (`templates/vendor/katex/`) | Ydin, auto-render ja mhchem (`contrib/mhchem.min.js`, vain kemian sivuilla; lisätty vaiheessa 3): `\ce{…}` ja `\pu{…}` toimivat |
| Kaavat ilman mhchemiä | Onnistuvat: `\mathrm{H_2O(l)}`, `\mathrm{SO_4^{2-}}`, `{}^{14}_{6}\mathrm{C}`, `\rightarrow`, `\rightleftharpoons` |
| `scripts/mathlayout.py` | Jakaa ketjut vain merkkien = ≈ < > ≤ ≥ ≠ kohdalta. **Reaktioyhtälöä ei rivitetä nuolen kohdalta**: pitkä yhtälö voi vuotaa 360 px:n näytöllä (`check_layout.py` huomaa sen) |
| `templates/virhe.js` (vastausyksiköt) | Tuntee mol, g, l ja etuliitteet, joten g/mol ja mol/l luetaan. |
| `scripts/check_latex.py` | Kemian kansioissa (`KE…`) myös mhchem |
| Ääneenluku (`templates/readaloud.js`) | Ei kemian ääntämistä: kaava voi kuulua kirjaimina. Ei testattu |
| Rakennekaavat | Ei tukea; tehdään SVG-kuvina (KE3 ja myöhemmin) |

**Tehty (vaihe 3):** kaavat ja reaktioyhtälöt kirjoitetaan alusta asti `\ce{…}`-muodossa. Nuolen kohdalta rivitys ja ääneenluku ratkaistaan ennen KE4:ää.
