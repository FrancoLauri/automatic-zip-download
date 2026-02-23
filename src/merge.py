import geopandas as gpd
import pandas as pd
from pathlib import Path
from .config import EXTRACTED_DIR, DATA_DIR


def merge_all():

    gpkg_files = list(EXTRACTED_DIR.glob("*.gpkg"))

    if not gpkg_files:
        print("No se encontraron archivos para unir.")
        return

    print(f"\nUnificando {len(gpkg_files)} archivos...\n")

    gdfs = []

    total_records = 0

    for file in gpkg_files:
        print(f"Leyendo {file.name}...")
        gdf = gpd.read_file(file)
        total_records += len(gdf)
        gdfs.append(gdf)

    merged = gpd.GeoDataFrame(
        pd.concat(gdfs, ignore_index=True),
        crs=gdfs[0].crs
    )

    output_path = DATA_DIR / "odb_canada_merged.gpkg"
    merged.to_file(output_path, driver="GPKG")

    print(f"\nTotal registros combinados: {len(merged)}")
    print(f"Archivo final guardado en: {output_path}")

    # eliminar archivos individuales
    for file in gpkg_files:
        file.unlink()
        print(f"{file.name} eliminado.")

    print("\nProceso completo.")

    return output_path, gpkg_files