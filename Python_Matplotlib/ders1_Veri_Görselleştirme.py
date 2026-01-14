import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1,6)
print(x)
y = np.arange(2,11,2)
print(y)

print(plt.plot(x,y,"red")) #Grafiğimizin x ekseni x arrayinden, y ekseni ise y arrayinden al ve rengi kırmızı olsun.
plt.show() #Göstermek için yazmalıyız.


#Birden fazla grafik çizmek

plt.subplot(2,2,1) #2'ye 2 lik bir düzlem yapar ve sol üst 1 olur.
print(plt.plot(x,y,"blue"))
plt.subplot(2,2,2) #2'ye 2 lik bir düzlem yapar ve sağ üst 2 olur.
print(plt.plot(y,x,"red"))
plt.subplot(2,2,3) #2'ye 2 lik bir düzlem yapar ve sol alt 3 olur.
print(plt.plot(x*x,y,"green"))
plt.subplot(2,2,4) #2'ye 2 lik bir düzlem yapar ve sağ alt 4 olur.
print(plt.plot(x,y*y,"black"))
plt.show()

#FİGÜRE OLUŞTURMAK

fig = plt.figure()

axes1 = fig.add_axes([0.1,0.2,0.8,0.6])
#1.parametre ==> x ekseninin soldan ne kadar uzakta başlayacağı
#2.parametre ==> y ekseninin aşağıdan ne kadar uzakta başlayacağı
#3.parametre ==> x ekseninin uzunluğu
#4.parametre ==> y ekseninin uzunluğu
#En sol ve en sağ arası toplamda 1 olarak düşünebiliriz.

axes2 = fig.add_axes([0.3,0.4,0.2,0.3])
#Çok sayıda eksen oluşturabiliriz bir figüre üzerinde

#Eksenler içine grafiklerimizi çizdik.
axes1.plot(x,y,"red")
axes2.plot(y,x,"yellow")

#Eksenlerimizi isimlendirdik.
axes1.set_xlabel("Outer X")
axes1.set_ylabel("Outer Y")
axes1.set_title("Outer GRAPH")

axes2.set_xlabel("Inner X")
axes2.set_ylabel("Inner Y")
axes2.set_title("Inner GRAPH")

#Göstermek için zorunlu
plt.show()