import matplotlib.pyplot as plt
#DAĞILIM GRAFİKLERİ

import seaborn as sns
diamonds = sns.load_dataset('diamonds')
df = diamonds.copy()
df.head()
print("*"*70)

"""
Veri Seti Hikayesi

price: dolar cinsinde fiyat ($326–$18,823)

carat: ağırlık (0.2–5.01)

cut: kalite (Fair, Good, Very Good, Premium, Ideal)

color: renk (from J (worst) to D (best))

clarity: temizliği, berraklığı (I1 (worst), SI2, SI1, VS2, VS1, VVS2, VVS1, IF (best))

x: length in mm (0–10.74)

y: width in mm (0–58.9)

z: depth in mm (0–31.8)

depth: toplam derinlik yüzdesi = z / mean(x, y) = 2 * z / (x + y) (43–79)

table: elmasın en geniş noktasına göre genişliği (43–95)

"""

# Veri Setine Hızlı Bakış
print(df.info())
print("*"*70)
print(df.describe().T) 


print(df.head())

print(df["cut"].value_counts()) # cut kategorik değişkeninin sınıflarının frekanslarına bakalım.

print(df["color"].value_counts()) # color kategorik değişkeninin sınıflarının frekanslarına bakalım.

#Analiz: Cut ve coloru kaliteyi dolayısıyla fiyatı yani price değişkeninin etkileyebilir.

# Kategorik değişken sınıflarımız nominal deil ordinal dolayısıyla bir önem sırası var.Bizim bunu pyhtona ifade etmemiz gerekir.
# Dolayısıyla şimdi bu kategorik değişkenlerinin tipini sıralı yani ordinal şekilde tanıtalım.

from pandas.api.types import CategoricalDtype
print(df["cut"].head())

#Dönüştürme
df["cut"] = df["cut"].astype(CategoricalDtype(ordered=True)) #Belirtilen cut kategorik değişkeninin tipini kategorik değişkene dönüştür ve bunu sıralı şekilde yap.
print(df["cut"].head())
#ÖNEMLİ: Yalnız değişim yaparken önem sırası bazen değişebilir. Bunu bizim belirtmemiz gerekir.
cut_kategoriler = ["Fair","Good","Very Good","Premium","Ideal"]
df["cut"] = df["cut"].astype(CategoricalDtype(ordered=True,categories=cut_kategoriler)) #Referans alacağı sırayı parametre olarak liste şeklinde oluşturduk ve verdik.
print(df["cut"].head())

#Biz şuan cut kategorik değişkenini görselleştirmeye uygun hale getirdik.
#Tüm  değişkenlere bu işlemi yapmalıyız ki veriyi dopru şekilde görselleştirelim ve ileride makine öprenmesi kısmında kullanabilelim.


#BARPLOT: Bir sütun grafik tekniğidir. Sütun grafikleri elimizdeki kategorik değişkenleri görselleştirmek için kullanılır.

#BU kullanım pandas kullanarak yapılış şeklidir.
(df["cut"]
 .value_counts()# Neyi görselleştiriyoruz.
 .plot.barh() #Görselleştirme tekniğini belirtir ==> Sütun Grafiği
 .set_title("Cut Değişkeninin Sınıf Frekansları")) #Grafiğe başlık ekler.
plt.show()

#BU kullanım seaborn kullanarak yapılış şeklidir.
sns.barplot(x="cut",y=df["cut"].index,data=df).set_title("Cut Değişkeninin Sınıf Frekansları")
plt.show()