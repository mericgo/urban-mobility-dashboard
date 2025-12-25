import pandas as pd

def extract_data():
    df = pd.read_csv("data/metro_2024.csv")
    return df
