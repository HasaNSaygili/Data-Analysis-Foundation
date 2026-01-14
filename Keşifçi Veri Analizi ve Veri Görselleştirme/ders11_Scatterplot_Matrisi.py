import seaborn as sns
import matplotlib.pyplot as plt
iris = sns.load_dataset("iris")
df = iris.copy()

print(df.head())

print(df.describe().T)

print(df.dtypes)

print(df.shape)

#Scatterplot matrisi: Veri seti içerisindeki tüm sayısal değişkenler için matris formunda scatterplot ilişkisini belirtmektir.

sns.pairplot(df)
plt.show()
#Diagonal eksendeki grafikler değişkenlerin dağılımlarını ifade eder.
#Eksenlerden yapılan kesiştirmeler ile değişkenler arasındaki lişki sunulur.

#Scatterplot grafiklerinde yani saçılım grafiği görsellerinde oluşturulmuş olan grafik bir toz bulut şeklinde ise veya belirli bir formu yoksa bu o iki değişken arasında bir ilişki olmadığı anlamına gelir.

#Oluşturulan scatterplot içerisinde oluşan gözlem noktaları birbirinden farklı köşelerde kümeleniyorsa bu durumda çaprazlama durumuyla gözlemleyebilecek olduğumuz farklı farklı alt gruplar vardır. Bunları gözlemlememiz gerekir.

#Tür boyutunu ekledik.
sns.pairplot(df,hue="species")
plt.show()

sns.pairplot(df,hue="species",markers=["o","s","d"])
plt.show()

#Grafiğe doğru ekleyelim
sns.pairplot(df,hue="species",kind="reg")
plt.show()