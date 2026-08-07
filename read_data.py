import pandas as pd

df = pd.read_csv("MOSFET_ID_VDS.csv")
print("===First 5 Rows of the DataFrame===")
print(df.head())
print(df.columns)
print(df.shape)
print(df.describe())