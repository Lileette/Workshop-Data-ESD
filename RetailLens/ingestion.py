import pandas as pd
import numpy as np
from sqlalchemy import create_engine

print("Chargement du fichier Excel...")
df_2009 = pd.read_excel("online_retail_II.xlsx", sheet_name="Year 2009-2010")
df_2010 = pd.read_excel("online_retail_II.xlsx", sheet_name="Year 2010-2011")

df = pd.concat([df_2009, df_2010], ignore_index=True)
print(f"Dataset chargé: {len(df):,} lignes {len(df.columns)} colonnes")

df.columns = ["invoice", "stock_code", "description", "quantity", "invoice_date", "unit_price", "customer_id", "country"]

print(f"Lignes totales : {len(df):,}")
print(f"CustomerID manquants : {df['customer_id'].isnull().sum():,}")
print(f"Annulations (C...) : {df['invoice'].astype(str).str.startswith('C').sum():,}")
print(f"Quantity <= 0 : {(df['quantity'] <= 0).sum():,}")
print(f"UnitPrice <= 0 : {(df['unit_price'] <= 0).sum():,}")

df = df.dropna(subset=["customer_id"])
df = df[~df["invoice"].astype(str).str.startswith("C")]
df = df[(df["quantity"] > 0) & (df["unit_price"] > 0)]
df["customer_id"] = df["customer_id"].astype(int)
df["total_price"] = (df["quantity"] * df["unit_price"]).round(2)
df = df.reset_index(drop=True)
print(f"\nAprès nettoyage: {len(df):,} lignes")

engine = create_engine("postgresql+psycopg2://postgres:@localhost:5432/campaigniq")
print("Chargement dans PostgreSQL... ")
df.to_sql(
    name="retail",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000,
    method="multi"
)
print(" Table 'retail' chargée dans PostgreSQL")
engine.dispose()