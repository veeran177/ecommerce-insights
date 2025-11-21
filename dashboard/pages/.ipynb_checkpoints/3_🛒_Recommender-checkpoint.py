import streamlit as st
import requests
import pandas as pd

st.title("🛒 Product Recommendation Engine")

product_id = st.text_input("Enter Product ID (e.g. P001):")

method = st.selectbox("Select Method", ["content", "collab", "hybrid"])

if st.button("Get Recommendations"):
    url = f"http://127.0.0.1:5000/recommend/{method}/{product_id}"
    res = requests.get(url).json()

    if "error" in res:
        st.error(res["error"])
    else:
        st.success("Recommendations:")
        st.dataframe(pd.DataFrame(res))
