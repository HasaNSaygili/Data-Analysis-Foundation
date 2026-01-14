import seaborn as sns
planets = sns.load_dataset("planets")
print(planets.head())
print("*"*70)


#İlk sorulacak soru şudur: Veri setinin hikayesi nedir?

df = planets.copy()
print(df.head())
print("*"*70)
print(df.tail())
print("*"*70)


# Veri setinin yapısal bilgileri

print(df.info())
print("*"*70)
#object veri tipi kategorik değişkendir. object dışındaki tüm değşkenler sürekli veya kesik değişkenlerdir.
print(df.dtypes)
print("*"*70)

#Bazen object tipini category tipine değiştirmemiz gerekir. Çoğu gelişmiş sistem zaten kategorik olduğunu anlar ama bazen string olarak algılanıp sorun çıkartabilir. O nedenle manuel olarak dönüşüm yapmak daha sağlıklıdır.
import pandas as pd
df.method = pd.Categorical(df.method)
print(df.dtypes)
print("*"*70)