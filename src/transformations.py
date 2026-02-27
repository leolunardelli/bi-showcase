"""Pandas transformations — aggregations, pivots, and derived metrics."""

import pandas as pd


def sales_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate sales and profit by category."""
    return (
        df.groupby("category")
        .agg(
            total_sales=("sales", "sum"),
            total_profit=("profit", "sum"),
            order_count=("sales", "count"),
            avg_order_value=("sales", "mean"),
        )
        .round(2)
        .sort_values("total_sales", ascending=False)
        .reset_index()
    )


def monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Monthly summary with running totals."""
    monthly = (
        df.groupby("year_month")
        .agg(
            total_sales=("sales", "sum"),
            total_profit=("profit", "sum"),
            order_count=("sales", "count"),
        )
        .round(2)
        .reset_index()
    )
    monthly["cumulative_sales"] = monthly["total_sales"].cumsum().round(2)
    monthly["cumulative_profit"] = monthly["total_profit"].cumsum().round(2)
    return monthly


def customer_rfm(df: pd.DataFrame) -> pd.DataFrame:
    """RFM (Recency, Frequency, Monetary) customer segmentation."""
    max_date = df["order_date"].max()
    rfm = (
        df.groupby("customer_id")
        .agg(
            recency=("order_date", lambda x: (max_date - x.max()).days),
            frequency=("order_id", "nunique"),
            monetary=("sales", "sum"),
        )
        .round(2)
        .reset_index()
    )

    # Score each dimension (1=worst, 4=best)
    for col in ["recency", "frequency", "monetary"]:
        ascending = col == "recency"  # Lower recency = better
        rfm[f"{col}_score"] = pd.qcut(
            rfm[col], q=4, labels=[4, 3, 2, 1] if ascending else [1, 2, 3, 4]
        ).astype(int)

    rfm["rfm_score"] = (
        rfm["recency_score"] + rfm["frequency_score"] + rfm["monetary_score"]
    )

    # Segment labels
    def segment(score):
        if score >= 10:
            return "Champion"
        elif score >= 8:
            return "Loyal"
        elif score >= 6:
            return "Potential"
        elif score >= 4:
            return "At Risk"
        else:
            return "Lost"

    rfm["segment"] = rfm["rfm_score"].apply(segment)
    return rfm


def profit_margin_heatmap_data(df: pd.DataFrame) -> pd.DataFrame:
    """Pivot table: category × region → average profit margin."""
    return (
        df.pivot_table(
            values="profit_margin",
            index="category",
            columns="region",
            aggfunc="mean",
        )
        .round(2)
    )
