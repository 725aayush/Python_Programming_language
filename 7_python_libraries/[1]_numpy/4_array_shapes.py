import numpy as np
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print(arr.shape)

# shape returns a tuple with each index having the number of corresponding elements
# new array

arr1 = np.array([1, 2, 3, 4], ndmin=5)
print('shape of arr1 :', arr1.shape)

# Integers at every index tells about the number of elements the corresponding dimension has

# we can reshape the array after creation
arr2 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
newarr = arr2.reshape(4, 3) # reshape from 1d to 2d
print(newarr)

newarr = arr.reshape(2, 3, 2)
print(newarr)

newarr = arr.reshape(2, 2, -1) # Unknown Dimension

newarr = arr.reshape(-1) # Flattening the arrays