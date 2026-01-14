#Numpy'ı Dahil Edin
import numpy as np

#5 tane 1 barındıran bir array oluşturun
arr = np.ones(5)
print(arr)

#5 tane 0 barındıran bir array oluşturun
arr1 = np.zeros(5)
print(arr1)

#2'den 100'e kadar olan değerlerden 2'ye tam bölünebilenlerle bir array oluşturun
arr3 = np.arange(2,101)
arr4 = arr3 % 2 ==0
print(arr3[arr4])
#Daha kolay yol np.arange(2,100,2)

#5 tane 10 bulunan bir array oluşturun
arr5 = arr * 10 
print(arr5)

#1'den 16'ya kadar değer bulunduran 4x4'lük bir matris oluşturun
arr6 = np.arange(1,17)
arr7 = arr6.reshape(4,4)
print(arr7)
#Kısa yazım np.arange(1,17).reshape(4,4)

#4x4'lük bir birim matris oluşturun
arr8 = np.eye(4)
print(arr8)

#0 ile 5 arasında rastgele değerler üretin
print(np.random.randint(0,5))  #np.random.rand() * 5

#5 x 5'lik bir matrisi Gaussian Distribution'a Göre (randn() fonksiyonu) değerler üreterek oluşturun
arr9 = np.random.rand(25).reshape(5,5)
print(arr9)

#1 ile 5 arasındaki mesafeyi eşit parçalara bölerek 20'lik bir array oluşturun
arr10 = np.linspace(1,5,20)
print(arr10)

#Array Indekslenmesi
array = np.arange(1,101).reshape(10,10)
print(array)

array1 = array > 40
print(array[array1].reshape(6,10))

array2 = array[6:,4:]
print(array2)

array3 = array[:3,2:4]
print(array3)

array4 = array[:3,1:2].reshape(1,3)
print(array4)

array5 = array[:3,1:2].reshape(3,1)
print(array5)

array6 = array[:,9:10].reshape(1,10)
print(array6)

#Array Operasyonları
