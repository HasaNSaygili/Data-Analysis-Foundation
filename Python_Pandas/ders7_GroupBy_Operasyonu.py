import numpy as np
import pandas as pd

dataset= {
    "Departman":["Bilişim","İnsan Kaynakları","Üretim","Üretim","Bilişim","İnsan Kaynakları"],
    "Çalışan":["Mustafa","Jale","Kadir","Zeynep","Murat","Ahmet"],
    "Maaş":[3000,3500,2500,4500,4000,2000]
}
df = pd.DataFrame(dataset)
print(df)
#Dataframei sözlüğümüze göre oluşturduk.

print("*"*30)

DepGroup = df.groupby("Departman")
print(DepGroup)
#Obje döndürür.
#Bu obje üzerinden gruplamalar yapabiliriz.

print("*"*30)

print(DepGroup.sum())
#Departmanlara göre toplam maaş bulduk.
#Aynı işlemi aşağıdaki gibi daha kısa da yapabiliriz.
print(df.groupby("Departman").sum())

print("*"*30)

print(df.groupby("Departman").sum().loc["Bilişim"])
#Sadece bilişimdekilerin toplam maaşı için.

print("*"*30)

print(df.groupby("Departman").count())
#Sayıları gösterir.Toplam çalışan sayısını

print("*"*30)

print(df.groupby("Departman").max())
#Departmanlara göre maaşı en yüksek olanları bulduk.

print("*"*30)

print(df.groupby("Departman").min())
#Departmanlara göre maaşı en düşük olanları bulduk.

print(df.groupby("Departman").min()["Maaş"])
#sadece maaş değerlerini görmek için.

print(df.groupby("Departman").min()["Maaş"]["Bilişim"])
#Bilişim departmanında çalışanların en düşük maaşını buluruz.

print("*"*30)

print(df.groupby("Departman").mean()["Maaş"]["İnsan Kaynakları"])
#İnsan kaynaklarındaki ortalama maaşı buluruz.

