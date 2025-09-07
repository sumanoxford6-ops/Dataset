import pandas as pd

file_path = "bigData.xlsx"   
df = pd.read_excel(file_path)

print("✅ Original dataset shape:", df.shape)

df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

df = df.dropna(subset=['CustomerID'])

df = df[df['Quantity'] > 0]

df = df[df['UnitPrice'] > 0]

df = df.drop_duplicates()

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')


df['Year'] = df['InvoiceDate'].dt.year
df['Month'] = df['InvoiceDate'].dt.month
df['Day'] = df['InvoiceDate'].dt.day
df['Hour'] = df['InvoiceDate'].dt.hour

print("✅ Cleaned dataset shape:", df.shape)

output_file = "OnlineRetail_Cleaned.xlsx"
df.to_excel(output_file, index=False, engine="openpyxl")

print(f"🎉 Cleaning complete! Saved as {output_file}")
