import pandas as pd
import numpy as np

# ── Chargement des données ───────────────────────────────────────
df = pd.read_csv('campaigns_clean.csv')
df['date'] = pd.to_datetime(df['date'])

print("="*50)
print("             EXECUTION DES ANALYSES DU CHAPITRE 5")
print("="*50 + "\n")

# ── Agrégation simple : performance par canal ───────────────────
perf_canal = df.groupby('channel').agg(
nb_campagnes = ('campaign_id', 'count'),
spend_total = ('spend', 'sum'),
revenue_total = ('revenue', 'sum'),
conversions = ('conversions', 'sum'),
ctr_moyen = ('ctr', 'mean'),
roas_moyen = ('roas', 'mean'),
).round(2)
print("--- Performance par canal (triée par meilleur ROAS) ---")
print(perf_canal.sort_values('roas_moyen', ascending=False))
print("\n" + "-"*50 + "\n")

# ── Agrégation multi-niveaux : canal × pays ──────────────────────

perf_canal_pays = df.groupby(['channel', 'country']).agg(
spend_total = ('spend', 'sum'),
revenue_total = ('revenue', 'sum'),
roas_moyen = ('roas', 'mean'),
).round(2)

# Trouver le meilleur ROAS par pays (indépendamment du canal)
meilleur_roas_pays = df.groupby('country')['roas'].mean().sort_values(ascending=False)
print("--- Meilleur ROAS par pays ---")
print(meilleur_roas_pays)
print("\n" + "-"*50 + "\n")

# ── Top 5 campagnes par revenue ──────────────────────────────────
cols = ['campaign_name', 'channel', 'country', 'revenue', 'roas']
top5 = df.nlargest(5, 'revenue')[cols]
print("--- Top 5 campagnes par revenue ---")
print(top5) 
print("\n" + "-"*50 + "\n")

# Tableau croisé : canal (lignes) × segment (colonnes) → ROAS moyen
tableau_roas = pd.pivot_table(
df,
values='roas',
index='channel',
columns='segment',
aggfunc='mean'
).round(2)
print("--- Tableau croisé : ROAS moyen par canal et segment ---")
print(tableau_roas)
# new returning vip
# display 3.12 3.45 4.01
# email 4.23 4.87 5.34
# search 3.78 4.12 4.56
# social 2.90 3.21 3.88
print("\n" + "-"*50 + "\n")

# Spend total par canal × pays
tableau_spend = pd.pivot_table(
df,
values='spend',
index='channel',
columns='country',
aggfunc='sum',
margins=True, 
margins_name='Total'
).round(0)
print("--- Tableau croisé : Dépenses totales par canal et pays ---")
print(tableau_spend) 
print("\n" + "-"*50 + "\n")

# Définir la date comme index pour resample
df_ts = df.set_index('date').sort_index()

# ── Revenus par semaine ──────────────────────────────────────────
revenus_semaine = df_ts['revenue'].resample('W').sum()
print("--- Revenus par semaine (8 dernières semaines) ---")
print(revenus_semaine.tail(8)) # 8 dernières semaines
print("\n" + "-"*50 + "\n")

# ── Spend et revenue par mois ────────────────────────────────────
mensuel = df_ts[['spend', 'revenue', 'conversions']].resample('ME').sum()
# 'ME' = Month End — dernier jour du mois (pandas = 2.2)
# Ancienne syntaxe : 'M' (toujours valide)
# Calculer le ROAS mensuel depuis les totaux mensuels
mensuel['roas_mensuel'] = (mensuel['revenue'] / mensuel['spend']).round(2)
print("--- Statistiques mensuelles (6 derniers mois) ---")
print(mensuel.tail(6)) # 6 derniers mois
print("\n" + "-"*50 + "\n")

# ── Croiser resample et groupby ──────────────────────────────────
# Revenus mensuels par canal — un peu plus avancé
mensuel_canal = (
df.groupby([pd.Grouper(key='date', freq='ME'), 'channel'])
['revenue'].sum().unstack()
)
print("--- Évolution des revenus mensuels par canal (3 derniers mois) ---")
print(mensuel_canal.tail(3))
# channel display email search social
# date
# 2024-10-31 12450.0 45230.0 28900.0 18700.0
# 2024-11-30 11200.0 48100.0 31200.0 17400.0
# 2024-12-31 13800.0 52400.0 29700.0 20100.0
print("\n")

# ── Rapport de synthèse complet ──────────────────────────────────
print("="*50)
print("RAPPORT CAMPAIGNIQ — SYNTHÈSE")
print("="*50)
print(f"Période analysée : {df['date'].min().date()} → {df['date'].max().date()}")
print(f"Nombre de campagnes : {len(df):,}")
print(f"Spend total : {df['spend'].sum():,.0f} €")
print(f"Revenue total : {df['revenue'].sum():,.0f} €")
print(f"ROAS global : {df['revenue'].sum()/df['spend'].sum():.2f}")
print(f"Total conversions : {df['conversions'].sum():,}")
print(f"CAC moyen : {df['cac'].median():.2f} €")
print(f"Meilleur canal (ROAS) : {df.groupby('channel')['roas'].mean().idxmax()}")
print(f"Meilleur pays (revenue): {df.groupby('country')['revenue'].sum().idxmax()}") 
print("="*50)