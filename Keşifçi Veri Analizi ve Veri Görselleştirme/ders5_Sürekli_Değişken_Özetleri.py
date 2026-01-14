import seaborn as sns
planets = sns.load_dataset("planets")
df = planets.copy()
print(df.head(10))
print("*"*70)

#Sürekli Değişkenleri Seçtik
#Sadece sürekli değişkenlerin oldupu yeni bir dataframe oluşturduk.
df_num = df.select_dtypes(["float64","int64"])
print(df_num.head())
print("*"*70)

#Tüm değişkenlerin betimsel istatistiklerine ulaştık.
print(df_num.describe().T)
print("*"*70)

#Sadece belirli bir değişkenin betimsel istatistiklerine ulaştık.
print(df_num["distance"].describe())
print("*"*70)

#İstatistiklere özelleştirme yaptık.
print("Ortalama: " + str(df_num["distance"].mean()))
print("Dolu Gözlem Sayısı: " + str(df_num["distance"].count())) 
print("Maksimum Değer: " + str(df_num["distance"].max()))
print("Minimum Değer: " + str(df_num["distance"].min()))
print("Medyan: " + str(df_num["distance"].median()))
print("Standart Sapma: " + str(df_num["distance"].std()))