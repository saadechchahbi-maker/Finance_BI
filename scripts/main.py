
import subprocess
import sys
import time
import logging
from pathlib import Path
from datetime import datetime

# 1. Configuration des chemins
BASE_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = BASE_DIR / "scripts"
LOGS_DIR = BASE_DIR / "logs"

LOGS_DIR.mkdir(exist_ok=True)

# 2. Configuration du fichier log
log_file = LOGS_DIR / f"pipeline_{datetime.now():%Y-%m-%d}.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)

# 3. Liste des scripts ETL
scripts = [
    "extract_data.py",
    "transform_data.py",
    "load_data.py"
]

# 4. Demarrage du pipeline
start_time = time.perf_counter()

logging.info("=" * 50)
logging.info("DEMARRAGE DU PIPELINE FINANCE BI")
logging.info("=" * 50)

try:

    for script in scripts:

        logging.info(f"Execution de {script}...")

        script_start = time.perf_counter()

        result = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / script)],
            cwd=BASE_DIR,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            env={
                **__import__("os").environ,
                "PYTHONIOENCODING": "utf-8"
            },
            timeout=600
        )

        if result.stdout:
            logging.info("\n" + result.stdout)

        result.check_returncode()

        duration = time.perf_counter() - script_start

        logging.info(
            f"{script} : SUCCES ({duration:.2f} secondes)"
        )

    total_duration = time.perf_counter() - start_time

    logging.info("=" * 50)
    logging.info("PIPELINE ETL TERMINE AVEC SUCCES !")
    logging.info(f"Duree totale : {total_duration:.2f} secondes")
    logging.info("=" * 50)

except Exception:

    logging.exception("ERREUR DANS LE PIPELINE ETL")
    logging.error("PIPELINE INTERROMPU")

    sys.exit(1)
