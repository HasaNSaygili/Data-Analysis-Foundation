import numpy as np
import pandas as pd
from numpy.random import randn

outerIndex = ["Group1","Group1","Group1","Group2","Group2","Group2","Group3","Group3","Group3"]
innerIndex = ["Index1","Index2","Index3","Index1","Index2","Index3","Index1","Index2","Index3"]

list(zip(outerIndex,innerIndex))
print(list(zip(outerIndex,innerIndex)))
#Listeleri zip fonksiyonu ile zipledik yani birleştirdik.Totalde 9 tane indeximiz oldu.

print("*"*30)

hierarchy = list(zip(outerIndex,innerIndex)) #Demetlerden oluşam bir liste oluşturduk.İçerisinde totalde 9 tane tuple var.
hierarchy = pd.MultiIndex.from_tuples(hierarchy)
print(hierarchy)
#Bu 9 demeti hiyerarşik şekilde yani önce group1 en son grouo3 olacak şekilde sıraladık.

print("*"*30)

df = pd.DataFrame(randn(9,3),hierarchy,columns=["Column1","Column2","Column3"])
#İlk parametre 9,3 çünkü 9 tane index var toplamda.
print(df)
#3 grup ve her grup içerisinde 3er tane indeximiz var.

print("*"*30)

print(df["Column1"])
#Column1'e ait tüm group ve dolayısıyla index değerleri geldi.

print("*"*30)

print(df.loc["Group1"])
#Group1'e ait dolayısıyla sadece ilk 3 indexe ait tüm değerler geldi.

print("*"*30)

print(df.loc[["Group1","Group2"]])
#Sadece Group1 ve Group2'ye ait değerler geldi.

print("*"*30)

print(df.loc["Group1"].loc["Index1"]["Column1"])
#Direkt olarak değere ulaşabiliriz.
#Group1 içindeki Index1 serisinin Column1'deki değerine ulaşabiliriz.

print("*"*30)

print(df.index.names)
#None döner çünkü daha ad vermedik

df.index.names = ["Groups","Indexes"]
print(df.index.names)
print(df)
#İsimlendirme yaptık.

print("*"*30)

print(df.loc["Group1"])
print(df.xs("Group1"))
#Aynı işlevi görürler.

print("*"*30)

print(df.loc["Group1"].loc["Index1"])
print(df.xs("Group1").xs("Index1"))
#Aynı işlevi görürler.

print("*"*30)

print(df.loc["Group1"].loc["Index1"]["Column1"])
print(df.xs("Group1").xs("Index1").xs("Column1"))
#Aynı işlevi görürler.

print("*"*30)

print(df.xs("Index1",level = "Indexes"))
#Level parametresi ile direkt grupları atlayıp 


print
("*******************************************************************")
m = np.random.randint(1,30,size=(10,3))
df1 = pd.DataFrame(m,columns=["var1","var2","var3"])
print(df1)
#loc ve iloc farkı
print("*********")
#loc: Tanımlandığı şekli ile seçim yapmak için kullanılır.
print(df1.loc[0:3])
#İki sınırda dahil edilir.

print("*********")
print(df1.loc[:3,"var3"])

print("*********")
#iloc: Alışık olduğumuz indexleme mantığı ile seçim yapar.
print(df1.iloc[0:3])
#İlk sınır daihldir ama sondaki sınır dahil değildir.

print("*********")
#print(df1.iloc[:3,"var3"]) !!!!!!!!!!!!!!!!!!!!!!!
#Değişkenlerle ilgili mutlak bir arama yaparsak loc kullanmamız gerekir.Dolayısıyla bu işlem hata verir.Veya alterantif olarak aşağıdaki gibi işlem yaparız.
print(df1.iloc[:3]["var3"])