import streamlit as st
import pandas as pd
import requests
import os

st.title("🏠 Overview Dashboard")

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_PATH = os.path.join(BASE, "data", "processed")

st.write("DEBUG - DATA PATH:", DATA_PATH)  # optional, remove later

# Load processed data
products = pd.read_csv(os.path.join(DATA_PATH, "products_processed.csv"))
orders = pd.read_csv(os.path.join(DATA_PATH, "orders_processed.csv"))

total_sales = orders['total_amount'].sum()
total_customers = orders['customer_id'].nunique()
total_orders = len(orders)

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"${total_sales:,.2f}")
col2.metric("Total Customers", total_customers)
col3.metric("Total Orders", total_orders)

st.subheader("📦 Top 10 Products")
st.dataframe(products.head(10))
