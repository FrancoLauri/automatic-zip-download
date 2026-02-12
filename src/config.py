from pathlib import Path

BASE_URL = "https://www150.statcan.gc.ca/n1/pub/34-26-0001/342600012018001-eng.htm"

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
EXTRACTED_DIR = DATA_DIR / "extracted"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}