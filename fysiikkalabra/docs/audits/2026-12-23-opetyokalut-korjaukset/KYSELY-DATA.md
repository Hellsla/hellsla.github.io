# Kysely-kortti: mitä koodista näkyy (S3:n taustaksi)

Vain tämän repositorion koodi (`tyokalut/luokkanaytto.html`, `tyokalut/kysely/index.html`). Ruukkikysely-palvelun (`ruukkikysely.…workers.dev`) koodia ei ole repositoriossa.

**Ruukkitaulu lähettää palveluun**
- Kun Kysely-kortti avataan ensimmäisen kerran: kehys hakee osoitteen `/host?join=https://ruukkilab.fi/tyokalut/kysely/`. Osoitteessa on vain liittymissivun osoite. Viittaavaa osoitetta ei lähetetä (`no-referrer`).
- Ruukkitaulu ei lähetä kehykseen viestejä eikä taulun tekstiä, nimilistaa tai tallennettuja tietoja.

**Osallistujan sivu** (`tyokalut/kysely/`)
- Hakee palvelusta `/v?c=<kuusinumeroinen koodi>` tai `/`. Viittaavaa osoitetta ei lähetetä.

**Palvelusta Ruukkitaululle**
- Onnenpyörään siirrettävät nimet tai vastaukset (enintään 200, 80 merkkiä) ja osallistujan sivulle liittymiskoodi.

**Ei näy tästä koodista**
- Mitä palvelun omat sivut kehyksen sisällä lähettävät (kysymykset, vastaukset, nimet), mitä palvelin säilyttää ja kuinka kauan, evästeet ja lokit. Palvelin näkee tavanomaiset yhteystiedot, kuten IP-osoitteen.

AVOIMET.md:n S3-ehdotuksen lause ”kysymykset ja vastaukset lähetetään” ei siis ole tarkistettavissa tästä repositoriosta.
