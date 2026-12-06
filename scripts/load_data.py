import pandas as pd
import pyodbc
import os
from pathlib import Path
from dotenv import load_dotenv

# 1. Charger les donnees enrichies
base = Path(__file__).resolve().parent.parent
file = base / "data" / "BTC_USD_enriched.csv"

df = pd.read_csv(file)

# Convertir les dates en UTC sans fuseau horaire
df["Date"] = pd.to_datetime(
    df["Date"], utc=True
).dt.tz_localize(None)


# 2. Connexion a SQL Server

load_dotenv(base / ".env")

server = os.environ["SQL_SERVER"]
database = os.environ["SQL_DATABASE"]
driver = os.environ["SQL_DRIVER"]

connection_string = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)
  
# 3. Requete MERGE
query = """
MERGE dbo.Financial_Data AS T
USING (
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
) AS S (
    Symbol, [Date], [Open], High, Low,
    [Close], Volume, RSI, MACD,
    MACD_Signal, MACD_Histogram, Trend
)
ON T.Symbol = S.Symbol
AND T.[Date] = S.[Date]

WHEN MATCHED THEN
    UPDATE SET
        T.[Open] = S.[Open],
        T.High = S.High,
        T.Low = S.Low,
        T.[Close] = S.[Close],
        T.Volume = S.Volume,
        T.RSI = S.RSI,
        T.MACD = S.MACD,
        T.MACD_Signal = S.MACD_Signal,
        T.MACD_Histogram = S.MACD_Histogram,
        T.Trend = S.Trend,
        T.Updated_At = SYSUTCDATETIME()

WHEN NOT MATCHED THEN
    INSERT (
        Symbol, [Date], [Open], High, Low,
        [Close], Volume, RSI, MACD,
        MACD_Signal, MACD_Histogram, Trend
    )
    VALUES (
        S.Symbol, S.[Date], S.[Open],
        S.High, S.Low, S.[Close],
        S.Volume, S.RSI, S.MACD,
        S.MACD_Signal, S.MACD_Histogram,
        S.Trend
    );
"""

# Convertir les valeurs manquantes en NULL SQL
def clean(value):
    return None if pd.isna(value) else float(value)

# 4. Charger les donnees
conn = pyodbc.connect(connection_string)

try:
    cursor = conn.cursor()

    print("Connexion a SQL Server reussie !")
    print("Chargement des donnees en cours...")

    for row in df.itertuples(index=False):
        cursor.execute(
            query,
            str(row.Symbol),
            row.Date.to_pydatetime(),
            float(row.Open),
            float(row.High),
            float(row.Low),
            float(row.Close),
            None if pd.isna(row.Volume) else int(row.Volume),
            clean(row.RSI),
            clean(row.MACD),
            clean(row.MACD_Signal),
            clean(row.MACD_Histogram),
            str(row.Trend)
        )

    conn.commit()

    print("Chargement termine avec succes !")
    print("Observations traitees :", len(df))

    cursor.execute(
        "SELECT COUNT(*) FROM dbo.Financial_Data"
    )

    print("Nombre de lignes dans SQL Server :",
          cursor.fetchone()[0])

except Exception as e:
    conn.rollback()
    print("Erreur :", e)
    raise

finally:
    conn.close()
    print("Connexion fermee.")
