import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
# color palletes
# Available palettes: deep, muted, pastel, bright, dark, colorblind
sns.set_palette("husl")
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="size")
plt.show()

# figure size and labels
plt.figure(figsize=(10, 6))
sns.boxplot(data=tips, x="day", y="total_bill")
plt.title("Customized Box Plot", fontsize=16)
plt.xlabel("Day of Week", fontsize=12)
plt.ylabel("Total Bill ($)", fontsize=12)
plt.show()

