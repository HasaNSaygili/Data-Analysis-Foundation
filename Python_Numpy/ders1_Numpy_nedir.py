#Numpy bir lineer cebir modülüdür.
#Veri madenciliği,makine öğrenmesi ve veri analizi alanlarında kullanılan bir modüldür.
#Kendi içinde tek ve çok boyutlu array yapısı bulunur

#Neden Numpy
#1)Array yapısı, listelere göre oldukça az yer kaplar.
#2)Arraylerin elemanlarına erişmek listelere göre daha hızlıdır.
#3)Kendi içinde metodlar ve fonksiyonlar bulunur.

import numpy as np

#Numpy arrayleri oluşturma
data_list = [1,2,3]
print(data_list)
arr1 = np.array(data_list)
print(arr1)

data_list2 = [[10,20,30],[40,50,60],[70,80,90]]
arr2 = np.array(data_list2)
print(arr2)

arr3 = np.array([1,2,3,4,5])
print(arr3)

arr4 = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(arr4)

#Indexlere erişme
print(arr1[0])
print(arr1[2])
print(arr2[0])
print(arr2[2][2]) #arr2[2,2] aynısıdır.

#Method kullanımları

#arange
print(np.arange(10,20))
print(np.arange(0,100,3))

#İstenilen sayıda içeriği 1 veya 0lardan oluşan tek boyutlu array oluşturmak.
print(np.zeros(10))
print(np.ones(15))

#İstenilen sayıda içeriği 1 veya 0lardan oluşan çok boyutlu array oluşturmak
print(np.zeros((2,2)))
print(np.zeros((3,4)))
print(np.ones((5,6)))

#linspace
print(np.linspace(0,100,5))
print(np.linspace(0,1,6)) # 0 ve 1 aralığını 6 parçaya böler.
#Ve onları arraye koyar.

#birim matris oluşturma
print(np.eye(5))
print(np.eye(3))

#random
print(np.random.randint(0,10)) #0 ile 9 arasında sayı üretir.
print(np.random.randint(15)) #0 ile 14 arasında sayı üretir.

print(np.random.randint(1,10,5)) #1 ile 9 arasından 5 tane sayı rastgele seçer ve arraye koyar.
print(np.random.rand(5)) #0 ile 1 arasında 5 tane sayıyı rastgele seçer ve array oluşturur.

print(np.random.randn(5)) # 0ın etrafında Gaussian Distribution yapar ve 5 tane sayı seçer ve arraye koyar.


arr5 = np.arange(25) #0dan 24e kadar array oluşturduk.
print(arr5)
arr5 = arr5.reshape(5,5) #Arrayi yeniden şekillendirerek 5,5 matris haline getirdik. Ama dikkat edelim eleman sayısı tam oturmalı.
print(arr5)


newArray = np.random.randint(1,100,10)
print(newArray)
print(newArray.max()) #En büyük
print(newArray.min()) #En küçük
print(newArray.sum()) #Toplam
print(newArray.mean()) #Ortalama

print(newArray.argmax()) #Max değer hangi indexte onu gösterir.
print(newArray.argmin()) #Min değer hangi indexte onu gösterir.   

#DETERMİNANT
detArray = np.random.randint(1,100,25)
print(detArray)
detArray=detArray.reshape(5,5)
print(detArray)
print(np.linalg.det(detArray)) #LinearAlgebra(linalg) dosyasına giderek det fonksiyonunu kullandık.

detArray2 = np.array([[1,2],[3,4]])
print(detArray2)
print(np.linalg.det(detArray2))
print(round(np.linalg.det(detArray2))) #Yuvarlama işlemi yaptık.


arr6 = np.array([1,2,3,4,5],dtype=int)
print(arr6)
#arrayimizin tipini belirleyebiliriz.


#full
print(np.full((3,5),5))
#İstediğimiz boyutta istediğimiz değeri içeren array oluşturabiliriz.

#random.normal
ç = np.random.normal(20,5,(3,3))
#Ortalaması 20, standart sapması 5 olan 3e 3lük bir matrix oluşturur.


#Numpy array özellikleri

newArray1 = np.random.randint(5,10,size=(3,3))
print(newArray1)

#ndim
print(newArray1.ndim)
#Boyut sayısını verir.

#shape
print(newArray1.shape)
#Boyut bilgilerini veriyor.

#size
print(newArray1.size)
#Toplam eleman sayısını verir.

#dtype
print(newArray1.dtype)
#Array içeriğinin tipini verir.

#concatenate

#İki tek boyutlu arrayi birleştirdik.
x = np.array([1,2,3])
y = np.array([4,5,6])

print(np.concatenate([x,y]))

z = np.array([7,8,9])
print(np.concatenate([x,y,z]))

#İki boyutlu olursa nasıl yaparız?

a = np.array([[1,2,3]
              ,[4,5,6]])

print(a)

#Satır bazında birleştirme
print(np.concatenate([a,a,a]))

#Sütun bazında birleştirme
print(np.concatenate([a,a],axis=1))



#ARRAYLERİ BÖLMEK(SPLITTING)

#split
x = np.array([1,2,3,99,99,3,2,1])
print(np.split(x,[3,5])) #xi böl. Önce 3.indexe kadar al ama dahil değil,sonra 5.indexe kadar al ama dahil değil sonra geri kalanını al.
k,l,m = np.split(x,[3,5])
print(k)
print(l)
print(m)
#Ayırdığımız parçaları tanımladık.

#İKİ BOYUTLU ARRAY AYIRMA
o = np.arange(16).reshape(4,4)
print(o)

#vsplit
print(np.vsplit(o,[2])) #Sütunları baz alır ve ona göre böler.

#hplit
print(np.hsplit(o,[2])) #Satırları baz alır ve ona göre böler.


#ARRAY SIRALAMA (SORT)

v = np.array([2,1,5,3,4])
print(v)

print(np.sort(v)) #Normal python fonksyionu olan sort()'un aksine numpy içindeki sort fonksyionu arrayi tamamen değiştirmez yani sıralı halini kullanmak için değişkene atama yapılması gerekir.
print(v)

#İKİ BOYUTLU ARRAY SIRALAMA

t = np.random.normal(20,5,(3,3))
print(t)

print(np.sort(t, axis=1))
#axis=1 olduğu için her bir satırı kendi için küçükten büyüğe dopru sıralar yani sütunları karşılaştırır.

print(np.sort(t,axis=0))
#axis=0 olduğu için her bir sütunu kendi için küçükten büyüğe dopru sıralar yani satırları karşılaştırır.