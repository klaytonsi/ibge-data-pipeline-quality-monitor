# IBGE Data Pipeline & Quality Monitor

A reproducible data engineering and quality-monitoring project using public data from the Brazilian Institute of Geography and Statistics (IBGE). The repository is being organized in phases; implemented capabilities will be documented only after they are verified.

## Project goals

- Ingest official public datasets with traceable sources.
- Validate schemas, missing values, duplicates, and consistency.
- Transform data and store analytical outputs efficiently.
- Support analytical SQL queries and meaningful indicators.
- Automate tests and document reproducibility.

## Current status

- [x] Initial repository structure created.
- [x] Examined Kaggle notebook copied without modifying its bytes.
- [x] Exploratory notebook archived separately.
- [ ] Add the approved Google Colab notebook (the exact file was not present among the supplied materials).
- [ ] Implement and test the Python pipeline modules.
- [ ] Add DuckDB storage, analytical SQL, and quality reports.
- [ ] Publish and validate the final Kaggle notebook.

The Kaggle notebook currently stored at `notebooks/kaggle/` is the examined `jjjjj.ipynb` file. Its original filename and bytes are preserved in content; the repository copy has a descriptive path. Its outputs showed 21 automated checks passing and no recorded error outputs during the supplied-file inspection. This is not a substitute for a fresh end-to-end execution.

## Repository layout

```text
notebooks/       Reproducible notebooks and archived exploration
src/             Python pipeline package
sql/             Analytical SQL queries
tests/           Automated tests
docs/            Architecture, methodology, and reproducibility
data/            Local data directories (data files are not committed)
.github/         CI workflows
```

## Quick start

Python 3.11 or newer is recommended. From the repository root:

```bash
python -m venv .venv
# Activate the environment using the command for your operating system.
pip install -r requirements.txt
pytest
```

The pipeline modules are scaffolding at this stage; tests and processing functionality will be added in subsequent phases.

## Data and privacy

Do not commit raw datasets, generated databases, personal information, credentials, API tokens, or local environment files. Place local inputs under `data/raw/`; these directories are intentionally ignored by Git. Keep a record of source URLs, retrieval dates, and licenses when datasets are integrated.

The supplied ZIP files `base_de_dados_2002_2009_txt (1).zip` and `base_de_dados_2010_2023_txt.zip` contain Municipal GDP (PIB dos Municípios) data. They are intentionally excluded from this judicial-notes audit repository until a separate, explicit scope and integration decision is made.

## Documentation

- [Architecture](docs/architecture.md)
- [Data dictionary](docs/data_dictionary.md)
- [Methodology](docs/methodology.md)
- [Reproducibility](docs/reproducibility.md)

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
