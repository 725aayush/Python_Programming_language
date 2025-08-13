import matplotlib.pyplot as plt

yscale = [10, 18, 7, 45]

# line chart is plotted using plot function only
# for displaying two seperate line 
xscale = [13, 22, 25, 43]

plt.plot(yscale, color = "#2952a3", linewidth = "2.5")
plt.plot(xscale,color="red",linewidth='2.5')
plt.grid()
plt.show()