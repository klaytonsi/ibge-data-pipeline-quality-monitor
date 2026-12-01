
# Data Dictionary

The consolidated dataset retains official IBGE fields where available.

The 2002–2009 layout has fewer fields than the 2010–2023 layout; unavailable historical fields are represented as missing after schema alignment.

| Field | Meaning | Handling |
|---|---|---|
| `year` | Reference year | Integer |
| `region_code` | Geographic region code | String |
| `region_name` | Geographic region name | Text |
| `state_code` | Federative unit code | String |
| `state_abbr` | Federative unit abbreviation | Text |
| `municipality_code` | IBGE municipality code | Seven-character string |
| `municipality_name` | Municipality name | Text |
| `gva_agriculture` | Gross value added — agriculture | Numeric, R$ thousand |
| `gva_industry` | Gross value added — industry | Numeric, R$ thousand |
| `gva_services_ex_public_admin` | Gross value added — services excluding public administration | Numeric, R$ thousand |
| `gva_public_admin` | Gross value added — public administration | Numeric, R$ thousand |
| `gva_total` | Total gross value added | Numeric, R$ thousand |
| `product_taxes` | Taxes on products | Numeric, R$ thousand |
| `gdp_current` | Municipal GDP at current prices | Numeric, R$ thousand |
| `gdp_per_capita_current` | GDP per capita at current prices | Numeric, as defined by source |
| `source_period` | Source archive period | Text |
| `source_file` | Extracted source filename | Text |

Keep geographic identifiers as strings to preserve leading zeros.

Consult the original IBGE layout files for definitions and units of all source fields.
