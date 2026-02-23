import requests
from pathlib import Path
from .config import RAW_DIR, HEADERS


def download_file(url):
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    filename = url.split("/")[-1]
    file_path = RAW_DIR / filename

    print(f"Descargando {filename}...")

    response = requests.get(url, headers=HEADERS, stream=True)
    response.raise_for_status()

    with open(file_path, "wb") as f:
        for chunk in response.iter_content(8192):
            f.write(chunk)

    print(f"Guardado en {file_path}")
    return file_path
