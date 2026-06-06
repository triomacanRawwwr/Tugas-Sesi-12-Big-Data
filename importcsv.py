import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bigdata_no2"
)

query = """
SELECT
    year,
    latitude,
    longitude,
    no2
FROM data_no2_cleaned
"""

df = pd.read_sql(query, conn)

sample = df.sample(100000, random_state=42)

sample.to_csv(
    "no2_sample.csv",
    index=False
)

print("Sample berhasil dibuat")

conn.close()