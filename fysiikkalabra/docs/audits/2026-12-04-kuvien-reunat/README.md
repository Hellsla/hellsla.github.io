# Kuvien valkoiset reunat (opettaja 2026-12-04: "Nää valkoiset reunat on turhia kuvissa")

`ennen-*` = ennen muutosta, `jalkeen-*` = muutoksen jälkeen; leveydet 360 ja 1280 px.
Muutos: `templates/site.css` `article svg:has(> image)` { padding 0; background #f6f1e6; overflow hidden }.
Kuvat: fy3-2 (hero, carry-lift = reppu, work-graphs = natiivi SVG, row = kuvarivi) ja fy1-1 (matter-ladder, atom-stadium, scale-axis = natiivi SVG).
Natiivit SVG:t (ei `<image>`-lasta) eivät muutu. `check_layout.py` sallii kuvapohjaisen kuvan tunnisteruudulle 4 px (aiemmin 0,4 rem:n täyte antoi saman tilan).
