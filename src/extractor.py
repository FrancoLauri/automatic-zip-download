import zipfile
from pathlib import Path
from .config import RAW_DIR, EXTRACTED_DIR


def extract_zip(zip_path):
    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Extrayendo {zip_path.name}...")

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(EXTRACTED_DIR)

    print(f"{zip_path.name} extraído correctamente.")
