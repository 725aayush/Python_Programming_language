# Seaborn is a powerful Python data visualization library built on Matplotlib 
# Install seaborn (if not already installed)
# >> pip install seaborn

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sns.set_theme(style="whitegrid") # "darkgrid", "white", "ticks"

tips = sns.load_dataset("tips") # Sample dataset (built-in to seaborn)
print(tips.head())
