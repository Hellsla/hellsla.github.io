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

Kumpikin on korjattu tässä haarassa. Korjatut sivut pitää vielä katselmoida uudelleen; siihen asti niiden raportit ovat FAIL ja vanhentuneita.
Kuvat ennen ja jälkeen: `kuvat/fy9-sahkokentta-s3-ennen-jalkeen-360.png` ja `-1280.png`.

## Pienet huomiot, NYT ja UUSI (ei tehty, odottavat hyväksyntää)
Kohdat 1–12 on tarkistettu lähteestä.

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

Katselmoijan kuvahuomiot, joita en ole itse tarkistanut kuvasta:
- 13. magnetismi-valo, rajakulmakuva: merkintä "α1 > αr" on eri puolella rajapintaa kuin sen kulmakaari.
- 14. tasavirta s8, kytkentäkaavio: liitospiste myös kahdessa pelkässä kulmassa.
- 15. harjoituskoe s11 b: katkoviivat kulkevat akselilukujen 10 ja 30 yli.
- 16. koe s2, kuvaaja: suora on yhtenäinen myös mitatun alueen ulkopuolella (0–0,2 m), ja pistemerkinnät ovat puhelimella pieniä.
- 17. harjoituskoe s8 a: tehtävä pyytää voimakuviota, mallivastauksessa sitä ei ole (uusi kuva, vaatii opettajan).

Jätetty pois: jaetut asiat (`mathlayout.py`:n rivitys ennen kymmenpotenssia, itsearvion väriruutujen tekstit, kortin "Lähtötasotesti"-otsikko
`lang/fi.json`:ssa, opettajan sivun osioiden nimet, jotka ovat samat 15 jaksossa) ja makuasiat (käskymuoto Periaate-kohdassa, pisteytysrivien
persoona, tunnistuskaavion väripaletti).
