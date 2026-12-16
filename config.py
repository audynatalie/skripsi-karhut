"""Path proyek skripsi-karhut yang bisa dipakai bersama oleh notebook baru.

Notebook lama tidak memakai file ini (path-nya dicari sendiri di sel awal),
supaya hasil eksperimen yang sudah tersimpan tidak berubah.

Pemakaian di notebook baru (di dalam notebooks/<tahap>/):

    import sys
    from pathlib import Path
    sys.path.insert(0, str(next(p for p in [Path.cwd(), *Path.cwd().parents]
                                if (p / "config.py").exists())))
    from config import PROJECT_ROOT, DATA_DIR, RESULTS_DIR
"""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
INTERMEDIATE_DIR = DATA_DIR / "intermediate"
PROCESSED_DIR = DATA_DIR / "processed"
REGIONAL_DATASET = PROCESSED_DIR / "regional_025" / "karhut_ml_dataset_regional_025.csv"

RESULTS_DIR = PROJECT_ROOT / "model_results"
SRC_DIR = PROJECT_ROOT / "src"  # modul karhut (spatial, wind, evaluation)

# Pembagian waktu (domain regional T2, grid 0.25°)
TRAIN_PERIOD = ("2026-05-08", "2026-07-31")   # Mei–Juli: pelatihan
DEV_PERIOD = ("2026-08-01", "2026-08-31")     # Agustus: development
TEST_PERIOD = ("2026-09-01", "2026-09-09")    # September: held-out (sudah dipakai NB21/NB31)
