# 75.H: TSC:n yritysesimerkkikorttien kuvitus, vaihe 1 (8 kaaviota)

Opettaja 2026-12-13 "Joo". Kuvat ovat opettajan hyväksyttävänä: **hyväksytty: B 390** (`docs/hyvaksynnat.md`, opettajan "Hyväksyn" 2026-12-13). `approve-figures` ja `round.py --finish` eivät koske jaksojen kuvia (ne toimivat vain oppitunneille, `content/fi/<id>/`; "no lesson folder for 'transatlantic'"), joten kuvilla ei ole kirjattavaa hyväksyntätiedostoa; hyväksyntä on B-rivi.

Kuvat: `jaksot/transatlantic/kuvat/case-<yritys>.svg`, `kuva`-lohkot `case-<yritys>-fig` (size small) kunkin kortin jälkeen sivulla Mission Projects. Oma piirretty kaavio per kortti; ei logoja, yritysten kuvia eikä valokuvia; tyyli kuten `proj-*.svg`; ainoat merkinnät ovat Astroscalen LaTeX-arvot 50 m ja 15 m (piirretty mittakaavassa keskenään).

| Kortti | Kaavio |
|---|---|
| ICEYE | SAR-satelliitti kuvaa saman kohdan useasta radan pisteestä (kaavio, ei mittakaavassa; säde osoittaa todellisuudessa sivulle) |
| SpaceX | ensimmäinen vaihe laskeutuu jaloilleen laskeutumisalustalle |
| SpinLaunch | varsi pyörittää kappaletta ja vapautus tangentin suuntaan (yleinen malli, ei yrityksen laitetta) |
| Isar | yleinen kaksivaiheinen kantoraketti, vaiheiden erotus, kuusi CubeSatia |
| Varda | kapseli paluussa: lämpökilpi eteenpäin, laskuvarjo |
| Rocket Lab | lohkokaavio: akku, kaksi sähkömoottoria, kaksi pumppua, tankit, moottori |
| Astroscale | etäisyysportaat 50 m ja 15 m (vain vahvistetut) |
| Kuva Space | hyperspektrikuvauksen periaate: valo jaetaan kapeisiin kaistoihin, kaista-käyrä |

Kielet: TSC-sivut ovat vain englanniksi (`english_only`), joten alt-teksti ja kuvateksti ovat yhdet, ja ne näkyvät samoina fi- ja fi-easy-sivuilla. Ei uutta käyttöliittymätekstiä.

Katselmoinnit (kevyet): `katselmointi-tiede.md`, `katselmointi-pedagogiikka.md`, `katselmointi-visuaalinen.md`. Ensimmäisellä kierroksella tiede ja pedagogiikka löysivät virheitä (ICEYE-geometria, SpaceX-polku, Rocket Labin yksi pumppu ja suppeneva suutin, SpinLaunchin vapautussuunta, Vardan kilven suunta, Kuvan alt-teksti); kaikki korjattu, ja korjausten jälkeen ajettiin delta-uusintakatselmoinnit (tiede, pedagogiikka, visuaalinen; osio "Delta 2026-12-13" kunkin tiedoston lopussa): PASS, ei vaadittuja korjauksia. Delta-kierroksen jälkeen vielä yksi kosmeettinen muutos: Rocket Labin molemmat tankit valkoisiksi (värit eivät merkinneet mitään). Pedagogiikan valinnaiset huomiot (Kuvan kaavion akselit, SpaceXin vaihe (a)-kysymykseen) jätetty tekemättä.

Ennen/jälkeen: `cases-360-ennen.png`/`-jalkeen.png`, `cases-1280-ennen.png`/`-jalkeen.png` (korttiosio, kuvat poistettu/mukana; otettu rakennetusta `site/`-sivusta), `kaaviot-360.png`, `kaaviot-1280.png` (kaikki 8 kuvaa). 360 px: ei vaakavieritystä. Testit: `test_jaksot.py`, `test_tsc_projects.py`, `check_tsc_links.py` OK.
