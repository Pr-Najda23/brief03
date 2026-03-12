import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# Connexion à la base de données PostgreSQL
engine = create_engine(
"postgresql+psycopg2://postgres:Najda23@localhost:5432/superstore1_db"
)

# Charger les données
df = pd.read_sql("SELECT * FROM sales_dashboard", engine)

# Convertir la date
df["order_date"] = pd.to_datetime(df["order_date"])

# Ajouter year et month
df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month

# -----------------------------
# Sidebar Filters
# -----------------------------

st.sidebar.header("Filtres")

category_filter = st.sidebar.selectbox(
"Choisir une catégorie",
["All"] + list(df["category"].unique())
)

year_filter = st.sidebar.selectbox(
"Choisir une année",
["All"] + list(df["year"].unique())
)

month_filter = st.sidebar.selectbox(
"Choisir un mois",
["All"] + list(df["month"].unique())
)

# -----------------------------
# Appliquer les filtres
# -----------------------------

df_filtered = df.copy()

if category_filter != "All":
    df_filtered = df_filtered[df_filtered["category"] == category_filter]

if year_filter != "All":
    df_filtered = df_filtered[df_filtered["year"] == year_filter]

if month_filter != "All":
    df_filtered = df_filtered[df_filtered["month"] == month_filter]

# -----------------------------
# Dashboard Title
# -----------------------------

st.title("Sales Dashboard")

# -----------------------------
# KPIs
# -----------------------------

total_sales = df_filtered["sales"].sum()
total_profit = df_filtered["profit"].sum()

if total_sales != 0:
    avg_margin = (total_profit / total_sales) * 100
else:
    avg_margin = 0

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Average Profit Margin", f"{avg_margin:.2f}%")

# -----------------------------
# Charts
# -----------------------------

st.subheader("Sales by Category")

sales_category = df_filtered.groupby("category")["sales"].sum()

st.bar_chart(sales_category)


st.subheader("Top 10 Products by Sales")

sales_product = df_filtered.groupby("product_name")["sales"].sum().sort_values(ascending=False).head(10)

st.bar_chart(sales_product)


st.subheader("Profit by Category")

profit_category = df_filtered.groupby("category")["profit"].sum()

st.bar_chart(profit_category)

# -----------------------------
# Data Table
# -----------------------------

st.subheader("Filtered Data")

st.dataframe(df_filtered.head(1000))
import plotly.express as px

sales_category = df.groupby("category")["sales"].sum().reset_index()

fig_pie = px.pie(
    sales_category,
    values="sales",
    names="category",
    title="Sales Distribution by Category"
)

st.plotly_chart(fig_pie)
profit_category = df.groupby("category")["profit"].sum().reset_index()

fig_pie_profit = px.pie(
    profit_category,
    values="profit",
    names="category",
    title="Profit Distribution by Category"
)

st.plotly_chart(fig_pie_profit)