import matplotlib.pyplot as plt
import seaborn as sns

tips = sns.load_dataset("tips")

corr = tips.corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()