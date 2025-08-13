# ufunc is universal function which store at the numpy module
# several predefined numpy functions are stored using ufunc 
# you may store any newly created function in numpy module

import numpy as np

def myadd(x, y):
  return x+y

myadd = np.frompyfunc(myadd, 2, 1)
print(myadd([1, 2, 3, 4], [5, 6, 7, 8]))

# The frompyfunc() method takes the following arguments:
# function - the name of the function.
# inputs - the number of input arguments (arrays).
# outputs - the number of output arrays

# Check if a Function is a ufunc
print(type(np.add))
print(type(np.concatenate))

# many functions are there which can perform arithematic , summanization , roundingoff , lcm , gcd etc ....
