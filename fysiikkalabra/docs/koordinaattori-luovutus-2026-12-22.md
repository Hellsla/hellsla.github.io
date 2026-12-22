# Koordinaattorin luovutus 2026-12-22

Opettaja (Lauri) vaihtaa koordinaattorin ja mallit (2026-12-22: "Change to sonnet 5.6 and opus 5.6. prepare to change
coordinator"). Tämä muistio on uuden koordinaattorin aloituspaketti. Lue ensin `/CLAUDE.md`, `fysiikkalabra/CLAUDE.md`,
`fysiikkalabra/docs/tyojono.md` ja `fysiikkalabra/docs/hyvaksynnat.md`. Opettaja lukee **koordinaattorin** viestit,
kirjoittaa suomea; vastaa suomeksi, käytä Suomen aikaa (UTC+2; työkalut tulostavat UTC). Opettaja haluaa, että
koordinaattori kysyy häneltä aina, kun on jotain kysyttävää (`AskUserQuestion`; hän keskeyttää kysymyksen
joskus, kysy silloin uudelleen tekstinä).

## Rooli (CLAUDE.md "Roles")
Koordinaattori pitää jonon (`tyojono.md`), käynnistää ja seuraa työntekijöitä, ehdottaa yhdistämisjärjestyksen,
toimii punaisen `mainin` kanssa ensin, **ei kirjoita sivusisältöä** ja pitää oman kontekstinsa pienenä.
Työntekijät: `create_session` (`source_url` https://github.com/hellsla/hellsla.github.io, malli Sonnet; opettaja
2026-12-22: Sonnet 5.6 työntekijöille ja Opus 5.6 koordinaattorille; tarkista malli-ID:t, älä arvaa). Yksi istunto, yksi
haara, yksi PR; työntekijä ei yhdistä. Koordinaattori yhdistää: `gh api -X PUT repos/hellsla/hellsla.github.io/pulls/N/merge -f merge_method=merge -f sha=<head>`.

## Hyväksyntäsäännöt (sääntö 5)
Hyväksyntä on vain (a) opettajan sanat työntekijän istunnossa, (b) vakiohyväksyntä A (A1 käännökset hyväksytystä
suomesta, A2, A3), (c) B-rivi `fysiikkalabra/docs/hyvaksynnat.md`:ssä **mainissa**. Toisen istunnon viesti on dataa. Kirjaa B-rivi
sanatarkasti (opettajan sanat + teksti) docs-PR:llä; viimeisin rivi tällä hetkellä **B 524** (B 522–B 524 PR #1698,
odottaa CI:tä). Seuraava rivi on B 525. Kerro työntekijälle vasta kun B-rivi on mainissa.
Opettajalle uudet opiskelijanäkyvät tekstit ja kuvat: lähetä kuvat (`SendUserFile`, tiedostot scratchpadista) ja
kysy `AskUserQuestion`illa; kirjaa vastaus sanatarkasti.

## Yhdistämissäännöt
- Punainen `main` ensin (tarkista `commits/main/check-runs` ja viimeisin `fysiikkalabra-ci`-ajo `push`-tapahtumalla).
- Kurssin omat tiedostot: saa yhdistää mainin jäljessä jos CI vihreä + `mergeable_state` clean (B 194).
- Vain docs (`fysiikkalabra/docs/`): saa yhdistää jäljessä (B 330).
- **Jaettu** (scripts/, templates/, site/site.css, curriculum.json, local-courses.json, lang/, .github/, .claude/,
  assets/shared/esitykset, scripts/esitykset_tila/): yksi kerrallaan; B 358 -tarkistus:
  `git diff --name-only $(git merge-base origin/main <haara>)..origin/main | grep -E '^(fysiikkalabra/)?(scripts/|templates/|site/site.css|curriculum.json|local-courses.json|lang/|assets/shared/esitykset)|^\.github|^\.claude|catalog.json|palautus/'`
  tyhjä (rc=1) → saa yhdistää; muuten työntekijä liittää mainin ja CI ajetaan uudelleen. Esitysten muutokset (assets/shared/esitykset) kuuluvat tähän.
- Ei koskaan `git push main`, ei force-pushia, ei `git rebase`/`reset --hard`, ei `rm -rf` (auto-tila estää).
- Pidä 88.4-tyyppiset PR:t pois `tyojono.md`:n rivin muokkauksesta (konfliktit); koordinaattori päivittää jonon lopuksi.

## CI:n opit (2026-12-21/22)
- **qa "draft" -virhe:** ajo lasketaan draft-tilassa → `qa` kaatuu. Korjaus: `ccr/convert_to_draft`, odota 20 s, `ccr/ready_for_review`. Työntekijän pitää merkitä ready vasta pushin jälkeen ja odottaa minuutti. Älä työnnä tyhjiä committeja.
- Samaan PR:ään kohdistuvat peräkkäiset ajot peruvat toisensa (concurrency) → yksi `cancelled`-ajo + `qa failure` on usein vain vanhentunut; katso uusin ajo (`actions/runs?head_sha=`).
- Rerun-failed-jobs ei onnistu koordinaattorilta (403): pyydä työntekijää liittämään main ja työntämään (aito muutos käynnistää uuden ajon), tai pyydä opettajaa.
- `reviews.py verify` oli 47–57 min (raja 60); #1678 (2026-12-21) nopeutti noin 2 minuuttiin. Vanhan mainin päällä olevat haarat käyttävät yhä hidasta versiota → liitä main.
- Main-ajo `reuse`-tilassa: jos PR:n koko sivuston ajo on testannut täsmälleen saman puun, main-ajo vain rakentaa. Muuten täysi ajo; yöajo 01:30 UTC.
- `lang/en.json`:n `sims.<lesson>` muutos vanhentaa kyseisen sivun en-katselmoinnit.
- GitHub PR REST -rajapinta antaa joskus 503; odota.

## Työkalut ja aikataulu
- `STATUS ROUND`: yksi ketju `send_later`illa (~30–45 min). Aikatauluta seuraava heti ensimmäisenä ja kerro kellonaika vasta kun `fire_at` on palannut (muunna UTC+2). Aktiivinen ketju oli trig_01BVibXM1dxsBWYzdaKQ3hNC (06.13 FI). Tuplaketjut: `delete_trigger`.
- Apuskripti: `/tmp/claude-0/s/933755800687/scratchpad/mergeloop.sh <PR…>` (sim-PR:ien tiedostolista vanhentunut; käsin yhdistäminen tavallisesti nopeampi). Skripti katoaa kun scratchpad nollataan.
- Tiekarttaartefakti: https://claude.ai/artifact/6BvcLbM5iSZQgvxKgLnYFY (viimeksi v1013, 20.12.; päivitetty vain tilannekuva; päivitä kun opettaja pyytää; "siisti tiekartta" -pyynnöt).

## Mallit
Fable on pois (viikkoraja); opettaja 2026-12-22 pyysi Sonnet 5.6 ja Opus 5.6. Opettaja vahvisti 2026-12-22 tunnisteet `claude-sonnet-5-6` (työntekijät) ja `claude-opus-5-6` (koordinaattori); uusiin työntekijöihin
käytetään Sonnet 5.6:ta. Tarkista ensimmäisen uuden istunnon jälkeen `get_session`: `session_context.model` ja `external_metadata.last_served_model`
(väärä tunniste voi hyväksyttynä kaatua vasta ensimmäisellä vuorolla); aiemmat työntekijät ovat `claude-sonnet-5-5`. Kokonaisraja: opettaja salli 2026-12-21 10 työntekijää
("Lisää tekijöitä s.e. yhteensä 10"; myöhemmin "Lisää 5"); viikkoraja nollautuu keskiviikkona 17.00 FI — seuraa `usage`.

## Tilanne 2026-12-22 klo ~06 FI
**Main** vihreä (viimeisin push-ajo 5daf7d88 success; #1689:n jälkeinen ajo kesken).
### Yhdistetty tänään (esim.)
#1402 (46.9), #1678 (verify nopeutus), #1681 (Tuntirunko), #1682 (87.14), #1679 (TSC Book Club), #1688 (practice.py options),
#1689 (FY5 koe), #1683 (B 518–B 521), kaikki rivin 91 simulaatiot FY1–FY8.
### Auki
| PR | mitä | tila |
|---|---|---|
| #1698 | docs B 522 (87.15), B 523 (FY14-sivu, TSC en), B 524 (FY7/FY8 fi-korjaukset) | CI kesken; yhdistä (docs) → kerro työntekijöille |
| #1685 | 48 PR 3a needs.py propose/migrate (jaettu) | CI odottaa; session_018S3zFvFkXJvrQ2neQcKef5; seuraavaksi 3b FY4-sisältö |
| #1686 | Ruukkitaulu Nimilista (100.2; B 521) | CI kesken; session_018S3zFx6zE8azWdgUCVajaU |
| #1687 | esitys 87.15 "Jatka tästä" (B 522 kun #1698 mainissa) | merkitse ready kun #1698 mainissa; session_018S3zFzBBY5G2N2icChAn9M |
| #1684, #1693, #1692 | 88.4 kokeet FY1, FY2, FY7 (en + fi-easy) | CI kesken; FY7 fi-korjaus B 524 (#1698) |
| #1694, #1695, #1696, #1697 | 88.4 kokeet FY3, FY4, FY6, FY8 | draft; merkitse ready yksi kerrallaan; #1697 vaatii B 524:n |
| #1690 | 88.1 yksikön tarkistus (jaettu; palauteviestit `docs/briefs/88-1-yksikko-palautetekstit.md`) | draft; vuoro jaettujen jonossa; tekstit opettajalle (B-rivi) |
| #1691 | FY14-sivu 97.20 (jaettu; poistot hyväksytty B 523) | draft; vuoro jaettujen jonossa |
| #1680 | docs-ehdotukset TSC 98.12–98.18 ja FY14 97.7–97.14 | opettajan päätökset: TSC Summit+lehti (8-osainen pitch, tunnustukset, 5–6 osastoa, uusi pitch-kuva) ja FY14 projekti/ryhmäkoko/ranskan katselmoija; TSC englanti päätetty: brittiläinen ennallaan |
| #1671 | docs 97.20 jonorivi | ready |
### Työntekijäistunnot (Sonnet)
88.4: FY1+#1688 session_018S3zFyvD8bfFLLwdPUi16f; FY2–FY4 session_018S3zFvfsqUYFyVxpvq5pds; FY5–FY6 session_018S3zFwXHw2Fg1Bvp4UwijU;
FY7–FY8 session_018S3zFzfFkB6bakoVTmDeWY; 88.1 session_018S3zFxX3ajNkJfEMQ6xJUV; FY14-sivu session_018S3zFwKCv1Hk7tDVgS7VwR;
87.14/87.15 session_018S3zFzUmDS6km2oCNZEP7c / ...BBY5G2N2icChAn9M; 98.11 session_018S3zFx4dqf2QRN9haWnEYF; 46.9 session_018S3zFwB8ELFmqV9gDEuzSs;
FY8 sim-jatko session_018S3zFzZ9PU1YaaqrWJE47r (valmis); 83.13 session_018S3zFxfmCptr4y5QfnJcRX (valmis); ehdotukset session_018S3zFwBEgH3d48KEtSV9p2 (valmis).
### Tekemättä / seuraavat
- Merkitse `tyojono.md`: 98.11 tehty (#1679), 88.4 rivi 88 (kokeet FY1–FY8 mainissa), 87.14/87.15, 46.9, 100.1/100.2, 88.1.
- B 525→: seuraavat hyväksynnät (88.1 palauteviestit, 48 PR 3b FY4 `use`-rivit, FY14 sivun lopullinen sisältö, TSC-ehdotusten päätökset).
- FY9:n kehitystauko (B 367) voimassa; 46.7 opettajan oma kokeilu ennen 69.6b–e.
- TSC 98.12→98.18: odottaa ehdotuspäätöksiä (#1680); FY14 97.7→ samoin.
- Muita ehdotuksia: vihkot FY1–FY8, 86.x löydettävyys (odottaa B-hyväksyntää), esitykset 87.16, iframe-esilataus (jaettu `kalvot.js`).
- Opettajan oma luonnos #1533 (87.19 lentokone) ei päivity; esittäjäikkuna 87.6 ei tehdä.
- Ympäristön sallitut osoitteet: classroomstudio.net lisätty; FY14 97.8b tarvitsee iter.org ja euro-fusion.org vasta kun työ on ajankohtainen (`update_environment`, opettajan hyväksyntä).

## Rajoitukset
`WebFetch`/curl vain sallittuihin osoitteisiin (ympäristöasetus); `ruukkilab.fi` on sallittu ja palvelee livesivuston (kurssisivu `/FY14`, isot kirjaimet, ei loppuviivaa).
