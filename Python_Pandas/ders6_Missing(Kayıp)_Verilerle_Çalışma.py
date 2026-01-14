import numpy as np
import pandas as pd

arr = np.array([[10,20,np.nan],[5,np.nan,np.nan],[21,np.nan,10]])
print(arr)
#3e 3lük bir matris oluşturduk ama bazı veriler NAN olacak.

print("*"*30)

df = pd.DataFrame(arr,index=["Index1","Index2","Index3"],columns=["Column1","Column2","Column3"])
print(df)
#np matrisimizi kullanarak bir dataframe oluşturduk.

print("*"*30)

print(df.dropna())
#Default olarak axis=0 yani index rowlarına bakar.Eğer 1 tane bile nan değer varsa o satırı siler.
print(df.dropna(axis=1))
#Eğer axis=1 olarak ayarlarsak sütunlara bakacaktır ve eğer bir tane bile nan değer var o sütunu tamamen silecektir.

print("*"*30)

print(df.dropna(thresh=2,axis=0))
#Tresh = Eşik değer. Verdiğimiz değer kadar nan olmayan değer varsa o satırı silmez.
#Yani bu örnekte eğer o satırda 2 tane nan değer varsa o satırı silecektir.
print(df.dropna(thresh=2,axis=1))

print("*"*30)

#NAN değerleri silmek yerine değiştirmek istersek:
print(df)
print(df.fillna(value= 1)) #nan değerler yerine 1 gelir.

print("*"*30)

print(df.sum()) #Sütunlara bakar ve değerleri toplar.Sütun sütun ayrı ayrı 3 toplam değer gelir.
print(df.sum().sum()) # Tüm sütunların değerlerini toplar. Yani matristeki tüm değerleri toplamış oluruz.

print("*"*30)

print(df.size) #Matristeki toplam değer sayısını gösterir.

print("*"*30)

print(df.isnull()) #NAN olanları True gerisini false yapar.
print(df.isnull().sum()) #Sütunlarda nan olan değerleri sayılarını verir.
print(df.isnull().sum().sum()) #Toplam nan sayısını verir.

print("*"*30)

def calculateMean(df):
    totalSum = df.sum().sum() #Elemanların toplamını bulduk.
    totalNum = df.size - df.isnull().sum().sum() #Toplam nan olmayan değer sayısını bulduk.
    return totalSum/totalNum

print(df.fillna(value = calculateMean(df)))
#Value olarak fonksiyondan dönen ortalama değeri koymuş oluruz.
#Ama eğer inplace=True parametresini girmezsek sadece bir görüntü oluşur.Kalıcı olması için parametre girelim.
print(df)
df.fillna(value = calculateMean(df),inplace=True)
print(df)