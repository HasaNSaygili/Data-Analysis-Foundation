import numpy as np
import pandas as pd

#VERİYİ DOSYADAN OKUMA
soccer = pd.read_csv("C:/Users/USER/OneDrive/Masaüstü/Yazılım/Python_Pandas/mls-salaries-2017.csv")
print(soccer)

print("************************************")
print("************************************")

#İLK 10 VERİYİ OKUMA
print(soccer.head(n=10))

print("************************************")
print("************************************")

#KAÇ VERİ(satır) OLDUĞUNU BULMA
print(len(soccer.index))

print("************************************")
print("************************************")

#TÜM MAAŞLARIN ORTALAMASINI BULMA
print(soccer["base_salary"].mean())

print("************************************")
print("************************************")

#EN YÜKSEK MAAŞI BULMA
print(soccer["base_salary"].max())

print("************************************")
print("************************************")

#EN YÜKSEK TAZMİNATA SAHİP FUTBOLCUNUN SOYADINI BULUN
print(soccer["guaranteed_compensation"].max()) # önce en yüksek tazminatı bulduk

print(soccer[soccer["guaranteed_compensation"] == soccer["guaranteed_compensation"].max()]) # en yüksek tazminata sahip olan futbolcuyu bulduk

print(soccer[soccer["guaranteed_compensation"] == soccer["guaranteed_compensation"].max()]["last_name"].iloc[0]) # en sonda o futbolcunun soyadını alırız.

print("************************************")
print("************************************")

# "GONZALEZ PİREZ" İSİMLİ FUTBOLCUNUN OYNADIĞI MEVKİYİ BULALIM.
print(soccer[soccer["last_name"] == "Gonzalez Pirez"]["position"].iloc[0])
  
print("************************************")
print("************************************")

#MEVKİLERE GÖRE FUTBOLCULARI GRUPLAYARAK MEVİKELERDE ORTALAMA MAAŞLARI BULUN
print(soccer.groupby("position")["base_salary"].mean())

print("************************************")
print("************************************")

#VERİ SETİNDE KAÇ FARKLI MEVKİ OLDUĞUNU HESAPLAYIN
print(soccer["position"].nunique())

print("************************************")
print("************************************")

#HER MEVKİDE KAÇ OYUNCUNUN OYNADIĞINI HESAPLAYIN
print(soccer["position"].value_counts())

#HER TAKIMDA KAÇ KİŞİNİN OYNADIĞINI HESAPLAYIN
print(soccer["club"].value_counts())

#SOYADLARININ İÇİNDE SON GEÇEN FUTBOLCULARI BULUN

#son içeriyorsa True yoksa False döndüren method.

def son_find(last_name):
    if "son" in last_name.lower():
        return True
    return False

print(soccer["last_name"].apply(son_find)) #son var mı filtreleme işlemi.

print(soccer[soccer["last_name"].apply(son_find)]) #son olan futbolcuları döndürür.
