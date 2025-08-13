import numpy as np

# for copying the array 
arr1 = np.array([4,56,33,78])
arr2 = arr1.copy()
arr3 = arr1.view()

# now if we made changes in arr2, arr1 wont change while for arr3 it will perform same operation
arr2[0]=45
print(arr2)
print(arr1)

arr3[0]=45
print(arr3)
print(arr1)

# we can view the base of the array
print(arr1.base)
print(arr2.base)
print(arr3.base)