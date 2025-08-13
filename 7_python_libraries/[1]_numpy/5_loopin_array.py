import numpy as np

arr = np.array([1, 2, 3])
for x in arr: # similar to of list
  print(x) 

arr1 = np.array([[1, 2, 3], [4, 5, 6]])
arr2 = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

# if we want to access the elements only then we can apply only single loop
# but if we have to access the arrays through we have to apply multiple loop over the array 
# numbers of loop depends on the dimension of the array

for x in arr2:
  for y in x:
    for z in y:
      print(z)

# for iterations we have two functions
# nditer()
for x in np.nditer(arr):
  print(x)

for x in np.nditer(arr, flags=['buffered'], op_dtypes=['S']): 
  pass # Iterating Array With Different Data Types

for x in np.nditer(arr1[:, ::2]):
  pass # Iterating With Different Step Size

# Enumerated Iteration Using ndenumerate()
for idx, x in np.ndenumerate(arr):
  print(idx, x) # Enumerate on following 1D arrays elements

for idx, x in np.ndenumerate(arr2):
  print(idx, x) # Enumerate on following 2D array's elements
