from src.crawler import extract_links
from src.downloader import download_file
from src.extractor import extract_zip
from src.config import BASE_URL
from src.merge import merge_all


def main():

    all_links = extract_links(BASE_URL)

    zip_links = [link for link in all_links if link.endswith(".zip")]
    #limito para testear
    zip_links = zip_links[:3]

    print(f"\nZIP encontrados: {len(zip_links)}\n")

    for zip_url in zip_links:
        try:
            zip_path = download_file(zip_url)

            extract_zip(zip_path)
            zip_path.unlink()
            print(f"{zip_path.name} eliminado para ahorrar espacio.\n")

        except Exception as e:
            print(f"Error procesando {zip_url}: {e}")
    
    merge_all()


if __name__ == "__main__":
    main()
