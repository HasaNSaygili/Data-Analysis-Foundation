import numpy as np
import matplotlib.pyplot as plt

x = np.arange(1,6)

fig = plt.figure()
axes = fig.add_axes([0,0,1,1])
axes.plot(x,x**2,"red",linewidth=10) #linewidth = lw = çizgi kalınlığıdır
plt.show()

fig1 = plt.figure()
axes1 = fig1.add_axes([0,0,1,1])
axes1.plot(x,x**2,"red",linewidth=2,linestyle = "--") #Kesikli bir çizgi olur
plt.show()

fig2 = plt.figure()
axes2 = fig2.add_axes([0,0,1,1])
axes2.plot(x,x**2,"red",linewidth=2,linestyle = ":") #Çizgimiz noktalardan oluşur.
plt.show()

fig3 = plt.figure()
axes3 = fig3.add_axes([0,0,1,1])
axes3.plot(x,x**2,"red",linewidth=2,linestyle = "-.") #Çizgimiz nokta ve çizgilerden oluşur.
plt.show()

fig4 = plt.figure()
axes4 = fig4.add_axes([0,0,1,1])
axes4.plot(x,x**2,"red",linewidth=2,marker="o",markersize=5,markerfacecolor ="blue",markeredgecolor="yellow",markeredgewidth=2) # x eksenindeki tam sayılara yuvarlak işaretleyici koyar.

axes4.set_xlim(0,20) #X eksenini uzattık
axes4.set_ylim(0,50) #Y eksenini uzattık
plt.show()