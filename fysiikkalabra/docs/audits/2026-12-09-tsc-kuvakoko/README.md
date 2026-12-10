# TSC:n kuvien koko, ennen ja jälkeen (71.7a, B 348)

Opettaja 2026-12-09: "TSC kuvat saisivat olla pienempiä, kuvia saisi olla enemmän". Tämä PR lisää jakson `kuva`-lohkoon
valinnaisen `size`-arvon (`small` enintään 22,5 rem eli 360 px, `medium` enintään 32 rem, `default` = ennallaan; puhelimella
koko leveys; ei yhdessä `wide`:n kanssa) ja asettaa TSC:n 13 nykyistä kuvaa pienemmiksi: valokuvat ja yksinkertaiset
kuvat `small`, kuvat joissa on tekstiä tai kaavio `medium`. Uusia kuvia ei lisätty (71.7b).

Kuvat: `mission-control-{390,1280}-{ennen,jalkeen}.jpg` (sivu TSC / Mission Control) ja
`lesson-2-{390,1280}-{ennen,jalkeen}.jpg` (oppitunti 2). Koko sivun kuvakaappaukset.

Huomio: puhelimella (390 px) sisältöleveys on 358 px, joten `small` (360 px) ei muuta kuvan kokoa; Mission Controlin
390 px:n ennen- ja jälkeen-kuvat ovat siksi samat (sivun korkeus 7 194 px molemmissa). Muutos näkyy 768 px:stä ylöspäin
(1280 px: kuvat 736 px → 360 px, sivu 5 636 → 4 756 px). "Ennen" on sama rakennettu sivu ilman `kr-fig-small`/`-medium`-luokkia
(oletusrenderöinti on täsmälleen ennallaan).
