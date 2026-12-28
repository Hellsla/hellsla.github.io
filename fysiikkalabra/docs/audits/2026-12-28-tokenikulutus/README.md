# Tokenikulutuksen arvio 2026-12-28 (työjono 123)

Opettaja kysyi 2026-12-28, kuluuko Ruukkilabran kehitykseen suhteettoman paljon tokeneita. Tämä on vastauksen
lähdeaineisto. Mitään sivua tai skriptiä ei muutettu.

## Tulos lyhyesti
- Sisältötyö itse ei ole suhteettoman kallista: viikolla 22.–28.12. avattiin 500 pull requestia ja yhdistettiin 375,
  eli noin 15–25 $ listahinnoin yhdistettyä pull requestia kohti.
- Suhteetonta on kaksi asiaa: koordinaattorin kulutus ja muutamat pitkiksi venyneet työistunnot.
- Oma mittarimme (`review/usage.tsv`) laskee pääistunnot moneen kertaan ja näkee vain osan työstä.

Dollarit ovat järjestelmän oma listahinta-arvio ("An estimate, not a bill"). Tilauksessa ratkaisee käyttöraja, ei summa.

## Lähde 1: `review/usage.tsv` (25.10.–26.12., 114 lukua, 3 790 riviä)
| | Tokenit | Listahinta |
|---|---|---|
| Raakasumma | 18,6 mrd | 7 570 $ |
| Pääistuntorivit, tila `session` tai `since` (234 riviä) | 15,3 mrd | 5 700 $ |
| Samat oikaistuna: istunnon viimeinen kertymä (76 istuntoa) | 2,9 mrd | 1 133 $ |
| Koko loki oikaistuna | noin 6,1 mrd | noin 3 000 $ |

Oikaistusta summasta agentit ovat 1 510 $ (tarkastajat 1 299 $, kehittäjä 178 $, muut 33 $) ja pääistunnot 1 493 $.
Tokeneista 98 % on välimuistista luettua kontekstia.

**Vika.** Kun `usage.py collect <id>` ajetaan istunnossa, jossa ei ole "Run lesson <id>" -viestiä, orkestroijan riville
kirjataan koko pääistunto siihen asti (skripti sanoo tämän itse: "the orchestrator row holds the whole main session").
Kun sama istunto käsittelee monta lukua ja komento ajetaan luku kerrallaan, jokainen luku saa koko kertymän:
- FY7-istunto 19.–20.12.: 16 riviä, 25 M → 219 M tokenia; summa riveistä moninkertainen todelliseen 219 M:ään nähden.
- Sonnet-istunto 26.12.: 17 lukua, jokaisella sama rivi 250,5 M tokenia ja 66,94 $.

Oikaisu on arvio: rivin `ref` on tiiviste istunnosta ja luvusta, joten istuntoa ei voi tunnistaa suoraan. Rivit
ketjutettiin mallin ja kurssin mukaan kasvavaksi sarjaksi (vuorot ja tokenit kasvavat, väli alle 72 h) ja ketjusta
otettiin viimeinen rivi. Pelkän mallin mukaan ketjutettuna tulos olisi 41 istuntoa ja 777 $.

Lisäksi `lesson.md`:n budjetti (varoitus 300 000, raja 450 000) lasketaan agenttien loppukontekstien summana. Se ei
mittaa kulutusta: käsitellyt tokenit ovat samoissa ajoissa moninkertaiset.

## Lähde 2: istuntojen oma laskuri (22.–28.12.)
Jokaisen pilvi-istunnon tiedoissa on kertymä (`get_session` → `external_metadata.usage`: `cache_read_tokens`,
`cache_write_tokens`, `input_tokens`, `output_tokens`, `cost_usd`). Se kattaa istunnon ja sen aliagentit.

**Koordinaattori** (Opus 5.6, luotu 22.12. klo 04.02 UTC, luettu 28.12. klo 17 UTC): välimuistiluku 2 772 M,
välimuistikirjoitus 59 M, syöte 4,4 M, tuloste 8,8 M, **1 078 $**. Konteksti 283 929 / 400 000. Malleittain:
Opus 5.6 828 $, Fable 5.2 167 $, Sonnet 5.6 75 $, Haiku 5.5 11 $. Edellinen koordinaattori (Sonnet 5.5, 17.–22.12.):
välimuistiluku 965 M, 133 $, konteksti lopussa 714 346.

**Työistunnot, otos 33** (käsin poimittu eri työtyypeistä, ei satunnainen; istuntoja listautui 22.12. klo 17 UTC
jälkeen yli 150):

| Istunto | Malli | Välimuistiluku (M) | $ |
|---|---|---|---|
| 122.2 Sanastopalkki FY2 | Sonnet 5.6 | 5 | 1,53 |
| 122.9 Sanastopalkki FY9 | Sonnet 5.6 | 9 | 2,30 |
| 122.5 Sanastopalkki FY5 | Sonnet 5.6 | 9 | 2,63 |
| 120.2 Kalvot FY14 | Sonnet 5.6 | 16 | 3,62 |
| Ruukkilab.fi huomion saaminen | Fable 5.2 | 5 | 5,52 |
| 119 Sanastopalkin pilotti | Sonnet 5.6 | 28 | 6,32 |
| 117.2 Vastauskenttien selaintesti | Sonnet 5.6 | 27 | 6,86 |
| 111.5 Simulaatiokirjasto (yhteiset) | Sonnet 5.6 | 29 | 6,89 |
| 114 Tyhjät välit | Sonnet 5.6 | 40 | 7,33 |
| 117.10 FY10 ja FY14 kuvat | Sonnet 5.6 | 35 | 7,73 |
| 111.3 Simulaatiot FY6: lukija | Opus 5.6 | 7 | 7,87 |
| 118.2 Kalvouudistus fy3-7 | Sonnet 5.6 | 60 | 12,67 |
| Etusivun ja valikon tilankäyttö | Fable 5.2 | 28 | 14,52 |
| 117.3 Korjaukset FY5–FY6 | Sonnet 5.6 | 46 | 15,63 |
| Ruukkilab-tiekartan seuraavat vaiheet | Fable 5.2 | 18 | 16,59 |
| FY2: hyväksytyt vihjeet ja rastit | Sonnet 5.6 | 42 | 17,00 |
| 105 Oppituntikalvojen viat | Sonnet 5.6 | 82 | 18,85 |
| 110.9 Korjauslista: yhteiset | Sonnet 5.6 | 85 | 22,62 |
| Kuvien fysiikka FY1–FY2 | Opus 5.6 | 27 | 23,50 |
| 103.5 FY5 rutiinit | Sonnet 5.6 | 75 | 23,51 |
| 117.1 Tarkistus FY7–FY8 | Opus 5.6 | 22 | 25,54 |
| 117.3 Korjaukset FY3–FY4 | Sonnet 5.6 | 102 | 30,13 |
| Loppuluku FY1 opiskelijan silmin | Opus 5.6 | 70 | 36,65 |
| 116.3 EN+FI-kalvot: laajennus | Sonnet 5.6 | 137 | 42,85 |
| Teoriakuvat FY6–FY8 | Sonnet 5.6 | 133 | 45,86 |
| Englannin loppuluku FY1–FY4 | Opus 5.6 | 95 | 63,28 |
| 110.1 Korjauslista FY1 | Sonnet 5.6 | 179 | 73,04 |
| Loppuluku FY9 osa 3 | Opus 5.6 | 155 | 84,64 |
| 110.7 Korjauslista FY7 | Sonnet 5.6 | 207 | 94,33 |
| Oppituntikalvot FY6 (87.20) | Sonnet 5.6 | 302 | 95,35 |
| 86.10 Virhevihjeet FY7 | Sonnet 5.6 | 527 | 167,74 |
| Kieliversioiden täsmäys FY3–FY4 | Sonnet 5.6 | 421 | 168,31 |
| 110.4 Korjauslista FY4 | Sonnet 5.6 | 431 | 186,55 |

Otoksen summa 1 338 $, keskiarvo 40,5 $, mediaani 18,85 $, välimuistilukua keskimäärin noin 105 M istuntoa kohti.
Viisi kalleinta istuntoa (94–187 $) ovat 53 % otoksen summasta. Ne elivät noin 1–2 vuorokautta, kontekstissa oli lopussa
145 000–310 000 tokenia, ja osa vaihtoi haaraa kesken (86.10 FY7: kolme haaraa).

**Viikon arvio** (ekstrapolointi otoksesta, suuruusluokka): 15–20 mrd tokenia, 5 000–10 000 $ listahinnoin,
josta koordinaattori noin 1 080 $.

## Päätelmät
1. Koordinaattori ei kirjoita sisältöä, mutta vie 10–20 % viikon kulutuksesta. Sen 284 000 tokenin konteksti luetaan
   uudelleen jokaisella herätyksellä; juuren `CLAUDE.md` sanoo, että koordinaattori "keeps its own context small".
2. Kulutuksen ratkaisee kontekstin koko kertaa vuorojen määrä. Lyhyt istunto tekee koko kurssin sanastopalkit
   2–4 dollarilla; pitkäksi venynyt istunto maksaa 50–100 kertaa enemmän.
3. Istunto, joka odottaa CI:tä, junaa tai hyväksyntää isolla kontekstilla, maksaa todennäköisesti jokaisesta
   herätyksestä koko kontekstin uudelleenkirjoituksen välimuistiin (kalleimmissa istunnoissa välimuistikirjoitusta
   24–30 M tokenia). Tätä ei ole varmistettu lokeista.
4. Opus- ja Fable-istunnot maksoivat otoksessa 5–85 $ kappale; 18.–20.12. Fable-istunnoissa konteksti oli lokien
   mukaan jopa 770 000 tokenia ja hinta 70–120 $ istunnolta.

Toimenpiteet ovat työjonon kohdassa 123.
