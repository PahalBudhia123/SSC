import numpy as np
import pandas as pd

def add_cyclical_features(df:pd.DataFrame):
    df = df.copy()

    df["month_sin"] = np.sin(2*np.pi*df["month"]/12)
    df["month-cos"] = np.cos(2*np.pi*df["month"]/12)

    df["week_sin"] = np.sin(2*np.pi*df["day_of_week"]/7)
    df["week_cos"] = np.cos(2*np.pi*df["day_of_week"]/7)

    df = df.drop(columns=["month", "day_of_week"])

    return df