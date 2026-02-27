"""Plotly visualization functions for the BI dashboard."""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


def sales_by_category_bar(df_agg: pd.DataFrame) -> go.Figure:
    """Bar chart — Sales by category."""
    fig = px.bar(
        df_agg,
        x="category",
        y="total_sales",
        color="category",
        text="total_sales",
        title="Sales by Product Category",
        labels={"total_sales": "Total Sales ($)", "category": "Category"},
    )
    fig.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
    fig.update_layout(showlegend=False)
    return fig


def monthly_trend_line(df_monthly: pd.DataFrame) -> go.Figure:
    """Line chart — Monthly sales & profit trend."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df_monthly["year_month"],
        y=df_monthly["total_sales"],
        name="Sales",
        mode="lines+markers",
        line=dict(color="#6366f1", width=2),
    ))
    fig.add_trace(go.Scatter(
        x=df_monthly["year_month"],
        y=df_monthly["total_profit"],
        name="Profit",
        mode="lines+markers",
        line=dict(color="#10b981", width=2),
    ))
    fig.update_layout(
        title="Monthly Sales & Profit Trend",
        xaxis_title="Month",
        yaxis_title="Amount ($)",
        hovermode="x unified",
    )
    return fig


def regional_performance_bar(df_region: pd.DataFrame) -> go.Figure:
    """Grouped bar chart — Regional performance."""
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df_region["region"],
        y=df_region["total_sales"],
        name="Sales",
        marker_color="#6366f1",
    ))
    fig.add_trace(go.Bar(
        x=df_region["region"],
        y=df_region["total_profit"],
        name="Profit",
        marker_color="#10b981",
    ))
    fig.update_layout(
        title="Regional Performance — Sales vs Profit",
        barmode="group",
        xaxis_title="Region",
        yaxis_title="Amount ($)",
    )
    return fig


def top_products_horizontal_bar(df_products: pd.DataFrame) -> go.Figure:
    """Horizontal bar chart — Top products by sales."""
    fig = px.bar(
        df_products.sort_values("total_sales"),
        x="total_sales",
        y="product_name",
        orientation="h",
        color="category",
        title="Top 10 Products by Sales Revenue",
        labels={"total_sales": "Sales ($)", "product_name": "Product"},
    )
    fig.update_layout(yaxis=dict(tickfont=dict(size=10)))
    return fig


def profit_margin_heatmap(df_pivot: pd.DataFrame) -> go.Figure:
    """Heatmap — Profit margin by category × region."""
    fig = px.imshow(
        df_pivot,
        text_auto=".1f",
        color_continuous_scale="RdYlGn",
        title="Profit Margin (%) — Category × Region",
        labels=dict(color="Margin %"),
    )
    return fig


def rfm_scatter(df_rfm: pd.DataFrame) -> go.Figure:
    """Scatter plot — Customer RFM segmentation."""
    fig = px.scatter(
        df_rfm,
        x="recency",
        y="monetary",
        size="frequency",
        color="segment",
        hover_data=["customer_id", "rfm_score"],
        title="Customer Segmentation (RFM Analysis)",
        labels={
            "recency": "Recency (days since last order)",
            "monetary": "Monetary (total spend $)",
            "frequency": "Frequency (# orders)",
        },
    )
    return fig
