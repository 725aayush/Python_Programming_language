import numpy as np

arr = np.array([1, 2, 3, 4, 5, 4, 4])
# Find the indexes where the value is 4
x = np.where(arr == 4)
print(x)

x = np.where(arr%2 == 0) # Find the indexes where the values are even ( for odd : arr%2 == 0 )

# Search Sorted
# There is a method called searchsorted() which performs a binary search in the array
arr = np.array([6, 7, 8, 9])
x = np.searchsorted(arr, 7)

x = np.searchsorted(arr, 7, side='right') # Search From the Right Side

x = np.searchsorted(arr, [2, 4, 6]) # Multiple Values