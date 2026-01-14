import numpy as np

arr = np.arange(1,10)
print(arr)
print(arr[0])
print(arr[1:5]) #1 DAHİL 5 DAHİL DEĞİL.
print(arr[:4]) #0 DAHİL 4 DAHİL DEĞİL.
print(arr[::2]) #Baştan sonra ikişer ikişer gider.

print(arr)
print(arr[:3])
arr[:3] = 25 #İLk 3 indexin hepsini 25 yaptık.
print(arr)

arr1 = np.arange(1,10)
print(arr1)
arr2 = arr1
print(arr2)
arr2[:3] = 100
print(arr2)
print(arr1)
#Numpy arraylerini eşitledik ve sonra değişiklik yaptık. İkiside aynı hafızayı gösterdiği için ikiside etkilenir ve değişir. 
#!!!!!!!!!! Matrisin alt kümesini aldığımızda da copy() fonksiyonunu kullanmak gerekir.

#Yukarıdaki sorundan kurtulmak için copy() metodunu kullanırız.
arr3 = np.arange(1,10)
print(arr3)
arr4 = arr3.copy() #arr4 adında arr3ün bir kopyası olan array oluşturduk.
print(arr4)
arr4[:3] = 25 #Kopyanın elemanlarını güncelledik.
print(arr3)
print(arr4)
#Sonuç olarak farklı bellekleri işaret ettikleri için sadece işlem yapılan üzerinde etki görüldü.



newArray = np.arange(1,21)
print(newArray)
newArray = newArray.reshape(5,4)
print(newArray)
print(newArray[0,0])
print(newArray[:,:2]) #Tüm satıların sadece ilk 2 değerlerini gösterir.
print(newArray[:3,:3]) #İLK 3 satırın ilk 3 değerlerini gösterir.
#Virgülden öncesi satırlar için virgülden sonrası ise sütunlar içindir.
print(newArray[:2,:]) #newArray[:2] aynı sonucu verir.

arr5 = np.arange(1,9)
print(arr5)
print( arr5>3) #3den büyük olanlar için True, küçük olanlar için False değeri olan array döndürür.

booleanArray = arr5 > 3  #BooleanArray arr5 arrayinin 3ten büyük olan değerlerini alır.Koşul gibi düşünebiliriz.
print(booleanArray)
print(arr5[booleanArray]) #False yani 3ten küçük değerler atılır ama gerisi kalır.
print(arr5[arr5 > 5]) #Direkt olarak 5ten büyük olanları yazdırır.


#FANCY INDEX

v = np.arange(0,30,3)
print(v)
print(v[3])
print(v[0])

al_getir = [1,3,5]
print(v[al_getir])

#İKİ BOYUTTA FANCY
m = np.arange(9).reshape((3,3))
print(m)

satır = np.array([0,1])
sütun = np.array([1,2])
print(m[satır,sütun])

#basit index ile fancy indexin bir arada kullanılması
print(m)
print(m[0,[0,1]]) #0. satırın 0 ve 1.indexlerini getirir.

#slice ile fancy indexin bir arada kullanılması
print(m)
print(m[0:,[1,2]]) #Tüm satırların 1. ve 2. indexlerini getir.

#KOŞULLU ELEMAN İŞLEMLERİ

k = np.array([1,2,3,4,5])
print(k<3)
print(k[k<3])


#MATEMATİKSEL İŞLEMLER

print(k*2)
print(k/5)

#ufunc
#Operatörler kullanıldığında aslında arka planda ufunc adı verilen fonksiyonlar çalışır.
print(np.subtract(k,1))
print(np.add(k,1))
print(np.multiply(k,4))
print(np.divide(k,5))
print(np.power(k,3))  #ÜS ALMA
print(np.mod(k,2))      #MOD ALMA
print(np.absolute(np.array([-3]))) #MUTLAK DEĞER
print(np.sin(360))
print(np.cos(180))
print(np.log(k))
print(np.log2(k))

# cheat sheet kütüphane araması yapılabilir.


#NUMPY İLE İKİ BİLİNMEYENLİ DENKLEM ÇÖZÜMÜ

# 5 * X0 + X1 = 12 
# X0 + 3 * X1 = 10

a = np.array([[5,1],[1,3]])
b = np.array([12,10])

x = np.linalg.solve(a,b)
print(x)