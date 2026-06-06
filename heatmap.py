import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
import numpy as np
import os

# koneksi mysql
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bigdata_no2"
)

# buat folder output
output_folder = "heatmap_output"

os.makedirs(output_folder, exist_ok=True)

# daftar tahun
years = [2018, 2019, 2020, 2021, 2022, 2023, 2024]

# loop per tahun
for year in years:

    print(f"\nMembuat Heatmap Tahun {year}...")

    query = f"""
    SELECT latitude, longitude, no2
    FROM data_no2_cleaned
    WHERE year = {year}
    LIMIT 30000
    """

    df = pd.read_sql(query, conn)

    # cek data kosong
    if df.empty:
        print(f"Tidak ada data untuk tahun {year}")
        continue

    plt.figure(figsize=(10, 8))

    hb = plt.hexbin(
        df['longitude'],
        df['latitude'],
        C=df['no2'],
        gridsize=40,
        reduce_C_function=np.mean
    )

    plt.colorbar(
        hb,
        label='Rata-rata Konsentrasi NO₂'
    )

    # batas Asia Tenggara
    plt.xlim(90, 150)
    plt.ylim(-15, 25)

    plt.title(
        f'Heatmap Konsentrasi NO₂ Asia Tenggara ({year})',
        fontsize=14
    )

    plt.xlabel('Longitude')
    plt.ylabel('Latitude')

    plt.grid(
        alpha=0.3
    )

    plt.tight_layout()

    # nama file output
    filename = os.path.join(
        output_folder,
        f'heatmap_{year}.png'
    )

    plt.savefig(
        filename,
        dpi=300,
        bbox_inches='tight'
    )

    plt.close()

    print(f"✓ Berhasil disimpan: {filename}")

# tutup koneksi
conn.close()

print("\n===================================")
print("SEMUA HEATMAP BERHASIL DIBUAT")
print("===================================")