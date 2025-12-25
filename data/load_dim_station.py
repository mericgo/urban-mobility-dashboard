def load_dim_station(df, cursor):
    stations = (
        df[[
            "station_number",
            "station_name",
            "line",
            "town",
            "latitude",
            "longitude"
        ]]
        .dropna(subset=["station_number"])  # station_number yoksa alma
        .drop_duplicates(subset=["station_number"])
    )

    sql = """
        INSERT IGNORE INTO dim_station
        (station_number, station_name, line, town, latitude, longitude)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    for _, row in stations.iterrows():
        cursor.execute(sql, (
            row["station_number"],
            row["station_name"] if row["station_name"] == row["station_name"] else None,
            row["line"] if row["line"] == row["line"] else None,
            row["town"] if row["town"] == row["town"] else None,
            float(row["latitude"]) if row["latitude"] == row["latitude"] else None,
            float(row["longitude"]) if row["longitude"] == row["longitude"] else None
        ))

    print("dim_station OK")
