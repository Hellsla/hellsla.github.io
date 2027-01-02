# FY5: ehdotetut tavoitteiden lyhyet nimet (`g_<tavoite>`, odottaa opettajan hyväksyntää)

`templates/ohjaus.js` näyttää nimen kohdissa «Tänään sinulle» ja «Muistatko vielä?» (esim. «Harjoittele: ratanopeus»). Nimet lisätään `lang/fi.json`-, `lang/en.json`- ja `lang/fi-easy.json`-tiedostojen `harjoittelu`-lohkoon yhteisen muutoksen omassa pull requestissa; tässä PR:ssä niitä ei lisätä.

**Huom.** Ilman nimiä paneeli näyttää nimen kohdalla tyhjää, joten `tavoitteet/fy5.json` yhdistetään vasta nimien kanssa tai niiden jälkeen.

| Avain | fi | selkosuomi | en |
|---|---|---|---|
| `g_fy5-1-t1` | momentti ja voiman varsi | momentti ja voiman varsi | moment and lever arm |
| `g_fy5-1-t2` | vinon voiman momentti | vinon voiman momentti | moment of a force at an angle |
| `g_fy5-1-t3` | kokonaismomentti | kokonaismomentti | total moment |
| `g_fy5-2-t1` | kappaleen tasapainoehdot | tasapainon ehdot | conditions for equilibrium |
| `g_fy5-2-t2` | tukivoimien laskeminen | tukivoimien laskeminen | calculating support forces |
| `g_fy5-2-t3` | milloin kappale kaatuu | milloin kappale kaatuu | when an object tips over |
| `g_fy5-3-t1` | nopeuden suunta ympyräradalla | nopeuden suunta ympyräradalla | direction of velocity in circular motion |
| `g_fy5-3-t2` | liike, kun rataa pitävä voima lakkaa | liike, kun voima lakkaa | motion when the holding force stops |
| `g_fy5-3-t3` | ratanopeus | ratanopeus | speed in circular motion |
| `g_fy5-4-t1` | normaalikiihtyvyyden suunta | normaalikiihtyvyyden suunta | direction of normal acceleration |
| `g_fy5-4-t2` | Newtonin II laki ympyräliikkeessä | Newtonin II laki ympyräliikkeessä | Newton's second law in circular motion |
| `g_fy5-4-t3` | kaarteessa kääntävä voima | mikä voima kääntää autoa | the force that turns a car |
| `g_fy5-5-t1` | gravitaatiovoimat pareina | kaksi kappaletta vetää toisiaan | gravitational forces come in pairs |
| `g_fy5-5-t2` | gravitaatiovoima ja kentän voimakkuus | gravitaatiovoima ja kentän voimakkuus | gravitational force and field strength |
| `g_fy5-5-t3` | gravitaatio ja maailmankaikkeus | gravitaatio ja maailmankaikkeus | gravity and the universe |
| `g_fy5-6-t1` | kiertorata ja painottomuus | kiertorata ja painottomuus | orbits and weightlessness |
| `g_fy5-6-t2` | satelliitin nopeus ja kiertoaika | satelliitin nopeus ja kiertoaika | satellite speed and period |
| `g_fy5-6-t3` | ympyräratamallin rajat | milloin ympyrärata on hyvä malli | limits of the circular orbit model |
| `g_fy5-7-t1` | värähtelyn suureet kuvaajasta | värähtelyn suureet kuvaajasta | reading oscillation quantities from a graph |
| `g_fy5-7-t2` | poikkeama sinimallista | poikkeaman laskeminen | displacement from the sine model |
| `g_fy5-7-t3` | sinifunktion sovittaminen | sinikäyrän sovittaminen | fitting a sine function |
| `g_fy5-8-t1` | harmoninen voima | harmoninen voima | harmonic force |
| `g_fy5-8-t2` | jousivakio kuvaajasta | jousivakio kuvaajasta | spring constant from a graph |
| `g_fy5-8-t3` | jousen potentiaalienergia | jousen potentiaalienergia | elastic potential energy |
| `g_fy5-9-t1` | mistä jaksonaika riippuu | mistä jaksonaika riippuu | what the period depends on |
| `g_fy5-9-t2` | jousen ja heilurin jaksonaika | jousen ja heilurin jaksonaika | period of a spring and a pendulum |
| `g_fy5-9-t3` | jaksonajan mittaaminen ja epävarmuus | jaksonajan mittaaminen | measuring the period and its uncertainty |
| `g_fy5-10-t1` | mitä aalto kuljettaa | mitä aalto kuljettaa | what a wave carries |
| `g_fy5-10-t2` | poikittainen ja pitkittäinen aalto | poikittainen ja pitkittäinen aalto | transverse and longitudinal waves |
| `g_fy5-10-t3` | aaltoliikkeen perusyhtälö | aaltoliikkeen perusyhtälö | the wave equation |
| `g_fy5-11-t1` | heijastuslaki | heijastuslaki | the law of reflection |
| `g_fy5-11-t2` | pulssin heijastuminen köyden päästä | pulssi köyden päässä | pulse reflection at the end of a rope |
| `g_fy5-11-t3` | diffraktio | aallon taipuminen | diffraction |
| `g_fy5-12-t1` | kaksi aaltoa kohtaa | kaksi aaltoa kohtaa | when two waves meet |
| `g_fy5-12-t2` | matkaero ja interferenssi | matkaero ja interferenssi | path difference and interference |
| `g_fy5-12-t3` | Fourier-muunnos äänen analyysissä | Fourier-muunnos | Fourier analysis of sound |
| `g_fy5-13-t1` | solmut ja kuvut | solmut ja kuvut | nodes and antinodes |
| `g_fy5-13-t2` | kielen ja putken ominaistaajuudet | kielen ja putken ominaistaajuudet | natural frequencies of strings and pipes |
| `g_fy5-13-t3` | avoin ja suljettu putki | avoin ja suljettu putki | open and closed pipes |
| `g_fy5-14-t1` | äänenkorkeus ja sointiväri | äänen korkeus ja sointiväri | pitch and timbre |
| `g_fy5-14-t2` | FFT-kuvaajan lukeminen | FFT-kuvaajan lukeminen | reading an FFT graph |
| `g_fy5-14-t3` | Dopplerin ilmiö | Dopplerin ilmiö | the Doppler effect |
| `g_fy5-15-t1` | äänen intensiteetti | äänen intensiteetti | sound intensity |
| `g_fy5-15-t2` | äänitaso desibeleinä | äänitaso desibeleinä | sound level in decibels |
| `g_fy5-15-t3` | usean äänilähteen yhteistaso | monta äänilähdettä | combined level of several sources |
| `g_fy5-16-t1` | melun haitat ja vertailuaika | melun haitat ja vertailuaika | noise harm and reference time |
| `g_fy5-16-t2` | melun torjunta | melun torjunta | reducing noise |
| `g_fy5-16-t3` | kaiutin ja mikrofoni | kaiutin ja mikrofoni | loudspeaker and microphone |
| `g_fy5-17-t1` | syvyys kaiun kulkuajasta | syvyys kaiun ajasta | depth from echo time |
| `g_fy5-17-t2` | ultraäänen taajuus ja tarkkuus | taajuus ja kuvan tarkkuus | ultrasound frequency and resolution |
| `g_fy5-17-t3` | järistyksen etäisyys | maanjäristyksen etäisyys | distance to an earthquake |
