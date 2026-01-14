import seaborn as sns
planets = sns.load_dataset("planets")
df = planets.copy()

# Hiç eksik gözlem var mı bakalım.
print(df.isnull().values.any())
#True dönerse demekki eksik gözlem var ve bunu gidermeliyiz.
print("*"*70)

#Hangi değişkende kaç tane eksik gözlem var bakalım.
print(df.isnull().sum())
print("*"*70)

#Kısa ibr çözüm: Belirli bir değişkende bulunan tüm NA değerlere 0 verebiliriz.
#df["degisken_ismi"].fillna(0, inplace = True)

#Kısa ibr çözüm: Belirli bir değişkende bulunan tüm NA değerlere ortalama değer verilebilir.
#df["degisken_ismi"].fillna(df.degisken_ismi.mean(), inplace = True)

# Veri setinde bulunan tüm NA değerlere ortalama değer verilebilir.
#df.fillna(df.mean(), inplace = True)

#FAKAT BUNLAR GEÇİCİ ÇÖZÜMLERDİR VE TEHLİKELİDİRLER. VERİ SETİNİN YAPISINI BOZABİLİRLER VE YAPACAĞIMIZ ÇIKARIMLARIN HATA PAYINI ARTTIRIRLAR.

