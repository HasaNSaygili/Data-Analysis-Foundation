import pandas as pd

#csv dosyasından okuma
#************************
dataset = pd.read_csv("C:/Users/USER/OneDrive/Masaüstü/Yazılım/Python_Pandas/USvideos.csv")
#Daha doğru bir okuma için sep="" parametresini kullan.
print(dataset)
#İnternetten aldığımız veriyi bir datasete çevirdik dosyadan okuyarak.

newdataset1 = dataset.drop(["video_id","trending_date"],axis=1)
print(newdataset1)
#Datasetten 2 tane column sildik.

print("*"*30)

newdataset1.to_csv("USvideosNew.csv")
#Yeni bir dosyaya yazdık.

newdataset1.to_csv("USvideosNew2.csv",index=False)
#İndexler olmadan yazdık

#excel dosyasından okuma
#*************************
excelset = pd.read_excel("C:/Users/USER/OneDrive/Masaüstü/Yazılım/Python_Pandas/excelfile.xlsx")
print(excelset)

print("*"*30)

excelset["Column5"] = ["Mustafa","Murat","Coşkun","Udemy"]
print(excelset)
#Yeni bir sütun ekledik.

excelset.to_excel("excelfileNew.xlsx")
#Güncellenmiş datasetimizi yeni bir excel dosyasına yazdık.


#HTML SAYFALARINDAN VERİ OKUMA

new = pd.read_html("https://www.contextures.com/xlsampledata01.html",header=0)
#Header=0 ibaresi 0.index satırını column isimleri olarak almamızı sağlar.
print(new)
print(new[0])