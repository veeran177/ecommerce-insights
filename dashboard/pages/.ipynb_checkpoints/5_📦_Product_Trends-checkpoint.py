import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📦 Product Trends")

products = pd.read_csv("data/processed/products_processed.csv")

fig = px.histogram(products, x='category')
st.plotly_chart(fig)

st.dataframe(products.head())
