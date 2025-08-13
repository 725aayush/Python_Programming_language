# used to display multiple charts in single image
import matplotlib.pyplot as plt

# this procedure will be done through subplot function
# .subplot(number_of_rows_total,number_of_columns_total,chart_number)

#plot1
arr1 = [10, 20, 30 ,40]
plt.subplot(1,2,1)
plt.plot(arr1)
plt.title("graph 1") # entitling particular graph
plt.grid() # can be used particularly

# plot 2
arr2 = [16, 25, 36, 49]
plt.subplot(1,2,2)
plt.plot(arr2)
plt.title("graph 2")

plt.suptitle("subplotting") # entitling complete 
plt.show()

# for multiple graphs we can change the subplot and how we want to show them 
""" consider we have 5 sub plots , now we want to show them in 3 lines and 2 columns we can do it as
    subplot(3,2,1)
    subplot(3,2,2)
    subplot(3,2,3)
    subplot(3,2,4)
    subplot(3,2,5)  
    """