# FY9: täydet visual-katselmoinnit (kuusi jaksoa, suomi)

Pohja 6415fca81a (#1999). Kuusi suomenkielistä sivua katselmoitiin kokonaan ruutukaappauksineen: sähkökenttä, tasavirta, magnetismi ja valo,
moderni fysiikka, harjoituskoe ja koe.

## Rajaus
- **Vain suomi.** Englannin ja selkosuomen sivuilla on voimassa muutoksia koskevat (delta) raportit. Kuvat ja rakenne ovat kielissä samat;
  käännösten omia rivityksiä ei ole katsottu täydessä katselmoinnissa. Koordinaattorin päätös 23.12.2026.
- Katselmoijat katsoivat kaikki kuvat ja kaaviot, mutta avatuista ratkaisuista kuvina vain otoksen. Kunkin raportin Checked-kohta luettelee,
  mitä jäi avaamatta. Moderni-raportissa myös osa vihjeistä ja pisteytysriveistä jäi lukematta sanasta sanaan.

## Tulos
| Jakso | Tulos | Estävä löydös |
|---|---|---|
| magnetismi ja valo, moderni fysiikka, harjoituskoe, koe | PASS | – |
| sähkökenttä | FAIL | kuvaaja s3 b: laput peittivät mittauspisteen, katkoviivan ja osan suorasta |
| tasavirta | FAIL | energian tunnus E, vaikka teoria sanoo W |

Taulukko kertoo tuloksen ennen korjauksia. Kumpikin on korjattu tässä haarassa, ja muutokset on katselmoitu deltoina kaikissa rooleissa ja kielissä
(54 raporttia, kaikki PASS). Tasavirran kaksi viimeistä kohtaa (poistumislippu, s6 d:n pisteytys) löytyivät vasta deltakatselmoinnissa.
Kuvat ennen ja jälkeen: `kuvat/fy9-sahkokentta-s3-ennen-jalkeen-360.png` ja `-1280.png`.

## Pienet huomiot, NYT ja UUSI
Kohdat 2–12 on tehty tässä haarassa, käännöksiin siellä, missä sama virhe oli. **Kohtaa 1 ei ole tehty:** d sin α = nλ on MAFY-taulukkojen
muoto, ja `docs/fy9/kaavanimet.tsv`:n mukaan FY9:n kaavat ovat MAFY-muodossa (opettaja 12.11.2026). FY7:n luku 13 käyttää omia merkintöjään
θ ja k, mikä on kirjattu `docs/fy7/kaavanimet.tsv`:hen. Sivu myös kertoo erosta itse ("tehtävissä ja YO-vastauksissa kertaluku k"). Muutos
vaatii opettajan päätöksen, ja se koskisi myös kaavasivua ja pankin kahta tehtävää.

| # | Kohta | NYT | UUSI |
|---|---|---|---|
| 1 | magnetismi-valo, hilayhtälö: `unit.md` 695 ja 698 sekä tunnistuskaavio (`figures.py` 220) | d sin α = nλ | d sin θ = kλ, kuten saman sivun ennusteissa ja tehtävissä ja FY7:n luvussa 13 (kuvamuutos) |
| 2 | magnetismi-valo s15 a, tehtävänanto | muuntaja oletetaan ihanteelliseksi | muuntaja oletetaan ideaaliseksi (muualla aina "ideaalinen") |
| 3 | magnetismi-valo s15 a, vihje | Muuntajan jännitteet ovat kuin kierrosluvut: | Muuntajan jännitteiden suhde on sama kuin käämien kierroslukujen suhde: |
| 4 | moderni s8 b, Periaate (537) | joten malli voidaan käyttää suoraan | joten mallia voidaan käyttää suoraan |
| 5 | moderni s8 b, Järkevyys (549) | kohdissa 15 cm (…) ja 20 cm (…) välissä | kohtien 15 cm (…) ja 20 cm (…) välissä |
| 6 | moderni s8 (595, 603) | μ = 4 / 10 cm; μ = ln 8 / 15 cm | samat murtoviivalla, jotta logaritmi ei näytä koskevan osamäärää 8/15 |
| 7 | moderni s2 c, Järkevyys (94) | Laskettu laboratorioarvo 13,6 eV(1/4 − 1/16) antaa 486,3 nm | Energiaerosta 13,6 eV(1/4 − 1/16) laskettu aallonpituus on 486,3 nm |
| 8 | sähkökenttä s4 b | Arvioi, enintään kuinka pitkän ilmavälin yli läpilyönti tapahtuu varmasti. | Arvioi, kuinka pitkä ilmaväli voi enintään olla, jotta läpilyönti tapahtuu varmasti. |
| 9 | sähkökenttä, `teacher.md` 6 | Näytä kuvasta *levyt*, että …; Palaa Pohdintaan kuvan *kipina* avulla. | Näytä levyjen kuvasta, että …; Palaa Pohdintaan kipinäkuvan avulla. |
| 10 | tasavirta, yleisiä virheitä (53, 553) | "jakautuu", "käyrä kaartuu" | ”jakautuu”, ”käyrä kaartuu” |
| 11 | harjoituskoe, `unit.md` 310–319 | pisteen lyhenne p rivittyy erilleen luvusta | p samaan kaavaan luvun kanssa, esim. `$4 \cdot 15\,\text{p}$` |
| 12 | koe s4 b, vihje 2 | energia on Q = cmΔT ja c = 4190 … | energia on Q = cmΔT. Veden ominaislämpökapasiteetti on c = 4190 … |

Kuvahuomiot, jotka tarkistin kuvasta (`kuvat/fy9-kohdat-13-15-ennen-jalkeen-1280.png`):
- 13. magnetismi-valo, rajakulmakuva: **korjattu.** Merkintä "α1 > αr" on nyt kulmakaarensa vieressä aineessa n1.
- 14. tasavirta s8, kytkentäkaavio: ei tehty. Kuva on FY6:n luvun 4 kuva (`fy6-4/siirto-mixed`), ja piste kulmassa on tyyliseikka, ei kytkentävirhe.
- 15. harjoituskoe s11 b: **korjattu.** Katkoviivat eivät enää kulje akselilukujen 10 ja 30 yli.
- 16. koe s2, kuvaaja: ei tehty. Suoran jatkaminen akselille ja merkintöjen koko eivät ole virheitä.
- 17. harjoituskoe s8 a: tehtävä pyytää voimakuviota, mallivastauksessa sitä ei ole. Uusi kuva: opettajan listalle.

Lisäksi: sähkökenttä s3 c "noin 354 pF·mm" → "noin 353,7 pF·mm" (sovitus laskettu: 353,73) ja en, tasavirran kaavion tekstivastine
"the source voltage E" → "the emf E".

Jätetty pois: jaetut asiat (`mathlayout.py`:n rivitys ennen kymmenpotenssia, itsearvion väriruutujen tekstit, kortin "Lähtötasotesti"-otsikko
`lang/fi.json`:ssa, opettajan sivun osioiden nimet, jotka ovat samat 15 jaksossa) ja makuasiat (käskymuoto Periaate-kohdassa, pisteytysrivien
persoona, tunnistuskaavion väripaletti).

## Hyväksynnät (`docs/hyvaksynnat.md`)
- B 943: tasavirran E → W, s3 c:n 353,7 pF·mm ja en "the emf E".
- B 955: tasavirran E → W myös poistumislipussa ja s6 d:n pisteytyksessä.
- B 946: kohdat 2–12.
- B 949: kuvat 13 (`fy9-magnetismi-valo/rajakulma`) ja 15 (`fy9-harjoituskoe-s11-graph`), kirjattu `docs/teacher-figures.tsv`:hen.
- B 945 jää käyttämättä: sähkökentän s3 b:n kuva otetaan #2009:stä (B 881, kohta 9.11), kun haara yhdistetään mainiin.
- B 965: harjoituskokeen kuvaajat s8 (nykyisellään), s9 ja s10 (uusina), katso `FY9-HARJOITUSKOE-S9-S10.md`; kirjattu `docs/teacher-figures.tsv`:hen.
