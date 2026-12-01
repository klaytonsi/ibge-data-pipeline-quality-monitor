
# Architecture

## Pipeline flow

1. Download official IBGE TXT ZIP archives with timeouts and bounded retries.
2. Validate ZIP integrity and safely extract the expected TXT member.
3. Parse fixed-width records with separate layouts for 2002–2009 and 2010–2023.
4. Standardize types, preserve geographic identifiers as strings, and align schemas.
5. Monitor missing values, invalid identifiers, year coverage, duplicate keys, and negative GDP.
6. Recreate a DuckDB database and execute analytical SQL.
7. Export CSV, quality reports, anomaly records, charts, and a SHA-256 run manifest.

## Design decisions

The notebook is the canonical end-to-end entry point to keep execution reproducible in Colab and Kaggle.

DuckDB provides analytical SQL without a database server.

Raw inputs and generated artifacts remain outside version control.

Negative source values are preserved and flagged rather than silently changed.

## Data flow

```text
IBGE ZIP files
      |
      v
Download and validation
      |
      v
Fixed-width parsing
      |
      v
Standardization
      |
      v
Quality checks
      |
      v
DuckDB and SQL
      |
      v
Reports and charts
```
