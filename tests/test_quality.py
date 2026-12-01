
"""Tests for quality helpers. / Testes dos utilitários de qualidade."""

import pandas as pd
import pytest

from ibge_pipeline import validate_municipal_gdp


def test_valid_dataset():
    # PT: Testa dados válidos. / EN: Test valid input.
    frame = pd.DataFrame({
        "year": [2022, 2023],
        "municipality_code": ["3550308", "3304557"],
        "gdp_current": [1.0, 2.0],
    })

    result = validate_municipal_gdp(frame)

    assert result["municipality_codes_valid"] is True
    assert result["gdp_values_present"] is True
    assert result["municipality_year_unique"] is True


def test_negative_gdp_is_flagged_and_preserved():
    # PT: Sinaliza valores negativos sem rejeitá-los.
    # EN: Flag negative GDP without rejecting it.
    frame = pd.DataFrame({
        "year": [2012],
        "municipality_code": ["2405002"],
        "gdp_current": [-19046.434],
    })

    result = validate_municipal_gdp(frame)

    assert result["negative_gdp_rows"] == 1
    assert result["gdp_values_present"] is True


def test_missing_column_raises_error():
    # PT: Exige o esquema mínimo. / EN: Require the minimum schema.
    frame = pd.DataFrame({
        "year": [2023],
        "municipality_code": ["3550308"],
    })

    with pytest.raises(ValueError, match="gdp_current"):
        validate_municipal_gdp(frame)


def test_duplicate_business_key_is_detected():
    # PT: Detecta município-ano duplicado.
    # EN: Detect duplicate municipality-year keys.
    frame = pd.DataFrame({
        "year": [2023, 2023],
        "municipality_code": ["3550308", "3550308"],
        "gdp_current": [1.0, 2.0],
    })

    result = validate_municipal_gdp(frame)

    assert result["duplicate_municipality_year_rows"] == 2
  
