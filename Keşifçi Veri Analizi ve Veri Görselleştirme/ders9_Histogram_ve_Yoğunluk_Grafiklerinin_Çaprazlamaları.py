import seaborn as sns
import matplotlib.pyplot as plt
diamonds = sns.load_dataset("diamonds")
df = diamonds.copy()
print(df.head())

#Böyle dediğimizde bir sürekli değişkenin yoğunluk grafiğini alırız.
sns.kdeplot(df["price"],shade=True)
plt.show()


(sns
 .FacetGrid(df,
              hue = "cut",
              height = 5,
              xlim = (0, 10000))
 .map(sns.kdeplot, "price", shade= True)
 .add_legend()
)
plt.show()


sns.catplot(x = "cut", y = "price", hue = "color", kind = "point", data = df)
plt.show()