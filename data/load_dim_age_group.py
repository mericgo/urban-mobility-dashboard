import pandas as pd
def load_dim_age_group(df, cursor):
    age_groups = df[["age_group"]].dropna().drop_duplicates()

    sql = """
        INSERT IGNORE INTO dim_age_group (age_group)
        VALUES (%s)
    """

    for _, row in age_groups.iterrows():
        cursor.execute(sql, (row["age_group"],))

    print("dim_age_group OK")
