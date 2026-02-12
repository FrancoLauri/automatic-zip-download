from src.crawler import extract_links
from src.downloader import download_file
from src.extractor import extract_all
from src.config import BASE_URL

"""
def main():

    # 1️⃣ obtener links de provincias
    province_links = extract_links(BASE_URL)

    # filtramos solo los que parecen provincias}
    print("\n--- LINKS ENCONTRADOS EN BASE_URL ---")
    province_links = [link for link in province_links if "part" in link or "Island" in link or "Territory" in link]

    for province in province_links:
        print(f"Navegando: {province}")

        # 2️⃣ buscar zip dentro de la página de la provincia
        zip_links = extract_links(province, ".zip")

        for zip_url in zip_links:
            download_file(zip_url)

    # 3️⃣ extraer
    print(f"\nTotal encontrados: {len(province_links)}")
    extract_all()


if __name__ == "__main__":
    main()
"""
from src.crawler import extract_links
from src.downloader import download_file
from src.extractor import extract_all
from src.config import BASE_URL


def main():

    all_links = extract_links(BASE_URL)

    zip_links = [link for link in all_links if link.endswith(".zip")]

    print(f"\nZIP encontrados: {len(zip_links)}\n")

    for zip_url in zip_links:
        print(f"Descargando: {zip_url}")
        download_file(zip_url)

    extract_all()


if __name__ == "__main__":
    main()
