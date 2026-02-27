"""Tests for data loader module."""

import pytest
import pandas as pd
from unittest.mock import patch
from src.data_loader import clean_data


@pytest.fixture
def sample_raw_data():
    """Create sample raw data matching Superstore format."""
    return pd.DataFrame({
        "Row ID": [1, 2, 3, 4, 5],
        "Order Date": ["2023-01-15", "2023-02-20", "2023-03-10", "2023-01-15", "2023-04-05"],
        "Ship Date": ["2023-01-20", "2023-02-25", "2023-03-15", "2023-01-20", "2023-04-10"],
        "Category": ["Technology", "Furniture", "Office Supplies", "Technology", "Furniture"],
        "Sub-Category": ["Phones", "Chairs", "Paper", "Laptops", "Tables"],
        "Sales": [500.0, 300.0, 50.0, 1200.0, 800.0],
        "Profit": [100.0, -20.0, 25.0, 300.0, 50.0],
        "Region": ["East", "West", "Central", "East", "South"],
    })


def test_clean_data_standardizes_columns(sample_raw_data):
    """Column names should be lowercase with underscores."""
    result = clean_data(sample_raw_data)
    assert all("_" in col or col.isalpha() for col in result.columns)
    assert "row_id" in result.columns
    assert "order_date" in result.columns


def test_clean_data_parses_dates(sample_raw_data):
    """Date columns should be datetime type."""
    result = clean_data(sample_raw_data)
    assert pd.api.types.is_datetime64_any_dtype(result["order_date"])
    assert pd.api.types.is_datetime64_any_dtype(result["ship_date"])


def test_clean_data_adds_profit_margin(sample_raw_data):
    """Should add a profit_margin column."""
    result = clean_data(sample_raw_data)
    assert "profit_margin" in result.columns
    # First row: profit 100 / sales 500 * 100 = 20.0
    assert result.iloc[0]["profit_margin"] == 20.0


def test_clean_data_adds_year_month(sample_raw_data):
    """Should add year, month, and year_month columns."""
    result = clean_data(sample_raw_data)
    assert "year" in result.columns
    assert "month" in result.columns
    assert "year_month" in result.columns


def test_clean_data_drops_null_sales(sample_raw_data):
    """Rows with null sales should be dropped."""
    sample_raw_data.loc[0, "Sales"] = None
    result = clean_data(sample_raw_data)
    assert len(result) == 4
