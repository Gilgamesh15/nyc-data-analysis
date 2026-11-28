# NYC 1–3 family home sale prices: Team 8

Bartosz Wołek, Alexander Rosol, Antoni Grabowski, Michał Rawski.

Which location, size, age and building characteristics are associated with the sale prices of 1–3 family
homes in New York City, and how accurately can those prices be predicted? We compare a log-linear
regression and a random forest against a borough-median baseline, and test them on 2025 sales, which no
modelling choice used (section 6 discloses how often 2025 was scored).

**Presentation route:** `analysis.html`, the executed export of the notebook. We present without slides.

## Files

| File | Content |
|---|---|
| `analysis.ipynb` | the analysis, executed |
| `analysis.html` | HTML export of the notebook |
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
   uv run --frozen jupyter nbconvert --to html analysis.ipynb
   ```

A run takes about 3 minutes, mostly the random forest, and needs about 4 GB of free memory.
