
import pandas as pd
import numpy as np
from pathlib import Path

# 1. Chemins des fichiers
base = Path(__file__).resolve().parent.parent
input_file = base / "data" / "BTC_USD.csv"
output_file = base / "data" / "BTC_USD_enriched.csv"

# 2. Charger les donnees brutes
df = pd.read_csv(input_file)

df["Date"] = pd.to_datetime(df["Date"], utc=True)
df = df.sort_values("Date")
df = df.drop_duplicates(subset=["Date"])
df = df.reset_index(drop=True)

# 3. Calcul du RSI (14) - methode de Wilder
delta = df["Close"].diff()

gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)

period = 14

avg_gain = gain.copy() * np.nan
avg_loss = loss.copy() * np.nan

if len(df) > period:
    avg_gain.iloc[period] = gain.iloc[1:15].mean()
    avg_loss.iloc[period] = loss.iloc[1:15].mean()

    for i in range(period + 1, len(df)):
        avg_gain.iloc[i] = (
            avg_gain.iloc[i-1] * 13 + gain.iloc[i]
        ) / 14

        avg_loss.iloc[i] = (
            avg_loss.iloc[i-1] * 13 + loss.iloc[i]
        ) / 14

rs = avg_gain / avg_loss

df["RSI"] = 100 - (100 / (1 + rs))

df.loc[(avg_loss == 0) & (avg_gain > 0), "RSI"] = 100
df.loc[(avg_gain == 0) & (avg_loss > 0), "RSI"] = 0
df.loc[(avg_gain == 0) & (avg_loss == 0), "RSI"] = 50

# 4. Calcul du MACD
ema12 = df["Close"].ewm(
    span=12, adjust=False, min_periods=12
).mean()

ema26 = df["Close"].ewm(
    span=26, adjust=False, min_periods=26
).mean()

df["MACD"] = ema12 - ema26

# 5. Ligne de signal
df["MACD_Signal"] = df["MACD"].ewm(
    span=9, adjust=False, min_periods=9
).mean()

# 6. Histogramme
df["MACD_Histogram"] = (
    df["MACD"] - df["MACD_Signal"]
)

# 7. Classification de la tendance
conditions = [
    (df["RSI"] > 50) &
    (df["MACD"] > df["MACD_Signal"]),

    (df["RSI"] < 50) &
    (df["MACD"] < df["MACD_Signal"])
]

df["Trend"] = np.select(
    conditions,
    ["Bullish", "Bearish"],
    default="Neutral"
)

# Indicateurs pas encore disponibles
missing = df[["RSI", "MACD_Signal"]].isna().any(axis=1)
df.loc[missing, "Trend"] = "Unknown"

# 8. Ajouter le symbole financier
df.insert(0, "Symbol", "BTC-USD")

# 9. Sauvegarder les donnees enrichies
df.to_csv(output_file, index=False)

# 10. Afficher les resultats
print("\n=== DONNEES ENRICHIES ===")
print(df.tail(10).to_string(index=False))

print("\n=== REPARTITION DES TENDANCES ===")
print(df["Trend"].value_counts())

print("\nNombre de lignes :", len(df))
print("Nombre de colonnes :", len(df.columns))

print("\nTransformation terminee avec succes !")
print("Fichier :", output_file)
