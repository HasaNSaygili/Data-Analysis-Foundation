import numpy as np

#  Array Oluşturma & Temel Fonksiyonlar (1–7)
#Soru1
#7 elemanlı, her elemanı 3 olan bir Numpy array oluşturun.
print(np.full(7,3))

#Soru2
#0 ile 1 arasında rastgele 10 sayı içeren array oluşturun.
print(np.random.rand(10))

#Soru3
#5 ile 50 arasında 5’er artan sayılardan oluşan array oluşturun.
print(np.arange(5,51,5))

#Soru4
#1’den 25’e kadar olan sayıları 5x5 matris olacak şekilde düzenleyin.
print(np.arange(1,26).reshape(5,5))

#Soru5
#9x9’luk bir birim (identity) matris oluşturun.
print(np.eye(9,9))

#Soru6
#Ortalama değeri 10, standart sapması 2 olan 4x4’lük bir normal dağılım matrisi oluşturun
print(np.random.normal(10,2,(4,4)))
#arr6 = np.random.normal(loc=10, scale=2, size=(4, 4))

#Soru7
#10 ile 20 arasındaki sayıları 10 eşit parçaya bölen array oluşturun
print(np.linspace(10,20,10))

#  Boolean Mask & İndeksleme (8–13)

#Soru8
#1’den 100’e kadar olan sayılardan 5’e tam bölünebilenleri seçin.
print(np.arange(1,101)[np.arange(1,101)  % 5 == 0])

#Soru9
#1’den 50’ye kadar olan sayılardan, tek sayıların karesini içeren array oluşturun.
a = np.arange(1,51,2)
print(a*a)

print(np.arange(1,51)[np.arange(1,51) % 2 == 1] ** 2)

#Soru10
#0 ile 100 arasındaki rastgele 15 sayıdan, 50’den küçük olanları seçin.
arr10_src = np.random.randint(0, 101, size=15)
arr10 = arr10_src[arr10_src < 50]
print(arr10)

#Soru11
#10x10’luk bir matris oluşturun ve 8. sütunu seçin.
arr = np.random.randint(0,10,(10,10))
print(arr[:,8:9])

#Soru12
#5x5’lik matrisin 2. ve 4. satırlarını seçin.
arr1 = np.random.randint(1,10,(5,5))
print(arr1[[1,3],:])

#Soru13
#1’den 36’ya kadar olan sayılarla oluşturduğunuz 6x6 matrisin sağ alt 3x3 bloğunu alın.
arr2 = np.arange(1,37).reshape(6,6)
print(arr2[3:,3:])