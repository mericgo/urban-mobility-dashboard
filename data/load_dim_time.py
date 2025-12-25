import pandas as pd
def load_dim_time(df, cursor):
    sql = """
        INSERT IGNORE INTO dim_time (year, month, day)
        VALUES (%s, %s, %s)
    """

    for _, row in df.iterrows():
        if row["transaction_date"] is not pd.NaT:
            cursor.execute(sql, (
                int(row["transaction_date"].year),
                int(row["transaction_date"].month),
                int(row["transaction_date"].day)
            ))

    print("dim_time OK")

