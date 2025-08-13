# Sorting Arrays
import numpy as np

arr = np.array([3, 2, 0, 1])
print(np.sort(arr))

arr1 = np.array(['banana', 'cherry', 'apple'])
print(np.sort(arr1)) # Sort the array alphabetically

arr2= np.array([True, False, True])
print(np.sort(arr2)) # Sort a boolean array

# Sorting a 2-D Array
arr3 = np.array([[3, 2, 4], [5, 0, 1]])
print(np.sort(arr3))
