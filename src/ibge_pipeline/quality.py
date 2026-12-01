"""Data quality checks.
Verificações de qualidade dos dados.
"""

from __future__ import annotations

import pandas as pd


def validate_municipal_gdp(data: pd.DataFrame) -> dict[str, int | bool | None]:
    """
    Return quality metrics without mutating the input.
    Retorna métricas de qualidade sem alterar os dados originais.
    """

    # EN: Define the mandatory columns.
    # PT: Define as colunas obrigatórias.
    required = {"year", "municipality_code", "gdp_current"}

    # EN: Identify missing columns.
    # PT: Identifica colunas ausentes.
    missing = required.difference(data.columns)

    if missing:
        # EN: Raise an error when mandatory columns are absent.
        # PT: Gera um erro quando faltam colunas obrigatórias.
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    # EN: Convert municipality codes to string for validation.
    # PT: Converte os códigos municipais para texto para validação.
    code = data["municipality_code"].astype("string")

    # EN: Check whether each municipality code has exactly seven digits.
    # PT: Verifica se cada código municipal possui exatamente sete dígitos.
    valid_code = code.str.fullmatch(r"\d{7}").fillna(False)

    # EN: Convert year values to numeric, marking invalid values as missing.
    # PT: Converte os anos para números, tratando valores inválidos como ausentes.
    year = pd.to_numeric(data["year"], errors="coerce")

    # EN: Convert GDP values to numeric, marking invalid values as missing.
    # PT: Converte os valores do PIB para números, tratando valores inválidos como ausentes.
    gdp = pd.to_numeric(data["gdp_current"], errors="coerce")

    # EN: Create temporary keys to detect duplicated municipality-year records.
    # PT: Cria chaves temporárias para detectar registros duplicados por município e ano.
    keys = data.assign(_municipality=code, _year=year)

    # EN: Mark every row belonging to a duplicated municipality-year pair.
    # PT: Marca todas as linhas que pertencem a um par município-ano duplicado.
    duplicate = keys.duplicated(["_municipality", "_year"], keep=False)

    # EN: Return a dictionary containing the data quality metrics.
    # PT: Retorna um dicionário com as métricas de qualidade dos dados.
    return {
        "row_count": int(len(data)),
        "year_min": int(year.min()) if year.notna().any() else None,
        "year_max": int(year.max()) if year.notna().any() else None,
        "invalid_municipality_code_rows": int((~valid_code).sum()),
        "missing_gdp_rows": int(gdp.isna().sum()),
        "negative_gdp_rows": int(gdp.lt(0).sum()),
        "duplicate_municipality_year_rows": int(duplicate.sum()),
        "municipality_codes_valid": bool(valid_code.all()),
        "gdp_values_present": bool(gdp.notna().all()),
        "municipality_year_unique": bool(not duplicate.any()),
    }
