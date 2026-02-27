"""Tests for SQL queries module."""

import pytest
import pandas as pd
from src.sql_queries import (
    create_connection,
    top_profitable_subcategories,
    monthly_sales_trend,
    regional_performance,
)


@pytest.fixture
def sample_db():
    """Create a sample database connection with test data."""
    df = pd.DataFrame({
        "sub_category": ["Phones", "Phones", "Chairs", "Chairs", "Paper"],
        "category": ["Technology", "Technology", "Furniture", "Furniture", "Office Supplies"],
        "product_name": ["Phone A", "Phone B", "Chair A", "Chair B", "Paper A"],
        "sales": [500.0, 700.0, 300.0, 200.0, 50.0],
        "profit": [100.0, 150.0, -20.0, 30.0, 25.0],
        "quantity": [2, 3, 1, 1, 5],
        "region": ["East", "West", "East", "South", "Central"],
        "customer_id": ["C1", "C2", "C1", "C3", "C4"],
        "order_id": ["O1", "O2", "O3", "O4", "O5"],
        "order_date": ["2023-01-15", "2023-01-20", "2023-02-10", "2023-02-15", "2023-03-01"],
        "year_month": ["2023-01", "2023-01", "2023-02", "2023-02", "2023-03"],
    })
    conn = create_connection(df)
    yield conn
    conn.close()


def test_top_profitable_subcategories(sample_db):
    """Should return subcategories ordered by profit."""
    result = top_profitable_subcategories(sample_db, limit=3)
    assert len(result) <= 3
    assert result.iloc[0]["sub_category"] == "Phones"
    assert result.iloc[0]["total_profit"] == 250.0


def test_monthly_sales_trend(sample_db):
    """Should return monthly aggregated data."""
    result = monthly_sales_trend(sample_db)
    assert len(result) == 3  # 3 distinct months
    assert "month" in result.columns
    assert "total_sales" in result.columns


def test_regional_performance(sample_db):
    """Should return performance by region."""
    result = regional_performance(sample_db)
    assert len(result) > 0
    assert "region" in result.columns
    assert "total_sales" in result.columns
    assert "unique_customers" in result.columns
