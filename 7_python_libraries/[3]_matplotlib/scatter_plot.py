import matplotlib.pyplot as plt
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
plt.scatter(x,y)
# by this we can create a single scatter chart

# for comparing two scatter chart
x = np.array([2,2,8,1,15,8,12,9,7,3,11,4,7,14,12])
y = np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
plt.scatter(x, y)

plt.show()

# we can apply colors to scatter via
# scatter(x,y,color="color")
# if we want to apply particualr colour to each points we can do that too
#   colors = np.array(["red","green","blue","yellow","pink","black","orange","purple","beige","brown","gray",
#                       "cyan","magenta"])
#   plt.scatter(x, y, c=colors)

# colormap 
# A colormap is like a list of colors, where each color has a value that ranges from 0 to 100
# syntax -- plt.scatter(x, y, c=colors, cmap='viridis')
# using -- plt.colorbar() -- we can show a colorbar at plot area


# similar to colors we can resize particular points using array


# alpha
# alpha defines the transperency 
