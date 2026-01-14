import seaborn as sns
planets = sns.load_dataset("planets")
df = planets.copy()

print(df.head())
print("*"*70)

print(df.shape)
print("*"*70)

print(df.columns)
print("*"*70)

# ÖNEMLİ !!!!!!!!!!!!!!!!!!
# Betimsel istatistiklere ulaşalım.
# Bu işlem eksik gözlemleri göz ardı eder ve kategorik değişkenleri dışarda bırakır.
#Sadece sayısal değişkenlere odaklanarak sonuç verir.
print(df.describe().T)
print("*"*70)

print(df.describe(include="all").T)
# Böyle yaparak tüm değişkenlere bakarak sonuç vermesini sağlayabiliriz ama bu çok anlamlı olmaz ve hatalı gözlemlere sebep olur. O nedenle biz kategorik ve sürekli değişkenleri ayrı ayrı inceleyeceğiz

