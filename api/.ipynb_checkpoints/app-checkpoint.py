import os
import pandas as pd
from flask import Flask, jsonify, request

app = Flask(__name__)

# -------------------------------------------------------------
# Correct BASE path → Project root directory
# -------------------------------------------------------------
BASE = os.path.dirname(os.path.abspath(__file__))      # …/api
BASE = os.path.abspath(os.path.join(BASE, ".."))       # go up → project root

print("BASE:", BASE)
print("Processed folder path:", os.path.join(BASE, "data", "processed"))
print("Products file exists:", os.path.exists(os.path.join(BASE, "data", "processed", "products_processed.csv")))

# -------------------------------------------------------------
# Load processed CSVs safely
# -------------------------------------------------------------
try:
    products = pd.read_csv(os.path.join(BASE, "data", "processed", "products_processed.csv"))
    orders = pd.read_csv(os.path.join(BASE, "data", "processed", "orders_processed.csv"))
    customers = pd.read_csv(os.path.join(BASE, "data", "processed", "customers_processed.csv"))
    top_products_df = pd.read_csv(os.path.join(BASE, "data", "processed", "top_products.csv"))

    print("Loaded processed CSVs successfully.")
except Exception as e:
    print("Error loading processed CSVs:", e)
    raise e


# -------------------------------------------------------------
# Load Recommendation System Artifacts
# -------------------------------------------------------------
import joblib
import numpy as np
from sklearn.metrics.pairwise import linear_kernel

try:
    tfidf = joblib.load("api/model_artifacts/tfidf_vectorizer.pkl")
    tfidf_matrix = joblib.load("api/model_artifacts/tfidf_matrix.pkl")
    coocc = pd.read_csv("api/model_artifacts/cooccurrence.csv", index_col=0)
    prod_index_map = joblib.load("api/model_artifacts/prod_index_map.pkl")

    print("Loaded recommendation artifacts successfully.")
except Exception as e:
    print("Error loading recommendation artifacts:", e)


# -------------------------------------------------------------
# Load Sales Forecasting Model (Prophet)
# -------------------------------------------------------------
try:
    sales_forecast_model = joblib.load("api/model_artifacts/sales_forecast.pkl")
    print("Loaded Prophet sales forecast model successfully.")
except Exception as e:
    print("Error loading sales forecast model:", e)


# -------------------------------------------------------------
# ROUTES
# -------------------------------------------------------------

@app.route('/')
def hello():
    return jsonify({"status": "ok", "message": "E-commerce sample API"})

@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(products.to_dict(orient='records'))

@app.route('/orders', methods=['GET'])
def get_orders():
    return jsonify(orders.to_dict(orient='records'))

@app.route('/product/<product_id>', methods=['GET'])
def get_product(product_id):
    df = products[products['product_id'] == product_id]
    if df.empty:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(df.to_dict(orient='records')[0])

@app.route('/top_products', methods=['GET'])
def top_products():
    category = request.args.get('category', None)
    top_n = int(request.args.get('top_n', 10))

    df = top_products_df.copy()

    if category:
        df = df[df['category'].str.lower() == category.lower()]

    return jsonify(df.head(top_n).to_dict(orient='records'))




@app.route('/recommend/content/<product_id>', methods=['GET'])
def recommend_content_api(product_id):
    if product_id not in products['product_id'].values:
        return jsonify({"error": "Product not found"}), 404

    # find index
    idx = prod_index_map[product_id]

    # cosine similarity scores
    cosine_scores = linear_kernel(tfidf_matrix[idx:idx+1], tfidf_matrix).flatten()

    # top matches
    top_n = int(request.args.get("top_n", 5))
    top_idx = cosine_scores.argsort()[-top_n-1:-1][::-1]

    results = products.iloc[top_idx][['product_id','title']].to_dict(orient='records')
    return jsonify(results)



@app.route('/recommend/collab/<product_id>', methods=['GET'])
def recommend_collab_api(product_id):
    if product_id not in coocc.index:
        return jsonify({"error": "Product not found in co-occurrence matrix"}), 404

    top_n = int(request.args.get("top_n", 5))

    scores = coocc.loc[product_id].reindex(products['product_id']).fillna(0)
    top_items = scores.sort_values(ascending=False).head(top_n).index

    results = products[products['product_id'].isin(top_items)][['product_id','title']]
    return jsonify(results.to_dict(orient='records'))



@app.route('/recommend/hybrid/<product_id>', methods=['GET'])
def recommend_hybrid_api(product_id):
    if product_id not in prod_index_map:
        return jsonify({"error": "Product not found"}), 404

    top_n = int(request.args.get("top_n", 5))
    alpha = float(request.args.get("alpha", 0.6))

    idx = prod_index_map[product_id]

    # content scores
    content_scores = linear_kernel(tfidf_matrix[idx:idx+1], tfidf_matrix).flatten()

    # collab scores
    collab_scores = coocc.loc[product_id].reindex(products['product_id']).fillna(0).values

    # normalize
    cs = (content_scores - content_scores.min()) / (content_scores.max() - content_scores.min() + 1e-9)
    cls = (collab_scores - collab_scores.min()) / (collab_scores.max() - collab_scores.min() + 1e-9)

    hybrid = alpha * cs + (1 - alpha) * cls

    top_idx = hybrid.argsort()[-top_n-1:-1][::-1]

    result = products.iloc[top_idx][['product_id','title']].to_dict(orient='records')
    return jsonify(result)



@app.route('/forecast/sales', methods=['GET'])
def forecast_sales():
    days = int(request.args.get("days", 30))  # default 30 days

    # Create future dataframe
    future = sales_forecast_model.make_future_dataframe(periods=days)

    # Predict
    forecast = sales_forecast_model.predict(future)

    # Only return the forecast values for future dates
    result = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(days)

    return jsonify(result.to_dict(orient='records'))




# -------------------------------------------------------------
# RUN APP
# -------------------------------------------------------------
if __name__ == '__main__':
    app.run(debug=True, port=5000)
