import zipfile
from pathlib import Path
from .config import RAW_DIR, EXTRACTED_DIR


def extract_all():
    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)

    for zip_file in RAW_DIR.glob("*.zip"):
        print(f"Extrayendo {zip_file.name}...")
        with zipfile.ZipFile(zip_file, "r") as zip_ref:
            zip_ref.extractall(EXTRACTED_DIR)
