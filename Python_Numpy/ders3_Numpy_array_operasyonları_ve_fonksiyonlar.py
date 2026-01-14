import numpy as np

arr1 = np.array([10,20,30,40,50,60])
arr2 = np.array([2,3,4,5,6,7])
print(arr1+arr2) #Aynı indexler toplanır ve yazılır.Ancak array boyutları aynı olmalı.
print(arr1-arr2)
print(arr1*arr2)
print(arr1)
print(arr1 + 10)  #Tüm elemanlara 10 ekler.
print(arr2/5) #Tüm elemanları 5e böler.

print(np.sqrt(arr1)) #Tüm elemanların karekökünü alır.


arr3 = np.array([100])
print(arr1+arr3)
#Tüm arr1 değerlerine 100 ekler.
