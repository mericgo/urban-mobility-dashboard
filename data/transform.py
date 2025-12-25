import pandas as pd

import pandas as pd

def transform(df: pd.DataFrame) -> pd.DataFrame:

    df["transaction_date"] = pd.to_datetime(
        dict(
            year=df["transaction_year"],
            month=df["transaction_month"],
            day=df["transaction_day"]
        ),
        errors="coerce"
    )


    df["age_group"] = df["age"].astype(str).str.strip()
    df.loc[df["age_group"].isin(["nan", "None"]), "age_group"] = None


    df["passenger_count"] = pd.to_numeric(df["passanger_cnt"], errors="coerce").fillna(0).astype(int)
    df["trip_count"] = pd.to_numeric(df["passage_cnt"], errors="coerce").fillna(0).astype(int)


    df = df.drop(columns=["passanger_cnt", "passage_cnt", "age"])

    print("Transform OK")
    return df


