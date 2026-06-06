import pandas as pd
import mysql.connector

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

from plotly.subplots import make_subplots
import plotly.graph_objects as go

# koneksi mysql
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bigdata_no2"
)

# sample data
query = """
SELECT
    year,
    latitude,
    longitude,
    no2
FROM data_no2_cleaned
ORDER BY RAND()
LIMIT 100000
"""

df = pd.read_sql(query, conn)

conn.close()

# statistik tahunan
trend = (
    df.groupby("year")["no2"]
    .mean()
    .reset_index()
)

# k-means clustering
features = df[["latitude", "longitude", "no2"]]

scaler = StandardScaler()

scaled = scaler.fit_transform(features)

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["cluster"] = kmeans.fit_predict(scaled)

cluster_avg = (
    df.groupby("cluster")["no2"]
    .mean()
    .reset_index()
)

cluster_count = (
    df["cluster"]
    .value_counts()
    .sort_index()
)

# dashboard plotly
fig = make_subplots(
    rows=2,
    cols=2,
    subplot_titles=(
        "Tren Rata-rata NO₂ per Tahun",
        "Distribusi NO₂",
        "Sebaran Cluster",
        "Rata-rata NO₂ per Cluster"
    )
)

# 1. tren tahunan
fig.add_trace(
    go.Scatter(
        x=trend["year"],
        y=trend["no2"],
        mode="lines+markers",
        name="Avg NO₂"
    ),
    row=1,
    col=1
)

# 2. histogram
fig.add_trace(
    go.Histogram(
        x=df["no2"],
        nbinsx=50,
        name="Distribusi"
    ),
    row=1,
    col=2
)

# 3. cluster scatter
for c in sorted(df["cluster"].unique()):

    subset = df[df["cluster"] == c]

    fig.add_trace(
        go.Scatter(
            x=subset["longitude"],
            y=subset["latitude"],
            mode="markers",
            name=f"Cluster {c}",
            marker=dict(size=4),
            showlegend=True
        ),
        row=2,
        col=1
    )

# 4. avg no2 cluster
fig.add_trace(
    go.Bar(
        x=cluster_avg["cluster"].astype(str),
        y=cluster_avg["no2"],
        name="Avg NO₂"
    ),
    row=2,
    col=2
)

# layout
fig.update_layout(
    height=900,
    width=1400,
    title="Dashboard Analisis Konsentrasi NO₂ Asia Tenggara (2018–2024)",
    template="plotly_white"
)

fig.write_html("dashboard_no2_interaktif.html")

fig.show()