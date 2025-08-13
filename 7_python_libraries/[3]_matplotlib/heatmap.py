import matplotlib.pyplot as plt
import numpy as np

# Sample data (e.g., a correlation matrix)
data = np.random.rand(5, 5)

# Create the heatmap
plt.figure(figsize=(8, 6))
plt.imshow(data, cmap='viridis', origin='lower') # 'origin' can be 'lower' or 'upper'

# Add a colorbar
plt.colorbar(label='Value Magnitude')

# Add labels (optional)
plt.xticks(np.arange(data.shape[1]), ['Col 1', 'Col 2', 'Col 3', 'Col 4', 'Col 5'])
plt.yticks(np.arange(data.shape[0]), ['Row 1', 'Row 2', 'Row 3', 'Row 4', 'Row 5'])

plt.title('Simple Matplotlib Heatmap')
plt.show()