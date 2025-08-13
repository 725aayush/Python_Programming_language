import matplotlib.pyplot as plt

xaxis = [1,2,3,4,5,6,7]
yaxis = [1,4,9,16,25,36,49]
plt.title("square of numbers", loc='center')
plt.xlabel("number 0-7",)
plt.ylabel("squared values")

plt.plot(xaxis,yaxis, color='blue',marker='o') # 'o' provided removes the line
plt.grid()
plt.show()

# if we doesn't provide the xaxis default will start with 0 and ends at infinite

# labelling in plot()
# we can label the chart title , x axis , y axis 
# this can be done as
#   plt.title("square of numbers")
#   plt.xlabel("number 0-7")
#   plt.ylabel("squared values")
# we may provide font properties as
# .title("", fontdict=font1)
# .xlabel("", fontdict=font2)
#font1 = {'family':'serif','color':'blue','size':20}
#font2 = {'family':'serif','color':'darkred','size':15}
# title can also be shifted 
#   .title("",loc= 'left')

# we can display grid using plt.grid()
# using grid(axis = 'x') or 'y' we may allow grid at x and y axis only
# the lines of grid can be attributed as the line (ls,c,lw)

