import pandas as pd

df_meteo = pd.read_csv("meteo.csv")
df_countries = pd.read_csv("countries.csv")
df_taux = pd.read_csv("taux_change.csv")

df_ref = df_meteo.merge(df_countries, on="country", how="left")


df_ref["eur_usd_rate"] = df_taux["USD"].iloc[0]


df_ref["pop_density"] = (df_ref["population"] / df_ref["area_km2"]).round(1)


pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)


print(df_ref[["country", "temperature_c", "population", "eur_usd_rate"]])


df_ref.to_csv("pays_reference.csv", index=False)
print("\n✅ pays_reference.csv créé")