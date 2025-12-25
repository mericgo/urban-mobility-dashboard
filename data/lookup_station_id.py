def attach_station_id(df, cursor):
    cursor.execute("""
        SELECT station_id, station_number
        FROM dim_station
    """)

    mapping = {
        row[1]: row[0]  # station_number -> station_id
        for row in cursor.fetchall()
    }

    df["station_id"] = df["station_number"].map(mapping)

    return df
