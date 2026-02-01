import numpy as np

def clean_data(df):
    df = df.drop_duplicates()

    for col in df.select_dtypes(include=[np.number]):
        df[col].fillna(df[col].median(), inplace=True)

    for col in df.select_dtypes(include=["object"]):
        df[col].fillna(df[col].mode()[0], inplace=True)

    return df
