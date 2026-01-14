import seaborn as sns
from pandas.api.types import CategoricalDtype
import matplotlib.pyplot as plt
diamonds = sns.load_dataset("diamonds")
df = diamonds.copy()

cut_kategoriler = ["Fair","Good","Very Good","Premium","Ideal"]
df["cut"] = df["cut"].astype(CategoricalDtype(ordered=True,categories=cut_kategoriler))
print(df.head())

#Çaprazlama: Veri seti içinde bulunan dğeişkenlerin birlikte değerlendirilmesi demektir.

#Cut kategorik dğeişkeni ile price sürekli değişkenini çaprazladık.
sns.catplot(x="cut",y="price",data=df)
plt.show()
# x eksenine cut kategorik değişkeni, y eksenine ise price sürekli değişkenini koyduk. Veriyi de df data frameinden aldık.
#Sonuç: Fiyat arttıkça ve cut sınıfında level atladıkça grafikteki yoğunluk artar.

#Şimdi oluşan grafiğimize yeni bir boyut ekleyerek oluşan bilginin nasıl oluştuğu hakkında bir çıkarım elde edelim
sns.barplot(x="cut",y="price",hue="color",data=df)
plt.show()
# Sütunlar ortalama değeri ve ince çizgilerde standart sapmaları belirtir.
# Dikkat edelim ki yeni bir boyut eklediğimizde y ekseni bozulmuş gibi görünebilir. Fakat değerler bozulmuyo aksine bir toplulaştırma işlemi yapılıyor. 

#Şimdide verinin temsil yönüyle grafiğin sunduğu bir bilgiyi doğrulayalım.
print(df.groupby(["cut","color"])["price"].mean())