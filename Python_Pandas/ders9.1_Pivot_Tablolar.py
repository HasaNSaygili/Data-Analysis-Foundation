import pandas as pd
import seaborn as sns
titanic = sns.load_dataset("titanic")
print(titanic.head())

print(titanic.groupby("sex")["survived"].mean())

print(titanic.groupby("sex")[["survived"]].mean())

print(titanic.groupby(["sex","class"])[["survived"]].aggregate("mean"))

print(titanic.groupby(["sex","class"])[["survived"]].aggregate("mean").unstack())

#pivot kullanımı
print(titanic.pivot_table("survived",index="sex",columns="class"))

#Değişken dönüşümü
#Sürekli değişkeni kategorik değişkene çevirelim.

print(titanic.age.head(10))

age = pd.cut(titanic["age"],[0,18,90])
print(age.head(10))
#Dönüşümü gerçekleştirdik.


print(titanic.pivot_table("survived",["sex",age],"class"))