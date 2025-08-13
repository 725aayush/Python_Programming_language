import matplotlib.pyplot as plt
import numpy as np

# Sample data
data1 = np.random.normal(loc=0, scale=1, size=100)
data2 = np.random.normal(loc=2, scale=0.5, size=100)
data3 = np.random.normal(loc=-1, scale=2, size=100)

# Create multiple box plots
plt.boxplot([data1, data2, data3], labels=['Dataset 1', 'Dataset 2', 'Dataset 3'])

# Add title and labels
plt.title("Comparison of Data Distributions")
plt.ylabel("Value")
plt.xlabel("Dataset")

# Display the plot
plt.show()