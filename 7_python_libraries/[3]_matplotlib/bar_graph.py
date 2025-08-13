# creation of bar graph vertically
#   plt.bar(x,y)

# creation of horizontal bar graph
#   plt.barh(x,y)

# colour of bar graph
#   plt.bar(x,y,color="")
# 140 colour name supported or uwe can use hex values

# changing width
# for vertical bar graph
#   plt.bar(x,y,width="0.5")
# for horizontal graph
#   plt.barh(x,y,height(0.5))

import matplotlib.pyplot as plt

x = ['A','B','C','D','E']
y = [45,72,34,66,90]

plt.subplot(1,2,1)
plt.bar(x,y,color="red",width=0.5)
plt.title("bar graph")

plt.subplot(1,2,2)
plt.barh(x,y,color='blue',height=0.3)
plt.title("horizontal bar graph")

plt.show()