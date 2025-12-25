import mysql.connector
from data.extract import extract_data
from data.transform import transform
from data.load_dim_station import load_dim_station
from data.load_dim_age_group import load_dim_age_group
from data.load_dim_time import load_dim_time
from data.load_fact import load_fact

def run_etl():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="urban_mobility_dw"
    )
    cursor = conn.cursor()

    df = extract_data()
    print("Extract OK")

    df = transform(df)
    print("Transform OK")

    load_dim_station(df, cursor)
    load_dim_age_group(df, cursor)
    load_dim_time(df, cursor)
    load_fact(df, cursor)

    conn.commit()
    cursor.close()
    conn.close()
