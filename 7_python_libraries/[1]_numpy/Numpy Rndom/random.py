# random is the numpy function used for creation of random integer
from numpy import random

x = random.randint(100)
print(x)  # generates an number / integer

x = random.rand()
print(x) # generates a float value

x=random.randint(100, size=(5))
print(x) # Generate a 1-D array containing 5 random integers from 0 to 100
# for 2d array with 3 rows and 5 columns -- size=(3, 5)

# for chosing a random number from array
x = random.choice([3, 5, 7, 9])
print(x)

