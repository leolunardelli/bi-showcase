"""SQL queries module — run analytical queries against the Superstore dataset using SQLite."""

import sqlite3
import pandas as pd
from pathlib import Path


def create_connection(df: pd.DataFrame) -> sqlite3.Connection:
    """Create an in-memory SQLite database from a DataFrame."""
    conn = sqlite3.connect(":memory:")
    df.to_sql("superstore", conn, index=False, if_exists="replace")
    return conn


def top_profitable_subcategories(conn: sqlite3.Connection, limit: int = 5) -> pd.DataFrame:
    """Top N most profitable product sub-categories."""
    query = f"""
    SELECT sub_category,
           ROUND(SUM(profit), 2) AS total_profit,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(AVG(profit / NULLIF(sales, 0)) * 100, 2) AS avg_margin_pct,
           COUNT(*) AS order_count
    FROM superstore
    GROUP BY sub_category
    ORDER BY total_profit DESC
    LIMIT {limit}
    """
    return pd.read_sql_query(query, conn)


def monthly_sales_trend(conn: sqlite3.Connection) -> pd.DataFrame:
    """Monthly sales and profit trend."""
    query = """
    SELECT year_month AS month,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(SUM(profit), 2) AS total_profit,
           COUNT(*) AS order_count
    FROM superstore
    GROUP BY year_month
    ORDER BY year_month
    """
    return pd.read_sql_query(query, conn)


def regional_performance(conn: sqlite3.Connection) -> pd.DataFrame:
    """Sales, profit, and margin by region."""
    query = """
    SELECT region,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(SUM(profit), 2) AS total_profit,
           ROUND(AVG(profit / NULLIF(sales, 0)) * 100, 2) AS avg_margin_pct,
           COUNT(DISTINCT customer_id) AS unique_customers,
           COUNT(*) AS order_count
    FROM superstore
    GROUP BY region
    ORDER BY total_sales DESC
    """
    return pd.read_sql_query(query, conn)


def top_products(conn: sqlite3.Connection, limit: int = 10) -> pd.DataFrame:
    """Top N products by sales revenue."""
    query = f"""
    SELECT product_name,
           category,
           sub_category,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(SUM(profit), 2) AS total_profit,
           SUM(quantity) AS total_qty
    FROM superstore
    GROUP BY product_name
    ORDER BY total_sales DESC
    LIMIT {limit}
    """
    return pd.read_sql_query(query, conn)


def yoy_growth(conn: sqlite3.Connection) -> pd.DataFrame:
    """Year-over-year growth by segment."""
    query = """
    SELECT year,
           segment,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(SUM(profit), 2) AS total_profit
    FROM superstore
    GROUP BY year, segment
    ORDER BY year, segment
    """
    return pd.read_sql_query(query, conn)


def run_all_queries(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Run all analytical queries and return results."""
    conn = create_connection(df)
    results = {
        "top_subcategories": top_profitable_subcategories(conn),
        "monthly_trend": monthly_sales_trend(conn),
        "regional_performance": regional_performance(conn),
        "top_products": top_products(conn),
        "yoy_growth": yoy_growth(conn),
    }
    conn.close()
    return results


if __name__ == "__main__":
    from data_loader import load_clean_data

    df = load_clean_data()
    results = run_all_queries(df)

    for name, result_df in results.items():
        print(f"\n{'='*60}")
        print(f"  {name.upper()}")
        print(f"{'='*60}")
        print(result_df.to_string(index=False))
