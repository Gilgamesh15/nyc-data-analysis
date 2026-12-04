# NYC 1–3 family home sale prices: Team 8

Bartosz Wołek, Alexander Rosol, Antoni Grabowski, Michał Rawski.

Which location, size, age and building characteristics are associated with the sale prices of 1–3 family
homes in New York City, and how accurately can those prices be predicted? We plan to compare a log-linear
regression and a random forest against a borough-median baseline, then test them on 2025 sales, which
stay sealed until after Review 3.

**Work in progress:** sections 1–2 and a first look at prices; the rest of the EDA and the models come next.

## Files

| File | Content |
|---|---|
| `analysis.ipynb` | the analysis, executed |
| `data/nyc_citywide_annualized_calendar_sales.zip` | input data: the unchanged CSV export, zipped to stay under GitHub's 100 MB file limit |
| `unzip_data.py` | extracts the CSV next to the archive and checks its checksum |
| `DATA_SOURCE.md` | source, terms, download date, checksum |
| `CONTRIBUTION_LOG.md` | who did what |
| `pyproject.toml`, `uv.lock`, `.python-version` | the course environment, unchanged |

## Running

1. In this folder: `uv sync --frozen`.
2. Extract the data once: `uv run --frozen python unzip_data.py`. It writes
   `data/nyc_citywide_annualized_calendar_sales.csv` and stops with an error if the file differs from the
   export recorded in `DATA_SOURCE.md`.
3. Open `analysis.ipynb` and choose *Restart and Run All*. Without an editor, in this folder:
   ```
   uv run --frozen jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
   ```

A run takes under a minute and needs about 4 GB of free memory.
