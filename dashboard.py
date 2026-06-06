import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
import numpy as np

# koneksi mysql
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bigdata_no2"
)

# data tren tahunan
query_tren = """
SELECT
    year,
    AVG(no2) AS avg_no2
FROM data_no2_cleaned
GROUP BY year
ORDER BY year
"""

avg_year = pd.read_sql(query_tren, conn)

# data heatmap & histogram
query_data = """
SELECT
    year,
    latitude,
    longitude,
    no2
FROM data_no2_cleaned
ORDER BY RAND()
LIMIT 100000
"""

df = pd.read_sql(query_data, conn)

# statistik ringkas
mean_no2 = df["no2"].mean()
max_no2 = df["no2"].max()
min_no2 = df["no2"].min()
std_no2 = df["no2"].std()

# membuat dashboard
fig, axs = plt.subplots(
    2,
    2,
    figsize=(16, 10)
)

fig.suptitle(
    "Dashboard Analisis NO₂ Asia Tenggara (2018-2024)",
    fontsize=18,
    fontweight="bold"
)

# 1. grafik tren
axs[0, 0].plot(
    avg_year["year"],
    avg_year["avg_no2"],
    marker="o"
)

axs[0, 0].set_title("Tren Rata-rata NO₂")

axs[0, 0].set_xlabel("Tahun")
axs[0, 0].set_ylabel("Rata-rata NO₂")

axs[0, 0].set_xticks(
    avg_year["year"]
)

axs[0, 0].grid(True)

# 2. histogram distribusi
axs[0, 1].hist(
    df["no2"],
    bins=50
)

axs[0, 1].set_title("Distribusi Konsentrasi NO₂")

axs[0, 1].set_xlabel("Nilai NO₂")
axs[0, 1].set_ylabel("Frekuensi")

# 3. heatmap seluruh data
hb = axs[1, 0].hexbin(
    df["longitude"],
    df["latitude"],
    C=df["no2"],
    gridsize=40,
    reduce_C_function=np.mean
)

axs[1, 0].set_title(
    "Heatmap Sebaran NO₂ (2018-2024)"
)

axs[1, 0].set_xlabel("Longitude")
axs[1, 0].set_ylabel("Latitude")

cbar = fig.colorbar(
    hb,
    ax=axs[1, 0]
)

cbar.set_label("NO₂")

# 4. statistik ringkas
axs[1, 1].axis("off")

stats = [
    ["Jumlah Sampel", f"{len(df):,}"],
    ["Mean NO₂", f"{mean_no2:.2e}"],
    ["Maximum NO₂", f"{max_no2:.2e}"],
    ["Minimum NO₂", f"{min_no2:.2e}"],
    ["Std Dev", f"{std_no2:.2e}"]
]

table = axs[1, 1].table(
    cellText=stats,
    colLabels=["Statistik", "Nilai"],
    loc="center"
)

table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1.3, 2)

axs[1, 1].set_title(
    "Statistik Ringkas"
)

# rapikan layout
plt.tight_layout()

# simpan dashboard
plt.savefig(
    "dashboard_no2.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# tutup koneksi
conn.close()