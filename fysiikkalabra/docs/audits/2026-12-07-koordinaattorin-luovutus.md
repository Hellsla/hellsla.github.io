# Koordinaattorin luovutus 2026-12-07 (klo 11.30 Suomen aikaa)

Vanha koordinaattori: session_018S3zFwRMk5kLRdH1HcPCbj (konteksti kasvanut suureksi; opettaja pyysi vaihtoa: "kyllä").
Uusi koordinaattori aloittaa tästä. Lue ensin `/CLAUDE.md` (roolit ja säännöt 1–7) ja `fysiikkalabra/CLAUDE.md`; tämä muistio kertoo vain tilan ja opitut käytännöt.

## Mistä tila löytyy
- Jono: `fysiikkalabra/docs/tyojono.md` (avoin työ; merkintä `Varattu: <branch>` = otettu).
- Opettajan päätökset sanatarkasti: `fysiikkalabra/docs/hyvaksynnat.md` (B-rivit, viimeksi B 306; B 307 #1161:ssä).
- Tiekartta: artifact https://claude.ai/artifact/6BvcLbM5iSZQgvxKgLnYFY (päivitettävä aina tilanteen muuttuessa ja jokaisella tilannepäivityksellä; lue `Artifact read` ja julkaise uudelleen samalla `url`:lla `edits`-muutoksilla; lähdetiedosto oli vanhan koordinaattorin scratchpadissa, joten luo oma kopio luetusta HTML:stä).
- Aiemmat päätösloki: `docs/audits/2026-12-05-koordinaattorin-yopaatokset.md` (yövaltuutus B 281; ei enää voimassa, opettaja on hereillä).

## Opettaja ja viestintä
- **Ajat vain Suomen aikana** (UTC+2), ei UTC:tä viesteissä eikä ajastuksissa (opettaja 2026-12-08).
- **Kysymykset lyhyesti**: numeroituna, suositus ensin, kuvat mukana suoraan keskusteluun (`SendUserFile`), ei pelkkiä polkuja (opettaja 2026-12-08: "anna kuvat tässä", "LYHYESTI").
- **Tiekartta** (artifact 6BvcLbM5iSZQgvxKgLnYFY) päivitetään jokaisen PR-erän jälkeen ja kun opettaja pyytää.
- **Työntekijän session luonti**: liitä repo `source_url`:lla (`https://github.com/hellsla/hellsla.github.io`), muuten työntekijä ei saa reposia.
- Suomeksi. Numeroidut kysymykset vaihtoehtoineen ja suosituksineen. Opettaja vastaa lyhyesti ("kyllä", "suosituksin", "A").
- Opettaja haluaa KUVAT hyväksyttäväksi (`SendUserFile`, kuvat scratchpadiin haaran tiedostoista: `git show origin/<haara>:<polku> > tiedosto`) ja tilannepäivityksen sekä tiekartan päivityksen ~25–30 min välein (kiinteä ajastus: `send_later` 25 min; `ScheduleWakeup` heräsi usein myöhässä, älä luota siihen).
- Hyväksyntä kirjataan B-riviin sanatarkasti (`hyvaksynnat.md`, md-PR omalta haaralta `ccr-f7abda7e-h4pig6`), ja vasta sen jälkeen työ yhdistetään. Tulkinnat merkitään B-riviin näkyviin. Työntekijöiden istunnoissa luokittelija estää hyväksyntärivien kirjoittamisen (teacher-figures.tsv, approve-text); silloin opettaja valitsee, että KOORDINAATTORI kirjaa sen (tehty #1155:lle; toimi: `git worktree add --detach <scratch>/wt origin/<haara>`, aja `python3 scripts/reviews.py approve-figures <id…>` ja `carry-item unit <id> [--lang en|fi-easy]`, commit ja push `HEAD:<haara>`).

## Tekniset rajoitukset
- Vain `gh api` REST (ei GraphQL, ei `gh pr`). Draft → valmis: `-X POST repos/Hellsla/hellsla.github.io/pulls/N/ccr/ready_for_review`. Yhdistä: `-X PUT .../pulls/N/merge -f merge_method=merge -f sha=<koko 40 merkkiä>`; tarkista ja yhdistä eri komennoissa. Ei työnkulun käynnistystä (403), ei checkien kirjoitusta, ei pushia mainiin, ei force-pushia.
- Työntö vain omalle haaralle `ccr-f7abda7e-h4pig6` (poikkeus: opettajan erikseen sallima hyväksyntäcommit työntekijän haaraan). Stop-hook vaatii pushaamaan sitoutumattomat muutokset; siksi B-rivit tulevat usein samaan md-PR:ään.
- CI-jono on pitkä: jokainen push käynnistää ajon alusta; älä työnnä PR-haaroihin turhaan. Mainin ajo keskeytyy uudella yhdistämisellä, joten yhdistä md-PR:t vasta kun jaetun muutoksen julkaisu on valmis.
- Yhdistämisjärjestys: jaetut muutokset (scripts/, templates/, site.css, lang/, curriculum.json, local-courses.json, `.github/`, `.claude/`) yksin ja ensin, 0 jäljessä; md/docs-PR:t ja pelkät omat kurssitiedostot saa yhdistää jäljessäkin kun CI vihreä ja ei ristiriitaa. Seuraava jaettu PR jää 1 jälkeen → tekijä yhdistää mainin → uusi CI.
- Ei koskaan: kopioi YTL/YO-tehtäviä, lisää opettajan YO-PDF:iä gitiin, uusia UI-tekstejä ilman lupaa, sulje PR:ää ilman opettajan lupaa.
- Opettaja ajaa käsin työnkulut Actions-sivulta (esim. `tarjoukset`, koko sivuston `fysiikkalabra-ci`).

## Tila 7.12. klo ~11.30 Suomen aikaa
Verkossa (ruukkilab.fi): uusi bento-etusivu (1a, 1b, 48 px ikonit, vihreä painike ja palkit), esitykset-ikonit ja koko näytön tila, avauskuvien tausta, FY1:n suuruusluokkatehtävät ja kuvavaihtoehdot, FY9:n tunnistuskaavion pilotti (fy9-kaasut, fy9-liike), FY9:n harjoituskokeen induktiotehtävä, yöajon layout-korjaus (#1156), vihkot (58 PDF, vanhat kannet).

Avoimet PR:t:
- **#1161** hyvaksynnat B 307 (kansikuvat hyväksytty): CI käynnissä → yhdistä vihreänä, kerro #1158:n tekijälle.
- **#1158** 65.1 vihkojen kansikuvitus (jaettu: print_book.py + assets/shared/vihkokuvitus/, 29 kantta tuotannossa; B 293, 295, 307). Tekijä session_018S3zFvxdu831bxjmeGrivj. Yhdistä YKSIN kun B 307 mainissa ja CI vihreä, 0 jäljessä. Sen jälkeen 65.2: vihkojen 58 PDF:n uudelleenrakennus omana PR:nä (Sonnet-tekijä; ~80 MB, `booklets/`, koko sivuston rakennus); julkaisun jälkeen kerro opettajalle kuvilla (PDF:n 1. sivu `pdftoppm -f 1 -l 1 -r 60 -png`).
- **#1159** 63.3 FY7:n yo-tehtävät fy9-magnetismi-valo s10–s16 (B 306 hyväksytty). Tekijä session_018S3zFycdhodCq7td9TQMYt. CI punainen koska yksikön katselmoinnit stale (9 raporttia; yksikkö draft). Ratkaisu: koordinaattori ajaa `approve-text fy9-magnetismi-valo` (fi, en, fi-easy; `--source "B 306: tehtävät s10–s16, 'Hyväksyn'"`) + siirtää tekijän `sovella/review/*-new.md` kanonisiksi (`review/`, oikeat SCOPE-rivit) + `reviews.py verify` (taustalla, kestää >2 min) + `units.py status`; ODOTTAA opettajan lupaa ("Kyllä, kirjaa FY7-tehtävien hyväksyntä sinä"), jonka pyysin; jos lupa tulee, tee kuten #1155:lle. Täyttä uudelleenkatselmointia EI ajeta (budjetti); jos carry kieltäytyy, kysy opettajalta.

Tarjousapuri (#1139) on yhdistetty, mutta sivu `ruukkilab.fi/tarjoukset/` on 404, koska vanha julkaisu pyyhki sen; palaa ajastetulla ajolla (03.23 UTC) tai kun opettaja ajaa `tarjoukset`-työnkulun käsin. Tekijäistunto session_018S3zFxTegKg121rScapK8C on opettajan oma (tuotelinkit, hakusanat: opettajan sisältöä); sen ajastettu tarkistus trig_01FSHu3tUCp6GVKnk2uuXpZW.

Jonossa (ei aloitettu; aloita opettajan sanasta): 67.2–67.3 (FY9:n tunnistuskaavion loput 12 jaksoa, vain pilotin jälkeen), 68 (FY9.html-kurssisivun selkeys, selvitys), 63.4 FY8 yo-tehtävät, 63.5 FY9:n jako, 61.2→ kuvavaihtoehdot muille kursseille (FY4, FY7, FY5…), 66.2→ Bento-uudistuksen jatkovaiheet, 50.2 itsearviointi, 52/53/58 (mittausdata, sim-auditointi, kehityskierros K1–K10), 45 vihkojen rakenne/jäädytys, YO-hakemisto.

Pieniä huomioita: kuvavaihtoehtojen ruudukossa tyhjä solu 1280 px:llä ja palautteen venyttämä kortti (jaettu komponentti, ei korjattu); 45 rasteriavauskuvaa jäi ennalleen (mitattu: ei laatikkoa); #1155:n PR-otsikossa jäi `[odottaa hyväksyntää]`-jäänne (merkityksetön).

## Ajastukset (siirrä uuteen koordinaattoriin)
- `send_later` 25 min välein: "STATUS ROUND": kello, avoimet PR:t, main CI/deploy, tiekartta, suomenkielinen tilanne opettajalle. Vanhan koordinaattorin ajastus trig_01DN7GHGw25YSPoc6JtJBsZM (yhdistä #1161 ja #1158, 09.38 UTC) ja mahdolliset seuraavat tuhotaan/ohitetaan kun uusi on vahvistanut.
