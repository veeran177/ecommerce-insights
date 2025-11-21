import streamlit as st
import pandas as pd
import os

st.title("👥 Customer Segmentation (RFM)")

# FIXED PATH (go two levels up)
BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_PATH = os.path.join(BASE, "data", "processed")

st.write("DEBUG PATH:", DATA_PATH)  # remove later

# Load processed data
rfm = pd.read_csv(os.path.join(DATA_PATH, "customers_processed.csv"))
rfm = pd.read_csv(os.path.join(DATA_PATH, "customers_segmented.csv"))
st.dataframe(rfm.head())

st.write("### Segment Distribution")
st.bar_chart(rfm['segment'].value_counts())
