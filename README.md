# 🛍️ E-Commerce Data Science Project  
End-to-End Analytics + Machine Learning Pipeline

This project is a complete **E-Commerce Data Science System** built using  
Python, Flask API, and Streamlit Dashboard. It includes ETL, EDA,  
customer segmentation, recommendation engine, and sales forecasting.

---

## 🚀 Project Features  

### ✔ 1. Data Engineering  
- Cleaned and processed raw datasets  
- Structured `data/raw` → `data/processed` pipeline  
- ETL script located in `scripts/etl/transform.py`  

### ✔ 2. Customer Segmentation (RFM)  
- Calculated **Recency, Frequency, Monetary** metrics  
- Applied MinMaxScaler  
- Built K-Means clustering model  
- Saved artifacts for API usage  

### ✔ 3. Product Recommendation System  
Three recommendation models implemented:

- **Content-Based Filtering** (TF-IDF + Cosine Similarity)  
- **Collaborative Filtering** (Co-occurrence Matrix)  
- **Hybrid Model** (Weighted combination)

### ✔ 4. Sales Forecasting  
- Used **Facebook Prophet** for time-series modeling  
- Forecasted daily revenue for 30/60/90 days  
- Visualized results in Streamlit  

### ✔ 5. REST API (Flask)  
Available endpoints:

- `/products`  
- `/orders`  
- `/product/<product_id>`  
- `/top_products`  
- `/recommend/content/<product_id>`  
- `/recommend/collab/<product_id>`  
- `/recommend/hybrid/<product_id>`  
- `/forecast/sales?days=30`  

### ✔ 6. Streamlit Dashboard  
Interactive dashboard includes:

- Sales KPIs  
- Product trends  
- Customer segmentation  
- Hybrid recommendations  
- 30–120 day sales forecast  

---

## 📦 Folder Structure  

