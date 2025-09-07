import pandas as pd


df = pd.read_excel("OnlineRetail_Cleaned.xlsx")

df['TotalPrice'] = df['Quantity'] * df['UnitPrice']


customer_summary = df.groupby('CustomerID').agg(
    TotalOrders=('InvoiceNo', 'nunique'),
    TotalQuantity=('Quantity', 'sum'),
    TotalSpent=('TotalPrice', 'sum'),
    UniqueProducts=('StockCode', 'nunique')
).reset_index()


customer_summary['RepeatPurchase'] = customer_summary['TotalOrders'].apply(
    lambda x: 'Yes' if x > 1 else 'No'
)

customer_summary.to_excel("Customer_Summary.xlsx", index=False)

print("✅ Customer-level summary saved as Customer_Summary.xlsx")
