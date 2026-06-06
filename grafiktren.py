import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt

# Koneksi MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bigdata_no2"
)

# Ambil data
query = """
SELECT year, no2
FROM data_no2_cleaned
"""

df = pd.read_sql(query, conn)

# Rata-rata per tahun
avg_year = df.groupby('year')['no2'].mean().reset_index()

# Plot
plt.figure(figsize=(10,5))

plt.plot(
    avg_year['year'],
    avg_year['no2'],
    marker='o',
    linewidth=2
)

plt.title('Tren Rata-rata Konsentrasi NO₂ (2018-2024)')
plt.xlabel('Tahun')
plt.ylabel('Rata-rata NO₂')

plt.xticks(avg_year['year'])
plt.grid(True)

plt.tight_layout()
plt.show()

conn.close()