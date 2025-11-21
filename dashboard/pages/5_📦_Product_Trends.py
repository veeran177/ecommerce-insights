import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.title("📦 Product Trends")

# FIXED PATH: go two levels up
BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_PATH = os.path.join(BASE, "data", "processed")

st.write("DEBUG PATH:", DATA_PATH)  # optional for checking

# Load products
products = pd.read_csv(os.path.join(DATA_PATH, "products_processed.csv"))

# Plot categories
fig = px.histogram(products, x='category', title="Product Categories Distribution")
st.plotly_chart(fig)

st.dataframe(products.head())
