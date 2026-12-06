
import pyodbc
import os
from pathlib import Path
from dotenv import load_dotenv

# 1. Charger la configuration
base = Path(__file__).resolve().parent.parent

load_dotenv(base / ".env")

# 2. Parametres de connexion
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

# 3. Tester la connexion
try:
    conn = pyodbc.connect(connection_string, timeout=10)
    cursor = conn.cursor()

    print("Connexion a SQL Server reussie !")

    cursor.execute("SELECT DB_NAME()")
    print("Base de donnees :", cursor.fetchone()[0])

    cursor.execute(
        "SELECT COUNT(*) FROM dbo.Financial_Data"
    )
    print("Nombre de lignes :", cursor.fetchone()[0])

    cursor.close()
    conn.close()

    print("Connexion fermee avec succes !")

except pyodbc.Error as e:
    print("Erreur de connexion :", e)
    raise
