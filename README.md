# Bibliometric laws — visualisations

Black-and-white illustrations of classical bibliometric regularities using Python and Matplotlib. The plots, annotations, and Jupyter Notebook are in Ukrainian.

## What is included?

1. **Lotka's law:** theoretical inverse-square model of author productivity.
2. **Bradford's law:** illustrative journal zones (2:6:18 journals), each containing the same number of relevant articles.
3. **Zipf's law:** idealised rank–frequency relation for words.
4. **Price's exponential growth:** a conceptual example of the doubling of scientific literature over equal periods.

5. **Lorenz curve and Gini coefficient:** citation inequality illustrated using 100 synthetic publications.

**Important:** These plots use idealised theoretical relationships, not observed data. Real scholarly distributions can differ from these simple models.

## Run locally

Install Python 3 and Jupyter, then:

```bash
pip install -r requirements.txt
jupyter notebook bibliometric_laws_ua.ipynb
```

Run the notebook cells in order. Alternatively, generate all figures at once:

```bash
python figures.py
```

- **`bibliometric_laws_ua.ipynb`** — editable Ukrainian notebook.
- **`figures.py`** — standalone generator of all five figures.
- **`bibliometric.mplstyle`** — consistent monochrome Matplotlib style.
- **`figures/`** — generated SVG (vector) and PNG (600 dpi) files, when available.

Only decorative arrows and axes have a subtle hand-drawn effect; plotted values retain precise geometry.
