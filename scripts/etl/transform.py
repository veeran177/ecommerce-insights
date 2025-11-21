import pandas as pd
from pathlib import Path
BASE = Path(__file__).resolve().parents[1]
raw = BASE / 'data' / 'raw'
proc = BASE / 'data' / 'processed'
proc.mkdir(parents=True, exist_ok=True)

products = pd.read_csv(raw / 'products.csv')
customers = pd.read_csv(raw / 'customers.csv')
orders = pd.read_csv(raw / 'orders.csv', parse_dates=['order_date'])
order_items = pd.read_csv(raw / 'order_items.csv')

# simple joins and a processed artifacts
tx = order_items.merge(orders[['order_id','customer_id','order_date','total_amount']], on='order_id', how='left')
tx = tx.merge(products[['product_id','category','title']], on='product_id', how='left')
tx['revenue'] = tx['quantity'] * tx['unit_price'] * (1 - tx['discount'].fillna(0))
tx.to_csv(proc / 'transactions.csv', index=False)

products.to_csv(proc / 'products_processed.csv', index=False)
orders.to_csv(proc / 'orders_processed.csv', index=False)
customers.to_csv(proc / 'customers_processed.csv', index=False)

# top products by revenue
top = tx.groupby(['product_id','title','category'])['revenue'].sum().reset_index().sort_values('revenue', ascending=False)
top.to_csv(proc / 'top_products.csv', index=False)
print('Processed CSVs created in', proc)
