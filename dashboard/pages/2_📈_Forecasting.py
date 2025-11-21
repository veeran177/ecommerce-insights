import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.title("📈 Sales Forecasting")

days = st.slider("Forecast Days", 7, 120, 30)

url = f"http://127.0.0.1:5000/forecast/sales?days={days}"
response = requests.get(url).json()

df = pd.DataFrame(response)

fig = px.line(df, x='ds', y='yhat', title=f"{days}-Day Sales Forecast")
st.plotly_chart(fig)

st.dataframe(df)
