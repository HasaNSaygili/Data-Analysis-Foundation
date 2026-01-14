import seaborn as sns
import pandas as pd

df = sns.load_dataset("planets")
print(df.head())

print(df.shape)

print(df["distance"].mean())

print(df["distance"].count())

print(df["distance"].min())

print(df["distance"].max())

print(df["distance"].sum())

print(df["distance"].std())

print(df["distance"].var())

#Tüm sutun değerleri için betimsel istatistiklerin hepsini gösterir.
print(df.describe())
print(df.describe().T)

print(df.dropna().describe().T)

#GRUPLAMA

df1 = pd.DataFrame({"gruplar":["A","B","C","A","B","C"],
                    "veri":[10,11,52,23,43,55]},columns=["gruplar","veri"])

print(df1)

print(df1.groupby("gruplar").mean())

print(df1.groupby("gruplar").sum())

df = sns.load_dataset("planets")
print(df.head())

print(df.groupby("method").sample())

print(df.groupby("method")["orbital_period"].mean())

