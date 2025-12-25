import pandas as pd
def load_fact(df, cursor):
    sql_insert = """
        INSERT INTO fact_mobility
        (station_id, age_group_id, time_id, passenger_count, trip_count)
        VALUES (%s, %s, %s, %s, %s)
    """

    for _, row in df.iterrows():

        # -------------------------
        # ZORUNLU ALAN KONTROLÜ
        # -------------------------
        if pd.isna(row["station_number"]) or pd.isna(row["age_group"]) or pd.isna(row["transaction_date"]):
            continue

        # -------------------------
        # station_id
        # -------------------------
        cursor.execute(
            "SELECT station_id FROM dim_station WHERE station_number = %s",
            (row["station_number"],)
        )
        res = cursor.fetchone()
        if not res:
            continue
        station_id = res[0]

        # -------------------------
        # age_group_id
        # -------------------------
        cursor.execute(
            "SELECT age_group_id FROM dim_age_group WHERE age_group = %s",
            (row["age_group"],)
        )
        res = cursor.fetchone()
        if not res:
            continue
        age_group_id = res[0]

        # -------------------------
        # time_id
        # -------------------------
        cursor.execute(
            """
            SELECT time_id FROM dim_time
            WHERE year = %s AND month = %s AND day = %s
            """,
            (
                row["transaction_date"].year,
                row["transaction_date"].month,
                row["transaction_date"].day
            )
        )
        res = cursor.fetchone()
        if not res:
            continue
        time_id = res[0]

        # -------------------------
        # FACT INSERT
        # -------------------------
        cursor.execute(
            sql_insert,
            (
                station_id,
                age_group_id,
                time_id,
                int(row["passenger_count"]),
                int(row["trip_count"])
            )
        )

    print("fact_mobility OK")
