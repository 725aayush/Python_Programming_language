import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sns.set_theme(style="whitegrid") # "darkgrid", "white", "ticks"

tips = sns.load_dataset("tips") # Sample dataset (built-in to seaborn)

sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time")
plt.title("Total Bill vs Tip Amount by Meal Time")
plt.show()
