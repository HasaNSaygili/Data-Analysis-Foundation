import seaborn as sns
import matplotlib.pyplot as plt
diamonds = sns.load_dataset("diamonds")
df = diamonds.copy()
print(df.head())

#Histogram ve yoğunluk grafikleri sayısal değişkenlerin dağılımını gösteren görselleştirme teknikleridir.

#Histogram değişkenin değerlerini belirli aralıklara böler ve o aralıklardaki frekanslarını bize belirtir.

#Histogram grafiği çıkarır.
#İlk parametre hangi değişkenin grafiğini çıkartacağımızı belirtir.
sns.distplot(df["price"]) #Default olarak kde=True ve hist=True gelir.
plt.show()
#Histogram ile yoğunluk beraber gösterilmek istenildiğinde, y ekseninde ölçekler birbirnden farklı olacağında ve görselleşitirme mantıksız olacapından dolayı arka planda seaborn ölçeği olasılık yoğunluk fonksiyonun ölçeğine göre indirgeyip birlikte veriyor.

sns.distplot(df["price"],kde=False)
plt.show()
# İkinci parametremiz ise üzerinde çizgi ile yoğunluk belirtir.

sns.distplot(df["price"],kde=False,bins=1000)
plt.show()
#Bins değeri arttıkça daha hassas bir görüntü elde ederiz ama okumak daha zor olabilir.

#Sadece yoğunluk grafiği istersek
sns.distplot(df["price"],hist=False)
plt.show()

#Eğer yoğunluk grafiğinin içini boyamak istersek
sns.kdeplot(df["price"],shade=True)
plt.show()