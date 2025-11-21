import streamlit as st
import pandas as pd
import requests

st.title("🏠 Overview Dashboard")

# Load processed data
products = pd.read_csv("data/processed/products_processed.csv")
orders = pd.read_csv("data/processed/orders_processed.csv")

total_sales = orders['sales'].sum()
total_customers = orders['customer_id'].nunique()
total_orders = len(orders)

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"${total_sales:,.2f}")
col2.metric("Total Customers", total_customers)
col3.metric("Total Orders", total_orders)

st.subheader("📦 Top 10 Products")
st.dataframe(products.head(10))
