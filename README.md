# IBGE Data Pipeline & Quality Monitor

A reproducible data engineering and data quality project built with official Brazilian Institute of Geography and Statistics (IBGE) Municipal GDP data for 2002–2023.

## Project overview

The pipeline downloads official source files, validates and parses fixed-width TXT records, standardizes fields, consolidates the historical series, stores the result in DuckDB, runs analytical SQL queries, generates visualizations, and exports quality and execution reports.

## Validated dataset

| Metric | Result |
|---|---:|
| Period | 2002–2023 |
| Records | 122,466 |
| Missing GDP values | 0 |
| Duplicate municipality-year keys | 0 |
| Invalid seven-digit municipality codes | 0 |
| Negative GDP records flagged | 1 |

Negative values published in the source are preserved and separately exported for investigation. They are not silently replaced with zero or removed.

## Main notebook

The canonical notebook is `notebooks/ibge_municipal_gdp_pipeline.ipynb`.

- Developed and executed in Google Colab.
- Downloads the official source files from IBGE on a fresh runtime.
- Recreates working directories and the DuckDB database.
- Includes data validation, SQL analysis, visualizations, automated assertions, and SHA-256 source manifests.

**Kaggle publication:** Kaggle notebook: "IBGE Municipal GDP Data Pipeline & Quality Monitor (2002–2023)" (https://www.kaggle.com/code/klaytonsilva/ibge-municipal-gdp-data-pipeline-quality-monitor) — publicly published. Independent end-to-end execution on Kaggle is pending verification.
## Data source

IBGE — PIB dos Municípios: https://ftp.ibge.gov.br/Pib_Municipios/2022_2023/base/

The pipeline retrieves the 2002–2009 and 2010–2023 TXT ZIP archives directly from this official directory. Raw source files and generated databases are not committed.

## Repository structure

```text
.github/workflows/   Continuous integration
data/raw/            Downloaded source archives (ignored by Git)
docs/                Architecture, methodology, data dictionary, reproducibility
notebooks/           Canonical end-to-end notebook
reports/             Generated quality reports (not committed)
sql/                 Reusable analytical SQL examples
src/ibge_pipeline/   Reusable data-quality helpers
tests/               Automated unit tests
```

## Run in Google Colab

1. Open `notebooks/ibge_municipal_gdp_pipeline.ipynb` in Google Colab.
2. Run all cells from top to bottom.
3. The notebook installs its required dependencies, downloads the source archives, validates the data, and recreates the outputs.

No manual dataset upload is required when the IBGE source is available.

## Run tests locally

Python 3.11 or newer is recommended.

```bash
python -m venv .venv
# Activate the virtual environment for your operating system.
pip install -r requirements.txt
pip install -e .
pytest
```

## Outputs

The notebook generates a DuckDB database, consolidated CSV, JSON data quality report, CSV of negative GDP records, SHA-256 execution manifest, analytical tables, and charts. Generated files are excluded from Git.

## Engineering decisions

- Municipality identifiers remain strings to preserve leading zeros.
- Historical source layouts are parsed separately because field counts and record widths differ.
- Fixed-width input is read in chunks.
- HTTP requests use timeouts and bounded retries.
- ZIP extraction validates archive members and rejects unsafe paths.
- SQL parameters are bound rather than concatenated.
- Source anomalies are flagged and retained for traceability.

See [Architecture](docs/architecture.md), [Methodology](docs/methodology.md), [Data Dictionary](docs/data_dictionary.md), and [Reproducibility](docs/reproducibility.md).

## Limitations

- GDP values are nominal current-price values; comparisons over time are not adjusted for inflation.
- One negative GDP observation is retained and flagged for source-level investigation.
- Kaggle compatibility requires a separate full execution after publication.
- A fresh run requires network access to the official IBGE source.

## License

MIT License. See [LICENSE](LICENSE).
