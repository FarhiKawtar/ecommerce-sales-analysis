
# 1. Import Libraries
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# 2. Dashboard Configuration
st.set_page_config(
    page_title="E-commerce Sales Dashboard",
    page_icon="🛍️",
    layout="wide"
)


# 3. Load Custom CSS
css_file = Path(__file__).parent / "style.css"

with open(css_file, encoding="utf-8") as f:
    css = f.read()

st.markdown(
    f"<style>{css}</style>",
    unsafe_allow_html=True
)


# 4. Dashboard Header
st.title("E-commerce Sales Dashboard")
st.caption("Explore sales performance, products, and countries.")


# 5. Load Dataset
df = pd.read_excel("data/Online Retail.xlsx")


# 6. Data Cleaning
df = df[df["UnitPrice"] >= 0].copy()

df["Description"] = df["Description"].fillna("Unknown Product")

df = df.drop_duplicates()

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Revenue"] = df["Quantity"] * df["UnitPrice"]


# 7. Dashboard Filters
st.sidebar.header("Dashboard Filters")

countries = ["All Countries"] + sorted(df["Country"].unique().tolist())

selected_country = st.sidebar.selectbox(
    "Select Country",
    countries,
    key="country_filter"
)

start_date = df["InvoiceDate"].min().date()
end_date = df["InvoiceDate"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(start_date, end_date),
    min_value=start_date,
    max_value=end_date
)


# 8. Apply Filters
filtered_df = df.copy()

if selected_country != "All Countries":
    filtered_df = filtered_df[
        filtered_df["Country"] == selected_country
    ]

if len(selected_dates) == 2:
    filter_start, filter_end = selected_dates

    filtered_df = filtered_df[
        (filtered_df["InvoiceDate"].dt.date >= filter_start) &
        (filtered_df["InvoiceDate"].dt.date <= filter_end)
    ]


# 9. Calculate KPIs
total_revenue = filtered_df["Revenue"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_orders = filtered_df["InvoiceNo"].nunique()
total_customers = filtered_df["CustomerID"].nunique()


# 10. Display KPI Cards
st.subheader("Sales Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"€{total_revenue / 1_000_000:.2f}M")
col2.metric("Total Quantity", f"{total_quantity:,}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Customers", f"{total_customers:,}")


# 11. Monthly Revenue Analysis
st.subheader("Monthly Revenue Analysis")

monthly_revenue = (
    filtered_df.groupby(
        filtered_df["InvoiceDate"].dt.to_period("M").astype(str)
    )["Revenue"]
    .sum()
    .reset_index()
)

monthly_revenue.columns = ["Month", "Revenue"]

fig = px.line(
    monthly_revenue,
    x="Month",
    y="Revenue",
    markers=True,
    title="Monthly Revenue Trend",
    color_discrete_sequence=["#5B9BD5"]
)

fig.update_traces(
    line=dict(width=3, color="#5B9BD5"),
    marker=dict(size=8, color="#8CC7E8")
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#17243D",
    plot_bgcolor="#223653",
    font=dict(color="#E2E8F0"),
    title_x=0.02,
    xaxis_title="Month",
    yaxis_title="Revenue (€)",
    hovermode="x unified",
    xaxis=dict(showgrid=False),
    yaxis=dict(showgrid=True, gridcolor="#344966")
)

st.plotly_chart(fig, width="stretch")


# 12. Country Performance
st.subheader("Country Performance")

country_revenue = (
    filtered_df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    country_revenue,
    x="Country",
    y="Revenue",
    title="Top 10 Countries by Revenue",
    color="Revenue",
    color_continuous_scale=["#456B91", "#5B9BD5", "#347D83"],
    labels={
        "Revenue": "Revenue (€)",
        "Country": "Country"
    }
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#17243D",
    plot_bgcolor="#223653",
    font=dict(color="#E2E8F0"),
    title_x=0.02,
    xaxis_title="Country",
    yaxis_title="Revenue (€)",
    coloraxis_showscale=False,
    xaxis=dict(showgrid=False, tickangle=-25),
    yaxis=dict(showgrid=True, gridcolor="#344966")
)

st.plotly_chart(fig, width="stretch")


# 13. Best-Selling Products
st.subheader("Best-Selling Products")

product_revenue = (
    filtered_df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values(ascending=True)
    .reset_index()
)

fig = px.bar(
    product_revenue,
    x="Revenue",
    y="Description",
    orientation="h",
    title="Top 10 Products by Revenue",
    color="Revenue",
    color_continuous_scale=["#347D83", "#4386B5", "#5B9BD5"],
    labels={
        "Revenue": "Revenue (€)",
        "Description": "Product"
    }
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#17243D",
    plot_bgcolor="#223653",
    font=dict(color="#E2E8F0"),
    title_x=0.02,
    xaxis_title="Revenue (€)",
    yaxis_title="Product",
    coloraxis_showscale=False,
    xaxis=dict(showgrid=True, gridcolor="#344966"),
    yaxis=dict(showgrid=False)
)

st.plotly_chart(fig, width="stretch")


# 14. Dataset Preview
st.subheader("Dataset Preview")

preview = filtered_df.head().copy()

for col in preview.columns:
    preview[col] = preview[col].astype(str)

preview["Revenue"] = filtered_df["Revenue"].head().map(
    lambda x: f"€{x:.2f}"
)

styled_preview = preview.style.set_properties(**{
    "background-color": "#223653",
    "color": "#F1F5F9",
    "border-color": "#3B6383"
}).set_table_styles([
    {
        "selector": "th",
        "props": [
            ("background-color", "#294967"),
            ("color", "#F1F5F9"),
            ("border", "1px solid #3B6383")
        ]
    },
    {
        "selector": "td",
        "props": [
            ("background-color", "#223653"),
            ("color", "#F1F5F9"),
            ("border", "1px solid #3B6383")
        ]
    }
])

st.table(styled_preview)
