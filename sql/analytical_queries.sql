
-- PT: Consultas analíticas para DuckDB.
-- EN: Analytical queries for DuckDB.

-- Top 10 municipalities by GDP in the selected year.
SELECT
    year,
    state_abbr,
    municipality_code,
    municipality_name,
    gdp_current,
    gdp_per_capita_current
FROM municipal_gdp
WHERE year = $selected_year
ORDER BY gdp_current DESC NULLS LAST
LIMIT 10;


-- Annual nominal GDP aggregation (R$ thousand).
SELECT
    year,
    SUM(gdp_current) AS total_gdp_thousand_brl,
    AVG(gdp_per_capita_current) AS mean_municipal_gdp_per_capita
FROM municipal_gdp
GROUP BY year
ORDER BY year;


-- State-level GDP totals.
SELECT
    year,
    state_abbr,
    COUNT(*) AS municipality_count,
    SUM(gdp_current) AS total_gdp_thousand_brl
FROM municipal_gdp
GROUP BY year, state_abbr
ORDER BY year, total_gdp_thousand_brl DESC;


-- Negative source values for quality review.
SELECT
    year,
    municipality_code,
    municipality_name,
    state_abbr,
    gdp_current
FROM municipal_gdp
WHERE gdp_current < 0
ORDER BY year, municipality_code;
