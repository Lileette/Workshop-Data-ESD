import pandas as pd
import numpy as np

df = pd.read_csv('campaigns.csv')
print(f"Lignes au départ : {len(df)}")


df['date'] = pd.to_datetime(df['date'])


df = df.dropna(subset=['country'])


mediane_spend = df['spend'].median()
df['spend'] = df['spend'].fillna(mediane_spend)


df = df.drop_duplicates()
df = df.reset_index(drop=True)


df = df[df['clicks'] >= 0]
df = df[df['clicks'] <= df['impressions']]
df = df.reset_index(drop=True)


df['ctr'] = np.where(df['impressions'] > 0, df['clicks'] / df['impressions'], 0)
df['cvr'] = np.where(df['clicks'] > 0, df['conversions'] / df['clicks'], 0)
df['cac'] = np.where(df['conversions'] > 0, df['spend'] / df['conversions'], 0)
df['roas'] = np.where(df['spend'] > 0, df['revenue'] / df['spend'], 0)


df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['week'] = df['date'].dt.isocalendar().week.astype(int)
df['day_of_week'] = df['date'].dt.day_name()


df.to_csv('campaigns_clean.csv', index=False)

print(f"\nNettoyage et enrichissement complets !")
print(f"Dataset nettoyé : {len(df)} lignes × {len(df.columns)} colonnes")
print("Toutes les colonnes disponibles :", df.columns.tolist())


print(df['date'].dtype)


print("Date la plus ancienne :", df['date'].min())
print("Date la plus récente :", df['date'].max())