import seaborn as sns
import matplotlib.pyplot as plt

flights = sns.load_dataset("flights")
sns.lineplot(data=flights, x="month", y="passengers", hue="year")
plt.title("Passengers Over Time")
plt.xticks(rotation=45)
plt.show()