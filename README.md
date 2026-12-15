# Bibliometric laws — visualisations

Black-and-white educational visualisations of classical bibliometric regularities, created with Python and Matplotlib. Figure labels and notebook explanations are in Ukrainian.

## Included

- **Lotka's law** — inverse-square model of author productivity.
- **Bradford's law** — illustrative journal zones with equal numbers of relevant articles (2:6:18 journals).
- **Zipf's law** — idealised word rank–frequency relation.
- **Price's exponential growth** — a conceptual model of doubling scientific literature over equal periods.

These are **theoretical illustrations, not empirical observations**. The laws describe idealised patterns and do not necessarily fit every dataset, field, or historical period.

## Reproduce the figures

1. Install Python 3 and the dependencies: `pip install -r requirements.txt`.
2. Open `bibliometric_laws_ua.ipynb` in Jupyter and run the cells.
3. The notebook creates `book.mplstyle` and exports images to `figures/` (SVG and PNG at 600 dpi).

Alternatively, run `python figures.py` from the repository root.

The visual style uses monochrome plotting, restrained hand-drawn accents on annotations and axes, and precise data geometry. The figures are supplied in editable vector (SVG) and raster (PNG) formats.

## Notes

The Zipf, Lotka, Bradford and Price examples are intentionally simplified to explain their basic logic, rather than to estimate parameters from observations.
