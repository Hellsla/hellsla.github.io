# Esitysmoottorit: front-end- ja saavutettavuuskatselmointi (WCAG 2.2 AA)

Päiväys 2026-12-13. Ei muutoksia repoon. Hakemisto `fysiikkalabra/assets/shared/esitykset/` (lyhenne E/). Rivit ovat
tiedosto:rivi. Menetelmä: kaiken koodin luku, jäsennin (Python html.parser) askelten ja interaktiivisten elementtien
laskentaan, kontrastit laskettu WCAG-kaavalla, kolme kuvakaappausta headless Chromella (390x844 ja 820x640). Ei laitetestiä,
joten kosketuskäyttäytyminen on päätelty koodista (merkitty "staattinen"). Polut ilman E/-etuliitettä ovat `fysiikkalabra/`-suhteellisia.

## 0. Tiivistelmä (tärkeimmät)

1. **Ei yhtään esitysten testiä CI:ssä.** `scripts/ci_scope.py` ei tunne polkua `assets/shared/esitykset/**`, joten se putoaa
   haaraan "shared by every page" (ci_scope.py:261): kalvon kirjoitusvirheen korjaus käynnistää oppituntien smoke-selaintestit
   (SMOKE, ci_scope.py:95, 263) muttei testaa yhtään esitystä. `test_offline.py:38,43` sulkee esitykset pois. Build kopioi
   hakemiston sellaisenaan (`scripts/build.py:66-67`). Rikkinäinen kuva, leikkautunut teksti tai puuttuva käännös ei pysäytä mitään.
2. **Pyyhkäisy vie dian eteenpäin vaakavierityksen aikana** (kalvot.js:110-115, ei touch-action, ei vierityskontrollia). Vahvistettu
   (staattinen) dialla 7 ja löytyy neljältä muulta dialta kolmessa muussa esityksessä (luku 2a).
3. **Näppäimistö ei voi vierittää korttia puhelinasettelussa** (alle 760 px, myös 200 % zoomilla 1280 px:n ikkunassa): Space,
   PageDown, nuoli ylös/alas on varattu dioille ja niille kutsutaan preventDefault (kalvot.js:102-103). WCAG 2.1.1, 1.4.4, 1.4.10.
4. **kehitystyon-organisointi mobiilissa**: SVG pakotetaan 680 px leveäksi (viewBox on 960x540, ei 680), 390 px näytöllä näkyy
   52 %, tekstit 10-13 px, oikean reunan 36 px on pysyvästi maskattu, eikä nuolinäppäimillä voi vierittää (varattu eteenpäin/taaksepäin).
5. **Kolme moottoria, kolme kopiota samasta logiikasta** (kieli, koko näyttö, näppäimet, hash, napit, tokenit, fontit), ja
   moottorit eroavat toisistaan käyttäytymisessä (luku 1). Suositus: yksi `kalvot.js` + yhteinen `esitys-yhteinen`-ydin, kehitystyö
   omaksi kohtausmoottorikseen mutta yhteisellä kielellä, näppäinsäännöillä ja tokeneilla (luku 4).

## 1. Moottorien vertailu

K = kalvot.js (+kalvot.css), P = ruukkilabran-pedagogiikka.html (inline-skripti, E/ruukkilabran-pedagogiikka.html:205-250),
KT = kehitystyon-organisointi.html (kaksi inline-skriptiä, 381-808 ja 811-).
Viisi esitystä (flare, kielitietoinen, kiviruukin, reflective, tekoalyagentit) lataavat kaikki `kalvot.css`:n ja `kalvot.js`:n
(flare.html:7,287; kielitietoinen:7,475; kiviruukin:7,258; reflective:7,552; tekoalyagentit:7,458). Vahvistettu: ei omaa moottoria.
Pelkkä index.html on katalogi, jolla on oma pieni kielisktripti (index.html:83-).

| Ominaisuus | K (kalvot.js) | P (pedagogiikka) | KT (kehitystyö) |
|---|---|---|---|
| Yksikkö | dia (`section.slide`), askeleet `.f` | dia + kovakoodatut alivaiheet (`data-steps`, `#simdia`) | 10 kohtausta (`g.scene`), kohtausten sisällä ajastettu animaatio, zoom-puu |
| Eteenpäin | →, PageDown, Space, ↓ (kalvot.js:102) | →, PageDown, Space (ei ↓) (P:246) | →, Space (KT:785-786) |
| Taaksepäin | ←, PageUp, ↑ (kalvot.js:103) | ←, PageUp | ← |
| Home/End | kyllä (104-105) | kyllä | ei |
| F koko näyttö | kyllä, `wrap.requestFullscreen`, nappi vain jos tuettu (45, 69) | kyllä (P:244), nappi aina | kyllä, modifierit suodatettu (KT:795), nappi piilotetaan jos ei tuettu |
| Esc | vain selaimen oma | sama | sama |
| Shift/A/O/R/L/?/N | ei mitään (vahvistettu). Shift ei suodatettu: Shift+Space = eteenpäin | ei mitään | ei mitään |
| Modifierisuodatus | alt/ctrl/meta pois (kalvot.js:98), Shift ei | **ei suodatusta**: Ctrl+F vaihtaa koko näytön, Alt+←/→ liikuttaa sekä dioja että selainhistoriaa (P:246) | navigointinäppäimissä **ei suodatusta**, preventDefault: Alt+← ei toimi selaimen "takaisin" (KT:785-787); F:ssä suodatus on |
| Tekstikenttien esto | INPUT/TEXTAREA/SELECT (kalvot.js:100). contenteditable ei. Esityksissä ei kenttiä | ei (ei kenttiä) | ei (ei kenttiä) |
| Napit/linkit ja Space | BUTTON/A + Space/Enter jätetään natiiviksi (101) | vain BUTTON (P:246) | vain BUTTON (KT:786) |
| Kosketus/pyyhkäisy | stage-tason touchstart/touchend, passive, kynnys 60 px ja 2:1 (110-115) | ei pyyhkäisyä, vain napit | ei |
| Hash / deep link | `#N` dian numero, `hashchange` kuuntelee (116), replaceState joka askeleella (64); ei askelta, ei nimettyjä ankkureita | `#N` vain latauksessa (P:243, ei hashchange-kuuntelijaa) | ei lainkaan |
| Kielen valinta | `?lang=fi|en` vain jos esityksessä on `l-t`/`.L` (kalvot.js:14-15), muuten `<html lang>`; ei selaimen kieltä, ei tallennusta | `?lang=en` (P:209), muuten FI; ei tallennusta | oletus FI; `localStorage 'rl-lang'`, sitten `navigator.language` ('en'), sitten `?lang=` (KT:514-516). **Ainoa joka tallentaa ja ainoa joka lukee selaimen kielen** |
| localStorage 'rl-lang' | ei | ei | kyllä, vain kielinappia painettaessa (KT:806). Ei mainittu `content/fi/tietosuoja.md`:ssä (grep ei löytänyt) |
| Kielen säilyminen vaihdossa | `setLang(...,true)` päivittää URLin `?lang=..#N` (kalvot.js:93) ja kutsuu `show(i,1)`, joka ei nollaa askelia (56). Säilyy | vaihto `location.href=...` eli **koko sivun uudelleenlataus**, dia säilyy hashissa, alivaiheet nollautuvat (P:214) | `applyLang()` + `go(cur)`: kohtaus alkaa **alusta**, ei hashia, URL ei päivity |
| Takaisin-linkin kieli | kirjoitetaan uusiksi `?lang=`-parametrilla, jos `two` (kalvot.js:85-87) | vain jos EN (P:212), FI = `index.html` (toimii koska index oletus FI) | `applyLang` asettaa `index.html?lang=..` (KT:803) |
| Kielen vaihto muualle | iframe `data-src` saa `lang`-parametrin (89-92), linkit `*.html?lang` | – | – |
| history.replaceState | kyllä (64, 93), ei pushState: Selaimen "takaisin" lähtee esityksestä, ei edelliselle dialle | kyllä (P:243) | ei |
| Reveal-askeleet | `.f` + `data-f` ryhmittely, `.on`-luokka (kalvot.js:21-34); piilotus vain `opacity:0` (kalvot.css:281) | kovakoodattu `hmShow`/`simShow` | `a.on()`-kutsut async-koreografiassa; "hold"-tila odottaa painallusta |
| aria-live | vain `.num2` (kalvot.js:40); askelten paljastuminen ei tuota ilmoitusta | **koko `#deck`** `aria-live=polite` (P:94) + sisäkkäiset `#simtxt` (133), `#hmtxt` (166) | vain `#capP` (KT:342), kuvaus on tekstinä |
| aria-hidden | ei-nykyiset diat `aria-hidden=true` (53) | sama (P:241) | ei (SVG on `role=img`) |
| inert | kyllä (54) | ei, mutta `visibility:hidden`/`display:none` riittää | ei tarvetta (`display:none` kohtauksilla) |
| aria-roledescription | `dia`/`slide`, `aria-label` = "Dia N" (83) | `aria-label` "Dia N" käsin | – |
| Fokus uuteen diaan | ei siirretä, ei fokusoida otsikkoa. Näppäimistöllä käyttäjän fokus pysyy (body/nappi). Mobiilissa `scrollTo(0,0)` (65). Disabled-napiksi muuttuva fokusoitu nappi menettää fokuksen (62-63) | sama, ei siirtoa | `fsB.blur()` pudottaa fokuksen koko näytön napista (KT:794) |
| Fokus piilotettuun sisältöön | `.f` ei `.on` = `opacity:0` ilman `visibility`/`inert`. **Käytännössä ei ongelmaa nyt**: jäsentäjä ei löytänyt yhtään a/button/iframe/input-elementtiä `.f`-elementin sisältä yhdessäkään esityksessä. Latenttia | ei tarvetta | ei tarvetta |
| prefers-reduced-motion | `kalvot.css:323` poistaa dian ja askeleen siirtymät. tekoalyagentit rajaa animaatiot `no-preference`-lohkoon (tekoalyagentit.html:70) | `P:58, 90` | `fast` luetaan kerran latauksessa (KT:387), CSS KT:141-147 |
| @media print | kyllä (kalvot.css:326-336): yksi dia per sivu 16:9, kaikki askeleet näkyvissä, napit piilossa. Puute: ei `print-color-adjust:exact`, valkoinen teksti värillä katoaa jos taustat pois; tummassa teemassa tokenit voivat jäädä tummiksi | **ei** (tulostuu vain nykyinen dia, muut `position:absolute;visibility:hidden`) | **ei** |
| Mobiili | alle 760 px kortti kerrallaan, 17 px perusfontti, sticky bar (kalvot.css:297-321) | alle 820 px (eri raja!) kortti (P:75-) | alle 700 px maski, SVG min-width 680 (KT:45, 99) |
| Kontrasti, tumma tila | neutraali hiili (kalvot.css:17), tokenit OK, poikkeukset luvussa 3 | sama paletti | **vihertävän musta** (#101a14, KT:21-27) toisin kuin opettajan 2026-12-05 hyväksymä neutraali (kommentti kalvot.css:16). `data-theme`-tuki on, mutta mikään ei aseta sitä |
| Kopiot | ks. alla | | |

### Koodin kaksoiskappaleet (jaettavissa)

- `l-t`-kielisäännöt: kalvot.css:22-23, ruukkilabran-pedagogiikka.html:20-21, index.html:33-34; KT käyttää eri mekanismia (`.L` + `hidden` JS:llä, KT:800) ja suomennokset ovat 130+ rivin sanakirjassa JS:ssä (KT:485-512).
- `@font-face` neljänä kopiona: kalvot.css:5-8, P:8-9, index.html:8-9, KT:9-10.
- Värit/tokenit neljä eri `:root`-lohkoa, joista tumma teema eroaa (KT vihreä).
- Koko näytön vaihto kolmena (kalvot.js:69, P:244, KT:792-795), napit ja niiden tyylit kolmena, `.top`/`.back`-linkki kolmena.
- `data-fi-alt`-attribuuttien vaihto: kalvot.js:73-77 ja P:210-211 (EN-vain-versio).
- Näppäinkäsittelijä kolme eri suodatussääntöä (taulukko).
- Hash-tallennus kahtena (kalvot.js:64, P:243).
- Brändilogon inline-SVG kahdessa (index.html, KT:152-177).
- Prev/next-tilat, disabled-logiikka, `num`-laskuri kolmena.

## 2. Vahvistukset ja kumoamiset

### (a) kielitietoinen-fysiikan-opetus dia 7: VAHVISTETTU (staattinen luenta, ei laitetta)
- Dia 7 on 7. `section.slide` (kielitietoinen:118). Siinä `<div class="scroll"><table class="t path">` (122-123).
- Alle 760 px: `.scroll{overflow-x:auto;max-width:100%}` ja `table.t.path{min-width:46em}` (kalvot.css:316-317). Kuvakaappaus 390 px:llä (/tmp/claude-0/s/474960720981/scratchpad/s7.png) näyttää taulukon leikkautuvan oikealta (sarake "Itsearvio" näkyy vain osittain). 820 px:llä taulukko mahtuu (k7_820.png), mutta tekstit ovat noin 9 px.
- Elementillä ei ole `touch-action`ia (grep: ei koko E/:ssä).
- Pyyhkäisykäsittelijä on `stage.addEventListener('touchstart'/'touchend')` (kalvot.js:110-115): ei `touchmove`, ei tarkistusta, onko kohde vieritettävän elementin sisällä, ei scrollLeft-vertailua. Vaakavieritys 60 px+ ja |dx|>2|dy| kutsuu `next()`/`prev()`. Selaimet lähettävät `touchend`-tapahtuman myös natiivin panoroinnin jälkeen (kun kuuntelija on passive), joten dia vaihtuu samalla kun taulukko vierii. **Suosittelen laitetestiä** (Chrome Android ja iOS Safari) ennen korjauksen hyväksymistä, mutta koodin perusteella käytös on todennäköinen.
- **Löytyi lisää samalla mekanismilla** (alle 760 px, vaakavieritettävä alue stagen sisällä):
  - kielitietoinen dia 5 (`table.t.sched`, `display:block;overflow-x:auto`, kalvot.css:314),
  - kiviruukin-lukion-painotus dia 9 (`.scroll` + `svg.gl{min-width:52em}`, kiviruukin:55, 203-204; kuvakaappaus kv9_390.png: kartta leikkautuu oikealta),
  - reflective-education-in-the-ai-era dia 17 ja dia 25 (3 taulukkoa, `.heat`/`.t`, reflective:314, 480, 488),
  - flare dia 5 (`.scroll`+`.heat{min-width:46em}`, flare:136 ja tyylirivi ennen `</style>`).
- Lisäksi `table.t:not(.path){display:block}` (kalvot.css:314) poistaa taulukon semantiikan joillakin apuvälineillä (WCAG 1.3.1), ja vieritettävä alue ei ole näppäimistöllä fokusoitavissa (ei `tabindex=0`, ei nimeä; 2.1.1).

### (b) kehitystyon-organisointi mobiilissa: OSITTAIN VAHVISTETTU, luku korjattava
- SVG:n `viewBox` on **960x540** (KT:181), ei ~680. 680 px on CSS:n pakotettu `min-width` (KT:45). Skaala 680/960 = 0,708.
- 390 px:n näytöllä stagen sisäleveys on noin 356 px eli näkyy 52 % kuvasta (kuvakaappaus kt.png: vain "Teacher"-laatikko, loppu piilossa). Vaakavieritys on stagessa (`overflow-x:auto`, KT:43), joka on `tabindex=0 role=region` (KT:180).
- Fonttikoot SVG-yksiköissä 13-30 (`.n` 14, `.s` 15, `.t` 18, `.big` 30; KT:60-63, grep font-size) skaalautuvat tekijällä 0,708: `.s` 10,6 px, `.n` 9,9 px, `.t` 12,8 px. Vaakaikkunassa (844x390) `max-height:max(320px,58vh)` (KT:45) pakottaa skaalan 0,57:ään ja `.s` on 8,5 px.
- **Maski** (KT:99, alle 700 px): oikean reunan 36 px häivytetään pysyvästi, joten vieritetyn sisällön oikea reuna (SVG:n x > ~909) ei koskaan näy täysin. Esim. kohtauksen 9 nuolet päättyvät x=946, kohtauksen 0 "ruukkilab.fi"-laatikko x=720..930.
- Vierityksessä ei ole mitään apua: aktiivinen elementti (`a.on`) ei vieritä itseään näkyviin (grep scrollLeft/scrollIntoView: ei osumia).
- Näppäimistö: ←/→/Space ovat varattuja (KT:785-787), joten fokusoitua stagea ei voi vierittää nuolilla. 200 % zoom 1280 px:ssä = 640 CSS px < 680, eli sama ongelma työpöydällä.
- Kehys: kuvaus tulee tekstinä kuvan alla (`#capT`/`#capP`), joten sisältö on saatavilla; SVG on `role=img` jossa staattinen suomenkielinen `aria-label` (KT:181, ei vaihdu EN:ään).

### (c) tekoalyagentit: VAHVISTETTU täsmälleen
- 18 dia (`section.slide`), 86 `.f`-elementtiä, jotka muodostavat **78 reveal-askelta** (`data-f`-ryhmittely huomioiden; laskettu jäsentäjällä, jota peilaa kalvot.js:21-29).
- Eteenpäin-toimintoja: 78 askelta + 17 diasiirtymää = **95**.
- Askelia per dia: 4,5,4,4,2,1,4,4,5,2,4,**10**,4,7,5,4,5,4. Dia 12 tarvitsee 10 painallusta, kuten väitetty.
- Vertailuksi: flare 12 diaa, 2 askelta (13 toimintoa); kielitietoinen 18/20 (37); kiviruukin 11/19 (29); reflective 28/17 (44).
- Dian 12 ja diat 7, 11, 14, 15 (>=4 todellista askelta) kannattaa tarkistaa esittäjän kannalta: kolme painallusta ennen kuin mitään näkyy ei ole ongelma, mutta 10 on pitkä; vaihtoehto: ryhmittele `data-f`-arvoilla.

### (d) Interaktiiviset elementit diassa: ei painikkeita, linkkejä vähän, yksi iframe
- `<button>`: 0 kaikissa viidessä `kalvot`-esityksessä. `input/textarea/select`: 0. `tabindex`: vain kiviruukin-iframe (`tabindex=-1`).
- Linkkejä: flare 17, kielitietoinen 11, kiviruukin 3, reflective 24, tekoalyagentit 1 (kaikki muu paitsi `.top`-linkki ovat lähdeluettelosivuilla). Yhtään ei ole `.f`-elementin sisällä (jäsentäjä). Ei `target=_blank`. Ei ulkoisia ladattavia resursseja (kaikki `src` ovat suhteellisia); ainoa `http://` on linkki reflective:152.
- **Iframe**: kiviruukin-lukion-painotus dia **11 (viimeinen)**, kiviruukin:248:
  `<iframe class="bgframe" data-src="kiviruukki/meilla-taotaan.html?kerran" title="..." tabindex="-1" data-fi-title data-en-title>`.
  - Sisältö: paikallinen sivu `E/kiviruukki/meilla-taotaan.html` (60 kB, ei verkkopyyntöjä, ei painikkeita/linkkejä/lomakkeita, oma `prefers-reduced-motion`-käsittely rivit 96, 350, `?kerran` = sanat käydään läpi kerran, `role=img aria-label`). Ei kuulu offline-ongelmiin sisällön puolesta.
  - `title` on (ja vaihtuu kielen mukana, kalvot.js:76). Ei fokusloukkua (iframessa ei fokusoitavia elementtejä, `tabindex=-1` pitää iframen tab-järjestyksen ulkopuolella).
  - Lataus: `data-src` -> `src` kun dia näytetään (kalvot.js:58), **joka kerta kun dialle palataan** (ehto `i !== old`), joten animaatio käynnistyy aina alusta. Kielenvaihto lataa uudestaan (91).
  - **Ongelma 1 (staattinen)**: `.bgframe` ei ole `pointer-events:none` (kiviruukin:48). Klikkaus iframen sisään siirtää näppäimistöfokuksen iframe-dokumenttiin, jolloin `document`-tason keydown (kalvot.js:97) ei enää saa nuolia: esitystä ei voi jatkaa näppäimistöllä ennen kuin klikkaa ulkopuolelle. Puhelimessa (alle 760 px) iframe on 60 vh korkea ja nielee pyyhkäisyn (stagen kuuntelija ei saa tapahtumia iframen yli).
  - **Ongelma 2**: ei offline-esilatausta. Iframe latautuu vasta kun dia 11 on kerran näytetty, joten jos esitys on avattu verkossa mutta dialle 11 ei ole päästy, offline-tilassa dia on tyhjä (service worker kerää vain haetut tiedostot, `templates/sw.js:1-2`).
  - Ei WCAG-rikkomusta saavutettavuudessa sinänsä (dekoratiivinen, nimetty, ei loukkua), `inert`-dia pitää sisällön pois ennen näyttämistä.

### (e) Näppäimet
- Ei toteutettu (vahvistettu kaikissa kolmessa moottorissa): Shift+nuolet erillisenä toimintona, A, O, R, L, ?, Esc (vain selain), N, B.
- Shift ei ole suodatettu: Shift+Space/Shift+nuoli = sama kuin ilman. Käytäntö (PowerPoint, reveal.js) on että Shift+Space on taaksepäin; tässä on eteenpäin. Pieni.
- Tekstikenttien esto kalvot.js:ssä: INPUT/TEXTAREA/SELECT kyllä (100), `contenteditable` ei. Ei kenttiä esityksissä, joten käytännössä ei merkitystä; lisää kun muistiinpanot/ajastin tulevat.
- P:ssä ei modifierisuodatusta: **Ctrl+F** = koko näyttö + selaimen haku, **Alt+←/→** = dian vaihto + selaimen historia (P:246). KT:ssä navigointinäppäimet kutsuvat preventDefaultia ilman modifierisuodatusta: **Alt+← ei toimi selaimen takaisinpainikkeena** (KT:785-787).

## 3. Löydöslista (prioriteetti ja vakavuus)

Vakavuus: K = korkea (estää käytön tai selvä AA-rikko), M = keskitaso, P = pieni. Työ: S ~ alle 2 h, M ~ 0,5-1 pv, L ~ yli 1 pv.

### Prioriteetti 1

| # | Ongelma | Vakavuus (WCAG) | Korjausehdotus | Työ | Tiedostot |
|---|---|---|---|---|---|
| 1 | Pyyhkäisy vaihtaa diaa vaakavierityksen aikana (5 diaa 4 esityksessä) | K (2.1.1/käytettävyys; 1.4.10 apuna) | touchstartissa tallenna lähin vieritettävä esivanhempi (`closest('.scroll,table')` jolla scrollWidth>clientWidth) ja sen scrollLeft; touchendissä ohita jos scrollLeft muuttui tai kohde on vieritysalueen sisällä. Lisää `.scroll{touch-action:pan-x pan-y}` ja `tabindex=0 role=region aria-label` vieritysalueille (myös 2.1.1) | S | kalvot.js:110-115, kalvot.css:314-317, kielitietoinen:122,87, kiviruukin:203, reflective:314,480,488, flare:136 |
| 2 | Kortin vieritys näppäimistöllä estetty alle 760 px (myös zoom 200 %) | K (2.1.1, 1.4.4, 1.4.10) | kun `matchMedia('(max-width:759px)')` tai dian scrollHeight>clientHeight: Space, PageDown, ↑/↓ vierittävät natiivisti (preventDefault vasta kun vierityksen loppu on saavutettu), ←/→ liikkuvat aina | S | kalvot.js:97-107 |
| 3 | KT: stagea ei voi vierittää näppäimillä, Alt+← estetty, SVG 52 % näkyvissä 390 px:llä, 10-13 px tekstit, maski piilottaa oikean reunan | K/M (2.1.1, 1.4.4, 1.4.10, 1.4.3 ei, luettavuus) | (a) modifierisuodatus ja nuolten väistö kun fokus on `.stage`:ssa joka vierittyy; (b) alle 700 px: `viewBox` seuraa aktiivista aluetta (ankkurit `anchor` jo olemassa, KT:~520) tai SVG:n min-width 680 -> 0 ja vain karkea kuva + teksti; vähintään `scrollIntoView({inline:'center'})` kun `a.on()` osuu; (c) maski vain kun voi vielä vierittää (JS-luokka) | M | kehitystyon-organisointi.html:43-45, 99, 180-181, 785-787 |
| 4 | Esityksille ei testejä ja `ci_scope.py` luokittelee `assets/shared/esitykset/**` jaetuksi | M (prosessi, kaikki edelliset olisivat jääneet kiinni) | `scripts/test_esitykset.py` (luku 4.3) ja rivi `ci_scope.py` NOTHING-säännöstöön + oma jobi, ettei deck-korjaus laukaise oppituntien smoke-testejä; sisällytä esitykset test_offline.py:n kattavuuteen | M | ci_scope.py:95-99, 261; test_offline.py:38,43; .github/workflows/fysiikkalabra-ci.yml (uusi jobi) |
| 5 | Iframe-dian klikkaus vie nuolinäppäimet; iframe nielee pyyhkäisyn; lataus joka kerta uudelleen; ei offline-esilatausta | M | `.bgframe{pointer-events:none}`; `if(!f.getAttribute('src'))` ennen `f.src=`; esilataus (esim. `loading=lazy`+`fetch(url)` kun dia on lähellä) tai kirjoita SW:lle tiedostolista | S | kiviruukin:48,248; kalvot.js:58,89-92 |
| 6 | Kontrasti: `--hot` pieni teksti kerrosta `--front` vasten 4,09:1 (eyebrow .64em dark-dioilla), `.flow li::before` 4,28:1, `.lb` valkoinen teksti 3,33:1 (`.lv b`, `td.c`), kahoot-esimerkin #a87908 3,89:1 | M (1.4.3) | uusi token `--hot-text:#9f4607` (5,2:1 `--front`illa, 4,8:1 `--soft`illa), `.lb` -> #3d7a46 (5,16:1 valkoisella) tai tumma teksti (5,38:1); mockupit (.quiz) voi jättää, jos dekoratiivinen | S | kalvot.css:51, 116, 152, 154, 158, 236 |

### Prioriteetti 2

| # | Ongelma | Vakavuus | Korjaus | Työ | Tiedostot |
|---|---|---|---|---|---|
| 7 | Pieni teksti puhelimessa 10-12 px (`.src .6em` = 10,2 px, `figcaption .6em`, `.eyebrow .64em`, `table.t .68em`, `.tiny .66em`) ja 760-1000 px:n välillä stage-skaalaus 2,02cqw antaa 9-12 px | M (1.4.4 täyttyy zoomilla, luettavuus ei; kotisääntö 17 px koskee oppitunteja, ei esityksiä) | `max()`-alaraja 12-14 px puhelinasettelussa; `font-size:max(.6em,12px)`; lisää testi joka mittaa pienimmän tekstin | S | kalvot.css:51,65,92,135,143,155 |
| 8 | `.slide{overflow:hidden}` leikkaa ylivuotavan sisällön hiljaa (ei vieritystä, ei varoitusta) | M (1.4.10/1.4.12 jos zoom/tekstivälit) | Testi (4.3) joka tarkistaa scrollHeight<=clientHeight jokaiselle diasta/askeleesta/kielellä | S | kalvot.css:32; testi |
| 9 | Tulostus: ei `print-color-adjust:exact` (valkoinen teksti värillisellä taustalla katoaa ilman taustagrafiikkaa), tummassa tilassa tokenit voivat jäädä tummiksi; P ja KT eivät tulosta kaikkia dioja/kohtauksia | P/M | `@media print{:root{light tokens} *{print-color-adjust:exact}}`; P:lle ja KT:lle kalvot.css:n print-lohko tai KT:lle tekstimuotoinen tulostus | S (kalvot) / M (P, KT) | kalvot.css:326-336; P ja KT ei print |
| 10 | P: `aria-live=polite` koko dekillä; Ctrl+F/Alt+← -sekaantuminen; `overflow:auto` ei fokusoitava; ei hashchange; kielen vaihto lataa sivun uudelleen; eri mobiilirajapyykki (820 vs 760) | M | siirrä P kalvot.js:n päälle (luku 4) tai korjaa: `role=status` vain laskuriin, modifierisuodatus, `tabindex` | M | ruukkilabran-pedagogiikka.html:94,133,166,246,25,214 |
| 11 | tekoalyagentit: päättymättömät animaatiot ilman taukoa (`.ride` 5 s ääretön, `.req/.res`, `.glow`, `.blinkq`) | M (2.2.2 A, yli 5 s liike) | Pause-nappi tai `P`-näppäin (`html.calm` pysäyttää), tai `animation-iteration-count:3`; reduced-motion on jo huomioitu | S | tekoalyagentit.html:70-81 |
| 12 | KT: `button.wait` pulssi ääretön; `fsB.blur()` pudottaa fokuksen; SVG `aria-label` staattinen FI; kieli ei säily URLissa/hashissa; localStorage-avain ei tietosuojasivulla | P/M (2.2.2, 2.4.3, 3.1.2) | poista blur; vaihda aria-label `applyLang`issa; kirjaa `rl-lang` tietosuojasivulle tai poista tallennus (käytä vain `?lang`) | S | kehitystyon-organisointi.html:55, 181, 794, 806; content/fi/tietosuoja.md |
| 13 | KT:n tumma teema vihreä (#101a14), muissa neutraali hiili (opettajan hyväksymä 2026-12-05) | P (yhdenmukaisuus) | käytä samoja tokeneita, poista kuolleet `data-theme`-säännöt | S | kehitystyon-organisointi.html:21-27 |
| 14 | Offline: esitykset eivät lataa `offline.js`ia (ei SW-rekisteröintiä jos avataan suoraan), eivät ole precachessa; vain kerran käydyt sivut toimivat ilman verkkoa; esitystä käytetään usein juuri huonolla verkolla | M | lisää `<script src="../offline.js" defer>` (tarkista rekisteröintipolku `templates/offline.js`:stä), ja lista tiedostoista esilatausta varten | S/M | templates/sw.js:1-2, offline.js; kaikki E/*.html |

### Prioriteetti 3

| # | Ongelma | Vakavuus | Korjaus | Työ |
|---|---|---|---|---|
| 15 | `.f` piilotettu vain `opacity:0`: sisältö saavutettavissa AT:lla/fokuksella/haulla. Ei nyt interaktiivisia, mutta tuleva `<a>`/`button` dian askeleessa olisi näkymättömän fokuksen loukku (2.4.7, 2.4.11) | P (latentti) | `.js .f:not(.on){visibility:hidden}` + siirtymäviive, tai `inert`; päätä haluaako ruudunlukija lukea piilotetun | S |
| 16 | `aria-label` `span.num2`:lla (kalvot.js:60) ei ole luotettava; dian nimi "Dia N" otsikon sijaan (83); ei `<main>`/maamerkkejä (vain index) | P (4.1.2, 2.4.1) | `role=status` tai sr-only teksti; `aria-labelledby` dian otsikkoon; `<main id=wrap>` | S |
| 17 | Disabled-napiksi vaihtuva fokusoitu nappi menettää fokuksen (kalvot.js:62-63) | P (2.4.3) | `aria-disabled` + fokus pysyy, tai siirrä fokus toiseen nappiin | S |
| 18 | Shift ei suodatettu, Shift+Space = eteenpäin | P | Shift+Space = taaksepäin | S |
| 19 | Pelkkä väri-koodaus pedagogiikan heatmapissa (`.hm`, P:166-180) ilman taulukkoversiota; legenda ja `title` kyllä | P (1.4.1 täyttyy legendalla; 1.1.1 `role=img` kuvaus yleinen) | `aria-describedby` tekstiin, joka luettelee rivit | S |
| 20 | Yksi esitys sisältää henkilökohtaisen sähköpostin ("(at)"-muodossa, kielitietoinen:~447) | P (ei saavutettavuus, tarkista tarkoituksellisuus) | – | – |

## 4. Ehdotus jaetuksi arkkitehtuuriksi

### 4.1 Nykytila build-puolella

- `scripts/build.py:66-67` kopioi koko `assets/shared/esitykset`-hakemiston `site/esitykset/`-hakemistoon sellaisenaan (copytree), ei generointia, ei mitään kokoamista.
- `scripts/deploy_site.py:38` hakee `hellsla.github.io`-viittaukset kaikista julkaistuista tekstitiedostoista (siis myös esityksistä); `deploy_site.py:168` ohittaa `esitykset`-hakemiston vain manifestitarkistuksessa.
- Testejä ei ole: `grep -rn esitykset scripts/ .github/` löytää vain build.py, deploy_site.py:168 ja test_offline.py:38,43 (poissulkevat). `ci_scope.py` ei mainitse esityksiä (luokittelee jaetuksi). QUALITY.md ei mainitse.
- `index.html` on käsin kirjoitettu 7 kohdan luettelo; uusi esitys vaatii käsin lisäyksen kahteen kieleen ja ikoniin.

### 4.2 Vaihtoehdot

**A. Yksi `kalvot.js`, moduuleina (suositus ydinosiltaan)**
Moduulit: `core` (dia/askel/hash), `kieli`, `lukutila`, `yleiskatsaus`, `muistiinpanot`, `ajastin`, `kosketus`. Ladataan yhtenä tiedostona (ei bundleria; ei frameworkia, offline, sopii CLAUDE.md:n staattisuuteen), ominaisuudet kytketään `data-`-attribuuteilla (`<html data-kalvot="notes timer">`), moduulit rekisteröityvät `window.kalvot.use(name, fn)`-rajapintaan, ja moottori julkaisee DOM-tapahtumat `kalvot:slide`, `kalvot:step`, `kalvot:lang` (P:n heatmap ja simulaatiodia sekä KT:n animaatiot voivat kuunnella).
- Plussat: ei rakennusvaihetta, käsin kirjoitettu HTML säilyy (kaikilla esityksillä on omaperäisiä SVG:itä ja CSS:ää, esim. tekoalyagentit.html:60-81), yksi paikka korjata luvun 3 viat 1, 2, 17, 18; helppo testata.
- Miinukset: tiedosto kasvaa (nyt 8,4 kB, arvio 20-25 kB; ei ongelma); P ja KT vaativat uudelleenkirjoituksen.
- P:n siirto: `data-steps` (heatmap) ja simulaatiokuvasarja muuttuvat `.f`-askeliksi ja `kalvot:step`-kuuntelijaksi; vaatii M-työn.
- KT:tä ei kannata pakottaa dioiksi: kohtaus on animoitu zoom-puu. Jaettavaksi: kieli, koko näyttö, näppäinsuodatus, tokenit, fontit, napit. Siis pieni `esitys-yhteinen.js` jonka K ja KT käyttävät (kieli + fs + keys + tokenit), ja KT jää omaksi tiedostokseen.

**B. Build-aikainen generointi (Python scripts/)**
Lähde (JSON/YAML/MD per esitys) -> HTML mallilla. Plussat: FI/EN kahdesta lähdetiedostosta (ei 400 `l-t`-paria käsin), katalogi ja muistiinpanot samasta lähteestä, lint valmiina. Miinukset: esitykset ovat visuaalisesti käsintehtyjä (SVG, CSS per esitys); malli-DSL rajaa suunnittelun tai kasvaa mahdottomaksi (L-XL), ja nykyinen build "kopioi sellaisenaan" on yksinkertaisuuden etu. Ei suositella kokonaisuudessaan.

**C. Hybridi (suositus)**: A (ajonaikainen moottori) + kevyt Python-**tarkistus ja katalogi** buildissa/CI:ssä, ei sisällön generointia:
- `scripts/esitykset.py`: lukee jokaisen `E/*.html`:n `<html data-fi-title data-en-title data-fi-description ...>` (jo olemassa, esim. kielitietoinen:2) ja **generoi `index.html`:n luettelon** (nyt käsin), tarkistaa että kaikki esitykset ovat katalogissa ja että `l-t`-parit ovat täydelliset;
- `test_esitykset.py` (luku 4.3).

### 4.3 Testit (ehdotus, M)

Staattiset: jokaisella `.slide`:llä otsikko tai `aria-label`; `<l-t lang="fi">` ja `<l-t lang="en">` samassa määrässä; `data-f`-ryhmät yhtenäisiä; kaikki `src`/`href` suhteelliset ja tiedostot olemassa; ei `http`-resursseja; jokainen esitys listattu indexissä; `img` jolla `alt`; tekstien `data-fi-*`/`data-en-*` -parit.
Selaimella (Playwright jo CI:ssä): jokainen esitys 1280x720 ja 390x844, FI ja EN, vaalea ja tumma: käy läpi kaikki diat ja askeleet näppäimillä; väite `slide.scrollWidth<=clientWidth && scrollHeight<=clientHeight` (leikkautumisen havaitseminen); pienin renderöity fontti >= raja; pyyhkäisytesti vierityskontrollin yli (korjauksen 1 regressio); iframe latautuu; konsolivirheet 0; mahdollinen axe-core vain CI:ssä (ei toimiteta sivustolle).
`ci_scope.py`: rivi `assets/shared/esitykset/**` -> ei oppituntisivuja, vain tämä testi.

### 4.4 Lukutila samasta HTML:stä

Kalvot.css:ssä on jo tarvittava asettelu: "Without JavaScript every slide is shown, one under another" (kalvot.css:4), ja `.js`-luokan puuttuessa `.f` näkyvät (`.js .f`, rivi 281). Siksi **lukutila = `.js`-luokan poisto + inertin/aria-hiddenin nollaus + `.bar` piiloon**. Kaksi toteutusvaihtoehtoa:
- **JS-luokka** (`html.read`, URL `?lukutila` tai `#lukutila`, toggle-nappi tai `L`): suositus. Pieni (S), toimii kaikilla esityksillä automaattisesti, jakaa linkin, myös tulostus ja ruudunlukija hyötyvät (kaikki dia luettavissa yhtenä sivuna, muistiinpanot `.notes` näkyviin dian alle).
- **CSS-only** (`:has(#lukutila:checked)` tai `:target`): ei vaadi JS:ää mutta rikkoo kun URL/hash on jo dian numero, ja kontrolli olisi piilotettava; ei suositella.
Huomioitava: `kalvot.js` asettaa `inert`/`aria-hidden` ja `.js`-luokka on asetettu `<head>`-skriptillä; lukutilassa nämä on nollattava; KT:lle vastine on tekstitranskripti (`a.say`-merkkijonot, 50 kpl, jo olemassa).

### 4.5 Dia- ja kohtausosoitteet

Nyt: numeerinen `#N` (kalvot.js:116, 119; P:243) ja KT:ssä ei mitään. Numerot rikkoutuvat kun diaa lisätään, eikä askel ole osoitettavissa. Ehdotus:
- `section.slide[id="agentti"]` + `#agentti`, `#agentti/3` (askel), numerot jäävät yhteensopiviksi (`#7`, `#7.3`); `hashchange` hoitaa jo (kalvot.js:116).
- Lisää `history.pushState` vain käyttäjän tahdosta (esim. `Shift+L` kopioi linkin) tai pidä replaceState (nykytila) jotta "takaisin" jää esityksestä pois.
- KT: `#kohtaus-jono`, `#kohtaus-jono/2` (`data-i` ja `order` olemassa, KT:522-525).
- Testi: jokainen dia-id uniikki.

### 4.6 Puhujan muistiinpanot: tekninen arvio ja suositus

Nykyinen data: ks. luku 5.

Vaihtoehdot:
1. **Samassa ikkunassa** (`N` näyttää `.notes`-alueen dian alla): offline, nolla riskiä, hyvä harjoitteluun ja puhelimelle, mutta yleisö näkee jos jaetaan koko ikkuna. M (S jos vain toggle).
2. **Toinen ikkuna** (`P` avaa `window.open(location.pathname+'?esittaja#N')` käyttäjän eleestä): sama HTML esittäjänäkymässä: nykyinen dia + seuraava dia (klooni `cloneNode`, iframe-dioissa paikanpitäjä) + muistiinpanot + ajastin; synkronointi **`BroadcastChannel('kalvot:'+location.pathname)`** (sama origin, ei palvelinta, offline, tuki kaikissa nykyselaimissa, Safari 15.4+), varalla `window.opener.postMessage` (sama origin tarkistus). Ei tallennusta (täyttää "nothing is stored"), ei verkkoa. L.
3. **Kaukosäädin puhelimesta**: vaatisi palvelimen tai WebRTC:n -> ei, rikkoo "staattinen, offline, ei seurantaa".

Riskit: popup-esto (avaa vain nappi/näppäin, ei automaattisesti); projektori ja toinen näyttö (Window Management API vain Chromium ja lupa; muuten käyttäjä vetää ikkunan, kerrotaan ohjeessa); tilan eroaminen kun toinen ikkuna ladataan uudelleen (`hello`-viesti, toinen vastaa nykytilalla); BroadcastChannel ei toimi `file://` luotettavasti (sivusto on https, ei ongelma); ajastin vain esittäjäikkunassa paikallisella kellolla (ei live-aluetta paitsi 10/5/1 min kynnyksillä, kuten FY9-koetilassa); esittäjänäkymä on myös saavutettava; muistiinpanot eivät saa vuotaa julkaistuun yleisönäkymään (`.notes{display:none}` pysyy yleisönäkymässä, esittäjänäkymässä `display:block`); tulostus "kalvot + muistiinpanot" erillisenä printtitilana.

**Suositus**: vaiheet: (1) muistiinpanot-moduuli `N` samassa ikkunassa + lukutila (S+S), (2) esittäjäikkuna BroadcastChannelilla + ajastin (L), (3) vasta jos tarvetta Window Management. Aloita vaiheesta 1 koska tekoalyagentit sisältää jo kaiken datan (luku 5). Tämä ei vaadi uutta käyttöliittymätekstiä sivuston oppitunneille (yleinen UI-linja koskee oppituntisivuja), mutta esityksen napit vaativat opettajan hyväksynnän normaalisti.

### 4.7 Suositeltu järjestys

1. Luvun 3 pienet korjaukset 1, 2, 5, 6, 17, 18 samassa PR:ssä (kalvot.js ja kalvot.css, S).
2. `test_esitykset.py` + `ci_scope.py`-rivi (M) ennen siirtoja, jotta uudelleenkirjoitus on turvattu.
3. `esitys-yhteinen`: kieli, fullscreen, näppäinsuodatus, tokenit, fontit; KT:n ja P:n tokenit ja näppäinsuodatus samoiksi (M).
4. P siirretään kalvot.js:n päälle (M); KT:lle viewBox-seuranta ja vierityksen korjaus (M).
5. Lukutila, hash-id:t (S+S), muistiinpanomoduuli (S), esittäjäikkuna (L).
6. `scripts/esitykset.py`: indexin generointi metatiedoista (S).

## 5. Puhujan muistiinpanot nykyisessä HTML:ssä

Haku: `notes|muistiinpano|puhuja|speaker|aside` kaikista esityksistä.

- **tekoalyagentit.html**: **18 `<aside class="notes">`**, yksi per dia (jokaisella 18 diasta tasan yksi, tarkistettu sektioittain), rakenne `<l-t lang="fi">..</l-t><l-t lang="en">..</l-t>`, kaikki 18 sisältävät sekä FI että EN. Rivit 102, 118, 141, 164, 185, 205, 223, 245, 265, 294, 313, 338, 355, 381, 402, 424, 438, 453. Suomenkielistä tekstiä yhteensä 490 sanaa (7-39 sanaa per dia, keskimäärin 27). Sisältö: kulkulanka, mitä seuraavalla askeleella tapahtuu ("Napsauta alhaalta ylöspäin..."), huomio seuraavaa kalvoa varten. CSS: `.notes{display:none}` (tekoalyagentit.html:85), eli näkymättömiä myös apuvälineille ja tulosteelle; mikään koodi ei näytä niitä. `aside` ilman `aria-label`ia (jos näytetään, tarvitsee nimen).
- **kielitietoinen-fysiikan-opetus**: ei puhujan muistiinpanoja (haku löytää vain dian otsikon "Muistiinpanot", joka on opiskelijoiden muistiinpanojen opetus, ei puhujan).
- **flare, kiviruukin-lukion-painotus, reflective-education-in-the-ai-era**: 0 muistiinpanoa.
- **ruukkilabran-pedagogiikka**: 0. Sen sijaan jokaisella dialla on kehysviite ("Viitekehys: ...", `FW`-taulukko P:~224) ja lähderivi alalaidassa (`SRC`), jotka ovat luonteeltaan esittäjätietoa, mutta eivät muistiinpanoja.
- **kehitystyon-organisointi**: ei `notes`-elementtejä, mutta **50 `a.say(...)`-kutsua** ja kolme `say=[...]`-taulukkoa (KT:~595-650), jotka toimivat kerronnan tekstinä kuvan alla (`#capP`), käännöksineen 130+ sanakirjarivinä (KT:485-512). Tämä on käytännössä valmis käsikirjoitus ja transkriptiotekstin pohja.
- Yhteenveto: muistiinpanoja on yhdessä esityksessä seitsemästä (18 dia, FI+EN); kaikki muut tarvitsisivat kirjoittaa alusta. Rakenne `aside.notes > l-t` kannattaa vakiinnuttaa mallina ja lisätä testiin ("jokaisella diasta muistiinpano" vain jos esitys on ilmoittanut `data-kalvot="notes"`).

## 6. Mitä en tehnyt / epävarmuudet

- Ei laitetestiä (kosketus, iOS, ruudunlukija). Pyyhkäysristiriita ja iframe-fokus ovat koodista johdettuja; vahvista Chrome Androidilla ja iOS Safarilla.
- Kontrastit on laskettu CSS-tokeneista; mockup-komponenttien (`.quiz`, `.gptm`) tarkoituksellisia kovakoodattuja värejä ei arvioitu täysimittaisesti.
- Tulostuksen tumma tila: en varmistanut miten selaimet käsittelevät `prefers-color-scheme` printissä; korjaus (vaaleat tokenit printissä) on turvallinen joka tapauksessa.
- Kuvakaappaukset: /tmp/claude-0/s/474960720981/scratchpad/s7.png, kt.png, k7_820.png, k7_1280.png, kv9_390.png.
