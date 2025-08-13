import numpy as np

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

arr = np.concatenate((arr1, arr2))
print(arr) # using concatenate it creates a 1 d array

arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])
arr = np.concatenate((arr1, arr2), axis=1) # Join two 2-D arrays along rows (axis=1)

# we may use stack() for joining for higher dimensions
arr = np.stack((arr1, arr2), axis=1)

# Stacking Along Rows
arr = np.htack((arr1, arr2), axis=1)

# Stacking Along Columns
arr = np.vstack((arr1, arr2))

# Stacking Along Height (depth)
arr = np.dstack((arr1, arr2))