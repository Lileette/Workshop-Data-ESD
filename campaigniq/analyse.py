import pandas as pd
import numpy as np

# ── 3.1 Lire le CSV généré ──────────────────────────────────────
df = pd.read_csv('campaigns.csv')

print("--- DIMENSIONS ---")
print("Dimensions :", df.shape) # Doit afficher (5050, 11)
print("\n--- 5 PREMIÈRES LIGNES ---")
print(df.head()) 

# ── 3.2 Explorer les données — les 4 réflexes essentiels ────────

# Réflexe 1 : Vue d'ensemble (structure, types de données et mémoire)
print("\n--- RÉFLEXE 1 : VUE D'ENSEMBLE (df.info()) ---")
df.info()

# Réflexe 2 : Statistiques descriptives (min, max, moyennes)
print("\n--- RÉFLEXE 2 : STATISTIQUES DESCRIPTIVES (df.describe()) ---")
print(df.describe())

# Réflexe 3 : Valeurs manquantes (compter les cases vides)
print("\n--- RÉFLEXE 3 : VALEURS MANQUANTES ---")
print(df.isnull().sum())

# Réflexe 4 : Doublons (compter les lignes identiques à 100%)
print("\n--- RÉFLEXE 4 : DOUBLONS ---")
print("Nombre de lignes dupliquées :", df.duplicated().sum())