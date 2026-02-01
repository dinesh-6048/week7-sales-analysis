import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    df["order_date"] = pd.to_datetime(df["order_date"])
    return df
