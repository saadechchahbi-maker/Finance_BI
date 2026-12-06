
import yfinance as yf
import pandas as pd
import time
from pathlib import Path

# 1. Configuration
symbol = "BTC-USD"

base = Path(__file__).resolve().parent.parent
output = base / "data" / "BTC_USD.csv"

columns = ["Date", "Open", "High", "Low", "Close", "Volume"]

MAX_RETRIES = 3
RETRY_DELAY = 15
TIMEOUT = 30

# 2. Extraction Yahoo Finance avec nouvelles tentatives
print("Extraction des donnees Yahoo Finance...")

data = pd.DataFrame()

for attempt in range(1, MAX_RETRIES + 1):

    print(f"Tentative {attempt}/{MAX_RETRIES}...")

    try:

        data = yf.Ticker(symbol).history(
            period="30d",
            interval="1h",
            auto_adjust=False,
            timeout=TIMEOUT
        )

        if data.empty:
            raise RuntimeError("Aucune donnee recuperee.")

        print("Connexion Yahoo Finance reussie !")
        break

    except Exception as error:

        print(f"Erreur tentative {attempt} : {error}")

        if attempt < MAX_RETRIES:

            print(f"Nouvelle tentative dans {RETRY_DELAY} secondes...")
            time.sleep(RETRY_DELAY)

        else:

            raise RuntimeError(
                "Echec de Yahoo Finance apres 3 tentatives. "
                "Ancien historique conserve."
            ) from error

# 3. Verification des donnees
if data.empty:
    raise RuntimeError("Aucune donnee recuperee.")

# 4. Selection des attributs
data = data[["Open", "High", "Low", "Close", "Volume"]]
data = data.reset_index()
data = data.rename(columns={"Datetime": "Date"})

data["Date"] = pd.to_datetime(data["Date"], utc=True)

data = data[columns]

# 5. Exclure les bougies non cloturees
current_hour = pd.Timestamp.now(tz="UTC").floor("h")

data = data[data["Date"] < current_hour]

data = data.dropna(
    subset=["Date", "Open", "High", "Low", "Close"]
)

if data.empty:
    raise RuntimeError("Aucune observation cloturee disponible.")

print("Observations recuperees :", len(data))

# 6. Recuperer et conserver l'historique
if output.exists():

    old_data = pd.read_csv(output)

    old_data["Date"] = pd.to_datetime(
        old_data["Date"], utc=True
    )

    old_data = old_data[columns]

    print("Ancien historique :", len(old_data))

    data = pd.concat(
        [old_data, data],
        ignore_index=True
    )

# 7. Nettoyer les donnees
data = data[data["Date"] < current_hour]

data = data.drop_duplicates(
    subset=["Date"],
    keep="last"
)

data = data.sort_values("Date")
data = data.reset_index(drop=True)

# 8. Verifier les heures manquantes
gaps = data["Date"].diff() > pd.Timedelta(hours=1)

print("Interruptions horaires detectees :", gaps.sum())

# 9. Sauvegarder l'historique
output.parent.mkdir(parents=True, exist_ok=True)

temp_file = output.with_suffix(".tmp")

data.to_csv(temp_file, index=False)
temp_file.replace(output)

# 10. Afficher les resultats
print("\n=== DERNIERES OBSERVATIONS ===")
print(data.tail().to_string(index=False))

print("\nNombre total de lignes :", len(data))
print("Premiere date :", data["Date"].min())
print("Derniere date :", data["Date"].max())

print("\nExtraction terminee avec succes !")
print("Fichier :", output)
