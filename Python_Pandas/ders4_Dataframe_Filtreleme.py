import numpy as np
import pandas as pd
from numpy.random import randn


df = pd.DataFrame(randn(4,3),["A","B","C","D"],["Column1","Column2","Column3"])
print(df)

print("*"*30)

print(df > -1) #Data değerlerimizden -1den büyük olanlar True küçük olanlar False döndürür.

print("*"*30)

booleanDf = df > 0
print(booleanDf)
#Filtrelenmiş dataframei başka bir dataframe olarak oluşturabiliriz.

print("*"*30)

print(df[booleanDf]) #True olanlar kendi değerlerinde kalırken False olanlar NAN olarak dönücek.

print("*"*30)

print(df[df > 0]) #True olanlar kendi değerlerinde kalırken False olanlar NAN olarak dönücek.

print("*"*30)

#!!!!!!!!!!!!!
print(df)
print(df["Column1"]>0) #Column1 değerlerinden 0dan büyük olanlar True diğerleri False döner.
print(df[df["Column1"] > 0]) #Yukarında olduğu gibi sadece True olanlar dönecek.Yani false olan index satırı dönmez.

print("*"*30)

print(df["Column2"]>0.5)
print(df[df["Column2"]>0.5])

print("*"*30)

print(df[(df["Column2"]>0.5) & (df["Column1"] > 0)])
#Ortak olanlar sadece gelir.

print(df[(df["Column2"]>0.5) | (df["Column1"] > 0)])
#Ortaklar ve ekstralar gelir.


print("*"*30)

print(df)
df["Column4"] = pd.Series(randn(4),["A","B","C","D"])
print(df)
#Yeni column ekleme işlemi gerçekleştirdik.
df["Column5"] =randn(4)
print(df)
#Daha kısa column ekleme yoludur.


df["Column6"] = ["newValue1","newValue2","newValue3","newValue4"]
print(df)



print(df.set_index("Column6"))
#Böyle kullanırsak istediğimiz bir sütunun değerlerini index olarak alabiliriz ve index yerine geçerler böylelikle.
#Ancak kalıcı olması istiyosak inplace=True parametresini kullanmalıyız.
print(df)
df.set_index("Column6",inplace=True) #Artık temmelli olarak index isimleri column6 değerlerinini isimlerinden oluşur.
print(df)

print(df.index.names)
#Tüm index isimlerini görebiliriz burada.Ama genel adlarını görürüz.