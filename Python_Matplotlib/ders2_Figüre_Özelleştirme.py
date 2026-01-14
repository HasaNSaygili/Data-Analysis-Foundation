import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1,6)
print(x)
y = np.arange(2,11,2)
print(y)

#Çoklu figüre oluşturma
fig,axes = plt.subplots(nrows=2,ncols=1) #Default değerler 1dir.Şuan 2ye 1 bir figüre oluşturdu.Toplam 2 tane olacak.
#!!! axesler bir axes arrayinde tutulur. 

#Array olduğu için içinde dolanıp birden fazla axes çizdirebiliriz.
"""
for ax in axes:
    ax.plot(x,y)
"""
axes[0].plot(x,y)
axes[0].set_title("First Axes") 
axes[1].plot(x,x**3)
axes[1].set_title("Second Axes")  


plt.tight_layout() #Figürleri birbirlerinden ayırmak için kullanılır.Daha iyi bir görüntü için

plt.show()


fig1 = plt.figure(figsize=(10,10)) #Figsize boyutu belirler.

axes1 =fig1.add_axes([0,0,1,1])
axes1.plot(x,y,"purple")
plt.show()


fig2,axes2 = plt.subplots(nrows=2,ncols=1)

axes2[0].plot(x,y,"red")
axes2[0].set_title("First Axes")
axes2[1].plot(x,x**0.5,"purple")
axes2[1].set_title("Second Axes")
plt.tight_layout()
plt.show()
#fig2.savefig("Figüre1.png") #Figürümüzü olduğumuz klasöre png olarak kaydettik.
fig2.savefig("Figüre1.pdf") #Figürümüzü olduğumuz klasöre pdf olarak kaydettik.



fig3 = plt.figure(figsize=(6,4))

axes3 = fig3.add_axes([0,0,1,1])

axes3.plot(x,x**0.5,"red",label = " Square root of x")
axes3.plot(x,x**2,"purple",label = "Square of x")
axes3.plot(x,x**3,"yellow",label = "Triple of x")
axes3.legend() #Grafik belirteçleri gözükmesi için lazım.
plt.show()