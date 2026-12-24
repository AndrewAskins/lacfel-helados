# lacfelhelados.mx

One-page site for Lacfel, the ice cream shop in Tulancingo, Hidalgo.

- `sitio/` is what Netlify publishes. Every push to `main` goes live.
- `template.html` holds the text, styles and scripts. Edit this one.
- `python3 build.py` puts the drawings and fonts into the template and writes `sitio/index.html`.
- `dibujos/` and `bici/` hold the shop's drawings as SVG. `bici/` has the cyclist and the pie, split into the parts that move.

To change the opening hours, edit the `letrero` section in `template.html`, run the build and push. The hours there now are placeholders until the shop confirms them.

The drawings belong to Lacfel.
