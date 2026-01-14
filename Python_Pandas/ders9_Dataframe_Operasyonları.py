import numpy as np
import pandas as pd

df = pd.DataFrame({
    "Column1":[1,2,3,4,5,6],
    "Column2":[100,100,200,300,300,100],
    "Column3":["Mustafa","Kamil","Emre","Ayşe","Murat","Zeynep"]
})
print(df)

print(df.head())
print(df.head(n=3))
#İLk n değeri gösterir.Dfault olarak n = 5.

print("*"*30)

print(df["Column2"].unique())
#Tekrarlı değerleri göstermez. Eşsiz olan değerleri bir kere gösterir.

print(df["Column2"].nunique())
#Kaç farklı eşsiz değer olduğunu gösterir.

print("*"*30)

print(df["Column2"].value_counts())
#Hangi değerlerden kaç tane olduğunu gösterir.

print("*"*30)

print(df[(df["Column1"] >= 4) & (df["Column2"] == 300)])
#Column2de 300 olan ve column1de 4ten büyük olan değerlerin satırlarını getirir.

print("*"*30)

#Girilen değerin 3 katını alan fonksiyon
def times3(x):
    return x*3

print(df["Column2"])
print(df["Column2"].apply(times3))
#Veriler üzerinde fonksiyon uyguladık
df["Column2"] = df["Column2"].apply(times3)

#BU işlemi lambda fonksiyon ile de yapılabilir.
print(df["Column2"].apply(lambda x : x*2))

print("*"*30)

print(df["Column3"].apply(len))
#Python içinde bulunan fonksiyonlarıda kullanabiliriz.

print("*"*30)
print("*"*30)

print(df)

df.drop("Column3",axis=1,inplace=True)
#3.sütunu sildik.
print(df)

print("*"*30)

print(df.columns)
#Sütunlarımızı gösterir.

print(df.index) #İndexleri obje olarak döndürür.
print(len(df.index)) #index sayımızı gösterir.
print(df.index.names) #İndexlerin isimlerini gösterir.

print("*"*30)

print(df.sort_values("Column2"))
#Column2 değerlerine göre küçükten büyüğe sıralar.

print(df.sort_values("Column2",ascending=False))
#Column2 değerlerine göre büyükten küçüğe sıralar.

print("*"*30)
print("*"*30)
print("*"*30)

df = pd.DataFrame({
    "Ay":["Mart","Nisan","Mayıs","Mart","Nisan","Mayıs","Mart","Nisan","Mayıs"],
    "Nem":[10,25,50,21,67,80,30,70,75],
    "Şehir":["Ankara","Ankara","Ankara","İstanbul","İstanbul","İstanbul","İzmir","İzmir","İzmir"]
})
print(df)

print("*"*30)

#Yukarıdaki karmaşık dataframei pivot table haline getirerek daha kolay okunabilir hale getirdik.
print(df.pivot_table(index="Ay",columns="Şehir",values="Nem"))