import numpy as np
import pandas as pd

labels_list = ["Mustafa","Kemal","Murat","Kadir","Zeynep"]
data_list = [10,20,30,40,50]
#Pandas serileri index ve değerlerden oluşan array gibi düşünülebilir.

print("*"*30)

print(pd.Series(data=data_list,index=labels_list))
#İndexlerimiz label_list elemanlarından oluşacak
#Datalarımız ise data_list elemanlarından oluşacak

print("*"*30)

print(pd.Series(data=data_list))
#Bu şekilde sadece data verip index vermezsek default olarak index 0dan başlayıp devam eder.

print("*"*30)

npArray = np.array([10,20,30,40,50])
print(pd.Series(npArray))
print(pd.Series(npArray,labels_list))
#Serimize data veya index olarak numpy dizisi verebiliriz.
#İlk verilen değer datadır.

print("*"*30)

print(pd.Series(data=data_list , index=["A","B","C","D","E"]))
#Seriyi oluştururken data ve indexleri içeridende verebiliriz.Ama data ve index sayılarının birbirlerine eşit olması lazım.

print("*"*30)

data_dict = {"Kadir":30,"Kemal":80,"Kamuran":60}
print(pd.Series(data_dict))
#Serimizi direkt olarak sözlükten de oluşturabiliriz.
#Key değerleri index, value değerleri ise data olarak eşlenir.

print("*"*30)

ser2017 = pd.Series(data=[5,10,14,20],index=["Buydağ","Mısır","Kiraz","Erik"])
print(ser2017)
ser2018 = pd.Series(data=[2,12,12,6],index=["Buydağ","Mısır","Çilek","Erik"])
print(ser2018)
#İndexleri aynı olan serileri toplayabiliriz.Olmayanları da toplarız ama farklı olan index değerleri için NAN döndürür.
total = ser2017+ser2018
print(total)

print(total["Erik"])
print(total["Çilek"])
#İndexlerin data değerlerine böyle ulaşabiliriz.
#Olmayan bir indexi ararsak KeyError hatası alırız.

#SERİ ÖZELLİKLERİNE ERİŞME

seri = pd.Series([10,20,30,40,50],["a","b","c","d","e"])
print(seri)

print(seri.axes)
#Serinin index değerleri ile ilgili bilgi verir.

print(seri.dtype)
#Data değerlerinin tipini verir.

print(seri.size)
#Serinin kaç eleman içerdiğini gösterir.

print(seri.ndim)
#Serinin kaç boyutlu olduğunu gösterir.

print(seri.values)
#Data değerlerini array olarak gösterir.

print(seri.head(3))
#Baştan ilk 3 veriyi gösterir.

print(seri.tail(2))
#Sondan ilk 2 veriyi gösterir.

print(seri["b":"c"])
#İstediğimiz aralıktaki değerleri alabiliriz.

#İki seriyi birleştirme
print(pd.concat([ser2017,ser2018]))


print("************************************")
#ELEMAN İŞLEMLERİ

print(seri)

print(seri[0])

print(seri[0:3])

print(seri.index)
#Sadece index değerlerine ulaşılabilir.

print(list(seri.items()))
#Her bir satırı tuple yapar ve tamamını liste olarak verir.

#ELEMAN SORGULAMA

print("a" in seri)
#İndex var mı yok mu sorgulayabiliriz.

print(seri[["a","b"]])

seri["a"] = 10000
print(seri)