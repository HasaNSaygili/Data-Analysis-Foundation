import numpy as np
import pandas as pd

dataset1 = {
    "A": ["A1","A2","A3","A4"],
    "B": ["B1","B2","B3","B4"],
    "C": ["C1","C2","C3","C4"]
}
dataset2 = {
    "A": ["A5","A6","A7","A8"],
    "B": ["B5","B6","B7","B8"],
    "C": ["C5","C6","C7","C8"]
}
df1 = pd.DataFrame(dataset1,index=[1,2,3,4])
df2 = pd.DataFrame(dataset2,index=[1,2,3,4])

print(df1)

print("*"*30)

print(df2)

print("*"*30)

#Concatenate =Toplama

print(pd.concat([df1,df2]))
#Default olarak axis=0 gelir ve index yani satırlara göre toplar.
print(pd.concat([df1,df2],ignore_index=True)) #Satır indexlerini görmezden gelir ve alt alta devam eder.

print("*"*30)

print(pd.concat([df1,df2],axis=1))
#Sütunları yan yana ekledi.
#Ama nan değerler ortaya çıkmış oldu.


print("*"*30)
print("*"*30)


#JOIN İŞLEMLERİ
#Indexler üzerinden ekleme yapar.

dataset3 = {
    "A" : ["A1","A2","A3","A4"],
    "B" : ["B1","B2","B3","B4"]
}

dataset4 = {
    "X" : ["X1","X2","X3"],
    "Y" : ["Y1","Y2","Y3"]
}

df3 = pd.DataFrame(dataset3,index=[1,2,3,4])
df4 = pd.DataFrame(dataset4,index=[1,2,3])

print(df3)
print(df4)

print("*"*30)

#Default olarak left join yapar.
print(df3.join(df4))
#Ortak ve df3ü alır ama indexe göre.

print(df4.join(df3))
#Ortak ve df4ü alır ama indexe göre.

print(pd.concat([df1,df2],join="inner"))

#print(pd.concat([df1,df2], join_axes=[df2.columns]))
#Farklı sütunlar varsa hangilerini kullanalım sorusuna cevaptır.

print("*"*30)
print("*"*30)

#Merge İŞLEMLERİ
#Columnlar üzerinden ekleme yapar.

dataset5 = {
    "A": ["A1","A2","A3"],
    "B": ["B1","B2","B3"],
    "anahtar": ["K1","K2","K3"]
}
dataset6 = {
    "X": ["X1","X2","X3","X4"],
    "Y": ["Y1","Y2","Y3","Y4"],
    "anahtar": ["K1","K2","K5","K4"]
}

df5 = pd.DataFrame(dataset5,index=[1,2,3])
df6 = pd.DataFrame(dataset6,index=[1,2,3,4])

print(df5)
print(df6)

print("*"*30)



#Default olarak inner join yapar yani ortakları alır.
print(pd.merge(df5,df6,on="anahtar"))
#K1,K2 VE K3 ANAHTARLARI ORTAK OLDUĞU İÇİN O ANAHTARLARIN DEĞERLERİNİ GETİRDİ.