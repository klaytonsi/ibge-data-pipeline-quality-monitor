
# Methodology

The project uses the official IBGE Municipal GDP dataset for 2002–2023.

The two source archives use different fixed-width layouts.

Each period is parsed with its corresponding field specification, geographic identifiers remain strings, monetary measures are converted to numeric values, and the resulting frames are aligned by column name.

Quality checks cover:

- Expected year coverage.
- Seven-digit municipality codes.
- Missing GDP values.
- Duplicate municipality-year keys.
- Negative GDP observations.

Negative values are retained as source observations and separately flagged for investigation.

GDP values are at current prices. Nominal changes include price-level effects and should not be interpreted as real growth without an appropriate deflator.
