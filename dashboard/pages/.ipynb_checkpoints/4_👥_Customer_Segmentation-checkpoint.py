import streamlit as st
import pandas as pd

st.title("👥 Customer Segmentation (RFM)")

rfm = pd.read_csv("data/processed/customers_processed.csv")

st.dataframe(rfm.head())

st.write("### Segment Distribution")
st.bar_chart(rfm['segment'].value_counts())
