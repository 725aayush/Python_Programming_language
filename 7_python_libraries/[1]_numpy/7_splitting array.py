# Splitting is reverse operation of Joining
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])
newarr = np.array_split(arr, 3) # 3 arrays will be create , 
print(newarr)

# for uneven number and division it may adjust in the end

# accessing the splited array 
print(newarr[0])
print(newarr[1])
print(newarr[2])

# splitting 2d arrays
arr = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12]])
newarr = np.array_split(arr, 3)

newarr = np.array_split(arr, 3) # doing it again Split the 2-D array into three 2-D arrays

# Split the 2-D array into three 2-D arrays along columns
newarr = np.array_split(arr, 3, axis=1)

# alternatively we can ude :
newarr = np.hsplit(arr, 3)
