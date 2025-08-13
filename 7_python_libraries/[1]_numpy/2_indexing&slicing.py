from numpy import array
# accesing the 0 and 1 dim array is similar to the accesing of list and strings
# for higher dimensions we have to access according to the position and index 

# 2D array
arr = array([[0,1,2,3,4],[5,6,7,8,9]])
# if we want to find 4 
# we access the first array which have index 0 and then the '4' have index 4(position 5)
print(arr[0,4]) 

# similarly for 3D array
arr1 = array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print(arr1[0, 1, 2])

# for slicing we the main step is same but accesing the desierd array will be same as index
print(arr1[0,1,0:])
print(arr[0:2, 2]) # this return the 2 index value for the 0 and 1 index arrays

# the negative slicing will be same as lists slicing