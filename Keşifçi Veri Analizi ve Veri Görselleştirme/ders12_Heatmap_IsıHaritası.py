import seaborn as sns
import matplotlib.pyplot as plt
flights = sns.load_dataset("flights")
df = flights.copy()

print(df.head())

print(df.describe().T)

print(df.shape)

print(df.dtypes)

print(df["month"].value_counts())

#Heatmap fonksiyonu bizden daha düzenli bir dataframe ister.
#O nedenle verilerimizi bir pivot tablea dönüştürerek daha okunaklı hale getirdik.
df = df.pivot_table("passengers",index="month",columns="year")
print(df)

sns.heatmap(df)
plt.show()

sns.heatmap(df,annot=True,fmt="d")
plt.show()

sns.heatmap(df,annot=True,fmt="d",linewidths=.5)
plt.show()
