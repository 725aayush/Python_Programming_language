# pie chart creation
#   plt.pie(x)

# pie chart attributes
# labels 
#   plt.pie(x,labels= labelarray)

# start angle
#   plt.pie(x,startange=0/90/...)

# explode
#   plt.pie(x,explode = explodearray)

# shadow
#   plt.pie(x,shadow=True)

# colours
#   plt.pie(x,color=colourarray)

# legend
#   plt.legend()
#   plt.legend(title="")

import matplotlib.pyplot as plt
import numpy as np

y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]
mycolor = ["hotpink","orange","blue","green"]
myexplode = [0.05,0,0,0]


plt.pie(y,colors=mycolor,labels=mylabels,explode=myexplode,shadow=True)
plt.legend(title="my fruites",loc="upper left")
plt.title("pie chart")
plt.show()

