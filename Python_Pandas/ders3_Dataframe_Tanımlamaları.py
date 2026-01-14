#Dataframe bir çok serinin ayni veri kümesinde bulunmasına denilir.

import numpy as np
import pandas as pd
from numpy.random import randn

print(randn(3))
#0'ın etrafında 3 tane sayı üretir.

print("*"*30)

df = pd.DataFrame(data=randn(3,3),index=["A","B","C"],columns=["Column1","Column2","Column3"])
print(df)
#Dataframe tanımladık. Ama dikkat edelim girdiğmiz uzunluklar eşleşmeli.
#Dataframelerde her column ve her index satırı birer seriden ibarettir.

print("*"*30)

print(df.columns) #Sütun isimlerini gösterir.

print(df["Column1"])
print(df["Column2"])
print(df["Column3"])
print(type(df["Column2"]))
#Columnları getirebiliriz.

print("*"*30)

print(df.loc["A"])
print(df.loc["B"])
print(df.loc["C"])
#İndex satırlarını getirebiliriz.
print(df.iloc[0]) #Aynı işlevi görür

print("*"*30)

print(df[["Column1","Column2"]])
#Columnları çoklu şekilde getirebiliriz.Birden fazla olabilirler.
#Olmayan column çağırırsak KeyError hatası alırız.

print("*"*30)

print(df)
df["Column4"] = pd.Series(randn(3),["A","B","C"]) #Yeni column ekledik.
print(df)

print("*"*30)

df["Column5"] = df["Column1"] + df["Column2"] +df["Column3"] #Yeni column ekledik.
print(df)

print("*"*30)


print(df.drop("Column5",axis=1))
#Axis değeri default olarak 0 gelir o da index kısmında arar ama eğer axis=1 değerini verirsek sütunlarda arar.
print(df)

#!!!!!!!!!ÖNEMLİ
#Eğer inplace parametresini vermezsek işlem gerçek dataframe üzerinde etki etmez sadece anlık bir görüntü oluşturur.

df.drop("Column5",axis=1,inplace=True)
print(df)
#Inplace True dediğimiz için ana dataframe üzerinde etki etti ve Column5 silindi.

print("*"*30)

print(df.loc["A","Column1"])
#Direkt olarak değer bulmak istersek böyle kullanırız.
#A indexinin Column1deki değeri gelir.
print(df.loc["B","Column2"])
#B indexinin Column2deki değeri gelir.

print("*"*30)

#Birden fazla sütunun birden fazla satırını almak için yapılır.
print(df.loc[["A","B"],["Column1","Column3"]])


print("**********************************************************")
#ÖZELLİKLERE ERİŞME
print(df)
print(type(df))

print(df.axes) #Satır ve sütun bilgilerini gösterir.

print(df.shape) #Dataframenin kaça kaç olduğunu yani boyut bilgisini gösterir.

print(df.ndim) #Kaç boyutlu olduğunu gösterir.

print(df.size) #Toplam eleman sayısını verir.

print(df.values) #Değerleri numpy arrayine koyar ve döndürür.

print(df.head)

print(df.tail)


#ELEMAN İŞLEMLERİ
print("*****************************")

s1 = np.random.randint(10,size=5)
s2 = np.random.randint(10,size=5)
s3 = np.random.randint(10,size=5)

sozluk = {"var1":s1,"var2":s2,"var3":s3}
print(sozluk)

df1 = pd.DataFrame(sozluk,index=[1,2,3,4,5])
print(df1)

print(df1[0:1])

print(df1.index) 
df1.index=["a","b","c","d","e"] #İNDEX DEĞERLERİNİ GÜNCELLEDİK.
print(df1)

print(df1["c":"e"])

#!!!eleman silme
df1.drop("a",axis=0,inplace=True)  #Kalıcı olması için inplace=True ifadesi gereklidir.
print(df1)

df1.drop(["c","e"],axis=0,inplace=True)
print(df1)

#Eleman sorgulama
print("var1" in df1)
print("b" in df1)
#SÜTUNLARDA ELEMAN ARAMAK İÇİN YAPILIR.

df1["var4"] = df1["var1"]+df1["var2"]
print(df1)

df1.drop("var3",axis=1,inplace=True)
print(df1)

print(df1.drop(["var1","var4"],axis=1))
print(df1)
