"""
total_bill: yemeğin toplam fiyatı (bahşiş ve vergi dahil)

tip: bahşiş

sex: ücreti ödeyen kişinin cinsiyeti (0=male, 1=female)

smoker: grupta sigara içen var mı? (0=No, 1=Yes)

day: gün (3=Thur, 4=Fri, 5=Sat, 6=Sun)

time: ne zaman? (0=Day, 1=Night)

size: grupta kaç kişi var?
"""

import seaborn as sns
import matplotlib.pyplot as plt
tips = sns.load_dataset("tips")
df = tips.copy()
print(df.head())

#Sayısal değişkenlerin betimsel özelliklerine bakalım ilk olarak.
print(df.describe().T)

print(df["sex"].value_counts())

print(df["smoker"].value_counts())

print(df["day"].value_counts())

print(df["time"].value_counts())


#KUTU GRAFİĞİNİN OLUŞTURULMASI (BOXPLOT)

sns.boxplot(x = df["total_bill"])
plt.show()
#En sol çizgi min, en sağ kısım max, farklı gösterilenler aykırı değerlerdir.
#Bize aykırı gözlem yapmak istediğimizde yardımcı olur.

#Dikey hali
sns.boxplot(x = df["total_bill"], orient="v")
plt.show()

# KUTU GRAFİĞİNİN ÇAPRAZLANMASI

#Soru1: Hangi günler daha fazla kazanıyoruz?
sns.boxplot(x="day",y="total_bill",data=df)
plt.show()

#Soru2 : Günün hangi vaktinde daha fazla kazanıyoruz?
sns.boxplot(x="time",y="total_bill",data=df)
plt.show()

#Soru3 : Kişi sayısı ve toplam fiyat ilişkisi nasıl?
sns.boxplot(x="size",y="total_bill",data=df)
plt.show()

sns.boxplot(x="day",y="total_bill",hue="sex",data=df)
plt.show()


#VİOLİN GRAFİK OLUŞTURMAK
#Veri seti aynı.
#Yoğunluk grafiği ve kutu grafiğinin kesişimi gibi düşünülebilir.
#Dağılım anlamında bilgiler sunar.

sns.catplot(y="total_bill",kind="violin",data=df)
plt.show()

#VİOLİN GRAFİK ÇAPRAZLAMASI

sns.catplot(x="day",y="total_bill",kind="violin",data=df)
plt.show()

sns.catplot(x="day",y="total_bill",hue="sex",kind="violin",data=df)
plt.show()

#KORELASYON GRAFİĞİNİN OLUŞTURULMASI (Scatterplot)
#Veri seti aynı.
#Korelasyon değişkenler arasındaki ilişkiyi ifade eden istatistiksel bir ifadedir.
#Bu bölümde tek değişkenli veri görselleştirmeden çok değişkenli veri görselleştirmeye geçiyoruz.

sns.scatterplot(x="total_bill",y="tip",data=df)
plt.show()
#Burada iki sayısal ve sürekli veya kesikli değişken olan "total_bill" ve "tip" değişkenlerinin arasındaki ilişkiyi gördük.

sns.scatterplot(x="total_bill",y="tip",hue="sex",data=df)
plt.show()

sns.scatterplot(x="total_bill",y="tip",hue="time",data=df)
plt.show()

sns.scatterplot(x="total_bill",y="tip",hue="time",style="time",data=df)
plt.show()

sns.scatterplot(x="total_bill",y="tip",hue="day",style="time",data=df)
plt.show()
#Yukarıdakilerde hep kategorik bir değişkeni boyut olarak ekledik.
#Şimdide sürekli bir değişkeni boyut olarak ekleyelim.

sns.scatterplot(x="total_bill",y="tip",size="size",data=df)
plt.show()
#Size argümanı ile sayısal değişkeni boyut olarak ekledik.

sns.scatterplot(x="total_bill",y="tip",size="size",hue="size",data=df)
plt.show()


#DOĞRUSAL İLİŞKİLERİN GÖSTERİLMESİ

sns.lmplot(x = "total_bill", y = "tip", data = df)
plt.show()

sns.lmplot(x = "total_bill", y = "tip", hue = "smoker", data = df)
plt.show()

sns.lmplot(x = "total_bill", y = "tip", hue = "smoker", col = "time", data = df)
plt.show()

sns.lmplot(x = "total_bill", y = "tip", hue = "smoker", col = "time", row = "sex", data = df)
plt.show()