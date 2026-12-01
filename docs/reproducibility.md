
# Reproducibility

## Google Colab

1. Open `notebooks/ibge_municipal_gdp_pipeline.ipynb`.
2. Start a fresh runtime.
3. Run every cell from top to bottom.
4. Confirm the final pipeline summary and generated artifacts.

The notebook installs or verifies dependencies, creates directories, downloads official IBGE archives, validates ZIP files, recreates the DuckDB database, and writes outputs from scratch.

## Kaggle

After publishing the canonical notebook, run it completely in a new Kaggle session.

Confirm internet access and source downloads.

Add the public Kaggle URL to README only after a successful run.

## Provenance

The notebook records SHA-256 hashes for downloaded archives, quality metrics, and test results in a run manifest.

A fresh execution requires network access to the official IBGE source.
