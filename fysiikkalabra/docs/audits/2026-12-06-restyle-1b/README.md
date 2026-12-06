# Restyle 1b: etusivun edistyminen, kuvat

Työjono 66.1b (B 287, `docs/audits/2026-12-06-restyle-vaihe0.md`, PR #1149). Kuvat on otettu rakennetusta `site/`sta
koko sivun korkeudelta, vaalea teema. Nimi: `<before|after>-<kieli>-<leveys>-<tila>.png`.

Tilat (selaimen omat tietueet, joita etusivu vain lukee):
- `tyhja`: mitään ei ole aloitettu. Iso laatta: "FY1 · Luku 1", luvun otsikko ja painike Aloita.
- `kesken`: FY1 tehty kokonaan, FY5:n luvut 1–3 tehty, luku 4 auki vaiheessa 4/7. Iso laatta: "Olet tässä: FY5 · Luku 4",
  otsikko, vaihepalkki ja "vaihe 4/7 Teoria", Jatka ja Tyhjennä. FY1-laatassa ruksi ja "Tehty", FY5-laatassa palkki ja
  "3/17 lukua"; muissa ei mitään (K4).
- `moduuli-valmis`: FY1 ja FY5 tehty. Iso laatta tarjoaa seuraavan tekemättömän luvun.
- `kaikki-valmiit`: FY1–FY8 tehty. Jokaisessa moduulilaatassa ruksi ja "Tehty"; iso laatta tarjoaa seuraavan
  tekemättömän (FY9:n ensimmäinen yksikkö).

Ennen (`main` 6b9e4dbb, vaihe 1a): fi 1280 ja 360, en 360, fi-easy 360; tilat `tyhja` ja `kesken` (vanha Jatka-rivi).
Jälkeen: fi 1280 ja 360 kaikki neljä tilaa; en 360 ja fi-easy 360 tilat `tyhja` ja `kesken`.

Uudet tekstit (B 287, vain nämä): "Olet tässä:" / "You are here:", "Aloita" / "Start", "%n/%of lukua" /
"%n/%of chapters" (en yksi luku: "chapter"), "Tehty" / "Done"; fi-easy kuten fi. Painike: valkoinen teksti
`--copper-ink`-pohjalla, mitattu kontrasti 5,9:1 (`test_jatka.py`). Palkin väri `--copper`.
