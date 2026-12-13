# D0 v2: järvikuvan ehdotus, kaksi ilmettä (85.2, vain docs)

v2 (opettaja katsoi v1:n: "ei kovin houkutteleva"; koordinaattori 2026-12-13): vesi ei ole enää yksi sininen lohko vaan järven poikkileikkaus kaltevine rantoineen; isompi metsäinen ranta (männyt rannoilla, kaukana pienempiä), kolme kukkulakerrosta, valonsäteet veteen, pinnan väreet, enemmän kiviä ja vesikasveja, isompi poiju, pilviä (ja kesällä aurinko). Fysiikka, asteikko, kaapeli, katkoviiva ja lukema ennallaan. **Kaksi ilmettä:** `kesa` (kirkas kesäjärvi) ja `syksy` (tyyni syyskuun järvi: vaaleampi taivas, harmaampi vesi, koivut keltaisina, kukkuloiden peilikuva himmeästi vedessä).

Staattinen ehdotus etusivun paine-kokeen kuvaksi; **ei koodia sivustoon**. Opettaja hyväksyy kuvan ja kuvasanaston ennen PR D:tä.

- Kuvat: `kuvaehdotus-<kesa|syksy>-1280.png` (leveä 740 × 280, näytetty 742 px:n leveydellä; syvyydet 0, 10, 20 m) ja `kuvaehdotus-<kesa|syksy>-360.png` (kapea 360 × 360, mobiili). Aiemmat v1-kuvat on korvattu.
- Lähde: `lake.py` (generaattori; luo `lake-<ilme>-<wide|tall>-<h>.svg` ja katselusivut `sheet-<ilme>-<leveys>.html`). PR D:n oikea generaattori on `scripts/home_experiment.py`.
- Fysiikka: p = 101 kPa + 1000 kg/m³ · 9,81 m/s² · h, kokonaisluvuin (`101000 + 4905·n` Pa, n = puolimetrit); 0 → 101, 10 → 199, 20 → 297 kPa (testattu `assert`illa myös 5 → 150 ja 15 → 248).
- Geometria (leveä): pinta y = 84, 8,5 px/m, anturin keskipiste y = 84 + 8,5·h, asteikko 0 / 10 / 20 m (tikut 5 m välein), katkoviiva ja kaapeli anturin keskipisteestä.
- Kuvasanasto: taivas (ICE→GLASS), pilvi, kaksi kukkulakerrosta, männikkö, vesi (WATER_LIGHT→WATER, tummuu syvyyden mukana), hiekkapohja, kivet (IRON/ALU), vesikasvit (GOOD), oranssi poiju ja anturi (`--fig-heat`), asteikkopaneeli (PAPER), lukema tummassa pillerissä (päätös 4).
- Liike (päätös 6, SVG:ssä mukana): poijun hidas keinunta (8 s) ja pilvien ajelehtiminen (120 s) CSS:llä; `prefers-reduced-motion` pysäyttää. Kaapelin yläpää, anturi, viiva, asteikko ja lukema eivät liiku itsestään.
- Tunnetut kohdat: 0 m:ssä anturi on pinnalla ja peittää poijun alareunan (fysikaalisesti oikein: mittauspiste on pinnalla); pilleri ei mene pinnan yläpuolelle. Veden värit ovat luvun `hero`-kuvan palettia; metsän, kukkuloiden, rannan, koivun lehden ja syksyn taivaan sävyt ovat tälle kuvalle uusia (`LOOKS`-taulukossa `lake.py`:n alussa; korvattavissa palettisävyillä). Rannat ovat tasaisia värialueita (ei kuvioita); oikean rannan ja asteikkopaneelin väli on tiivis, jotta asteikko pysyy luettavana. Valonsäteet ovat himmeitä valkoisia kaistoja (ei liukuvarjoja).
