import seaborn as sns
import matplotlib.pyplot as plt
fmri = sns.load_dataset("fmri")
df = fmri.copy()

print(df.head())

print(df.describe().T)

print(df.dtypes)

print(df.shape)

print(df.groupby("timepoint")["signal"].count())

print(df.groupby("signal").count())

print(df.groupby("timepoint")["signal"].describe())


#Çizgi grafiği oluşturmak

sns.lineplot(x="timepoint",y="signal",data=df)
plt.show()
#Mavi çizgi ortalamayı gösterirken, etrafındaki mavi bulutsu yapı standart sapmayı gösterir.

#Yeni boyutlar ekleyelim

sns.lineplot(x="timepoint",y="signal",hue="event",data=df)
plt.show()

sns.lineplot(x="timepoint",y="signal",hue="event",style="event",data=df)
plt.show()

sns.lineplot(x="timepoint",
             y="signal",
             hue="event",
             style="event",
             markers=True,
             dashes=False,
             data=df)
plt.show()


#Basit zaman serisi grafiği
import pandas_datareader as pr

#Veritsetimiz apple markasının borsadaki hisse senedi değerleri.

df1 = pr.get_data_yahoo("AAPL",start="2016-01-01",end="2019-08-25")
print(df1.head())
