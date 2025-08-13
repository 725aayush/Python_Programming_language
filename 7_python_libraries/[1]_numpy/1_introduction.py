# the main  use of numpy is the creation of array
# numpy means numerical python 
# numpy creates an ndarray

# >> pip install numpy
# alternative
# import subprocess as sp
# sp.run("pip install numpy")

# subcalling numpy moodule
import numpy as np # as used for reference name
# instead calling numpy every time

arr = np.array([1,2,3,4,5])
print(arr)

# the array values can be accessed through slicing and indexing
print(arr[0]) # 1
print(arr[:3]) # 1 2 3

# array can be created according to the dimensions
# we may check array dimension ussing <array>.ndim
# 0-d array
d0 = np.array(42)

# 1D array
d1 = np.array([1,2,3,4,5])

# 2D array
d2 = np.array([[1,2,3],[4,5,6]])

# 3D array
d3 = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])

print(d3.ndim)
print(d3)

# furthur we can create a more higher dimension array
d = np.array([13,14,15,16], ndmin=5)
print(d)
print(d.ndim)

# data types in numpy 
# we can provide different data types though if we defin the data type of array it may not access the array creation
temp = np.array([7,5,32,-1], dtype='f') # f -- float , S -- string, i -- int
print(temp.dtype)

# can be defined at initaialisation
dist = []
new_arr = dist.astype(bool)

