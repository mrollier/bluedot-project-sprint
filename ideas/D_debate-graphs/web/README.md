# Web page sources

`page.html` is the published page (one self-contained file; open it in a browser through any local web server, or publish it as is).

To rebuild it after the data change, from the repository root:

```sh
uv run python ideas/D_debate-graphs/web/export.py . ideas/D_debate-graphs/web/data.json   # needs results/heckett/ from experiments/01_reproduce.py
python3 ideas/D_debate-graphs/web/build.py                                                # writes page.html and preview.html
```

`template.html` holds the layout, the interactive board and the chart code. `families.js` and the small `.html` fragments are inserted by `build.py`. All numbers on the page come from `data.json`, which `export.py` derives from `../data/`.

The slide deck's sources are in `../deck/project/` (one HTML file per slide, plus `deck.css` and `deck.json`).
