import seaborn as sns
import matplotlib.pyplot as plt
planets = sns.load_dataset("planets")
df = planets.copy()

# Sadece Kategorik Değişkenler ve Özetleri
kat_df = df.select_dtypes(include=["object"])
#UYARI: Eğer object ==> category dönüşümü yapıldıysa object yerine category olarak ararız.
print(kat_df.head())
print("*"*70)

#Kategorik Değişkenin Sınıflarına ve Sınıf Sayısına Erişmek
print(kat_df["method"].unique()) #Method isimli kategorik değişkenin tüm sınıflarına ulaştık
print("*"*70)

print(kat_df["method"].value_counts().count()) #Method isimli kategorik değişkenin kaç farklı sınıfı olduğuna ulaştık
print("*"*70)

#Kategorik Değişkenin Sınıflarının Frekanslarına Erişmek
print(kat_df["method"].value_counts()) #Method isimli kategorik değişkenin sınıflarının frekanslarına ulaştık
print("*"*70)


kat_df["method"].value_counts().plot.barh()
plt.show()
#Barh sütun grafiği çizmeye yarar.