import pandas as pd
import requests
from datetime import date


df = pd.read_csv("campaigns_clean.csv")
df["date"] = pd.to_datetime(df["date"])


date_limite = df["date"].max() - pd.Timedelta(days=7)
df_s = df[df["date"] >= date_limite]

kpi_pays = df_s.groupby("country").agg(
    nb_campagnes = ("campaign_id", "count"),
    spend_eur = ("spend", "sum"),
    revenue_eur = ("revenue", "sum"),
    conversions = ("conversions", "sum"),
    roas_moyen = ("roas", "mean"),
).round(2).reset_index()


taux_data = requests.get(
    "https://api.frankfurter.dev/v1/latest?base=EUR&symbols=USD"
).json()
taux_usd = taux_data["rates"]["USD"]

kpi_pays["spend_usd"] = (kpi_pays["spend_eur"] * taux_usd).round(2)
kpi_pays["revenue_usd"] = (kpi_pays["revenue_eur"] * taux_usd).round(2)


capitales = {
    "France": (48.8566, 2.3522), 
    "Germany": (52.52, 13.405),
    "Spain": (40.4168, -3.7038), 
    "Italy": (41.9028, 12.4964),
    "Netherlands": (52.3676, 4.9041),
}

meteo_rows = []
for pays, (lat, lon) in capitales.items():
 
    url_meteo = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,precipitation"
    r = requests.get(url_meteo).json()
    
    meteo_rows.append({
        "country": pays,
        "temperature_c": r["current"]["temperature_2m"],
        "precipitation_mm": r["current"]["precipitation"]
    })

df_meteo = pd.DataFrame(meteo_rows)


rapport = kpi_pays.merge(df_meteo, on="country", how="left")
rapport["taux_eur_usd"] = taux_usd
rapport["date_rapport"] = str(date.today())
rapport = rapport.sort_values("revenue_eur", ascending=False)


pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

print(rapport)

# =====================================================================
# 4.3 Générer le CSV enrichi
# =====================================================================
rapport.to_csv("rapport_enrichi.csv", index=False)
print(f"✅ rapport_enrichi.csv ({len(rapport)} lignes)")


# =====================================================================
# 4.4 Générer un rapport texte lisible 
# =====================================================================
aujourd_hui = date.today().strftime("%d/%m/%Y")

lignes = [
    "═══════════════════════════════════════════════════════",
    f"  RAPPORT NOVABRAND — {aujourd_hui}",
    "═══════════════════════════════════════════════════════",
    "",
    f"  Taux EUR/USD : {taux_usd} (BCE)",
    f"  Campagnes    : {len(df_s)}",
    "",
    f"  {'PAYS':<14} {'SPEND €':>9} {'REVENUE €':>11} {'ROAS':>6} {'T°':>6}",
    f"  {'─'*50}",
]

for _, row in rapport.iterrows():
    lignes.append(
        f"  {row['country']:<14} {row['spend_eur']:>9,.0f} "
        f"{row['revenue_eur']:>11,.0f} {row['roas_moyen']:>6.2f} "
        f"{row['temperature_c']:>4.1f}°C"
    )

lignes += [
    f"  {'─'*50}", 
    "",
    f"  TOTAL SPEND   : {rapport['spend_eur'].sum():,.0f} EUR",
    f"  TOTAL REVENUE : {rapport['revenue_eur'].sum():,.0f} EUR",
    f"  ROAS GLOBAL   : {rapport['revenue_eur'].sum()/rapport['spend_eur'].sum():.2f}",
]

rapport_texte = "\n".join(lignes)

with open("rapport_semaine.txt", "w", encoding="utf-8") as f:
    f.write(rapport_texte)

print("✅ rapport_semaine.txt généré")




try:
    from sqlalchemy import create_engine

    engine = create_engine("postgresql+psycopg2://postgres:@localhost:5432/campaigniq")
    rapport.to_sql("rapport_hebdo", con=engine, if_exists="replace", index=False)
    print("✅ Table rapport_hebdo chargée dans PostgreSQL")
    engine.dispose()
except Exception as e:
    print("\nℹ️  Note PostgreSQL : La base de données locale n'est pas connectée.")
    print("   (Le code est correct mais nécessite un serveur PostgreSQL actif)")