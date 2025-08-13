from math import log
import numpy as np
arr1 = []
arr2 = []

# Simple Arithmetic 
# Addition
newarr = np.add(arr1, arr2)

# Subtraction
newarr = np.subtract(arr1, arr2)

# Multiplication
newarr = np.multiply(arr1, arr2)

# Division
newarr = np.divide(arr1, arr2)

# Power
newarr = np.power(arr1, arr2)


# Remainder
newarr = np.mod(arr1, arr2)
newarr = np.remainder(arr1, arr2)

# Quotient and Mod
newarr = np.divmod(arr1, arr2)

# Absolute Values
newarr = np.absolute(arr1)

# Rounding Decimals
# There are primarily five ways of rounding off decimals in NumPy:
#   truncation
#   fix
#   rounding
#   floor
#   ceil
# examples are shown respectively
arr = np.trunc([-3.1666, 3.6667]) 
arr = np.fix([-3.1666, 3.6667])
arr = np.around(3.1666, 2)
arr = np.floor([-3.1666, 3.6667])
arr = np.ceil([-3.1666, 3.6667])

# logarithmic functions
# Log at Base 2
arr = np.arange(1, 10)
print(np.log2(arr))

# Log at Base 10
print(np.log10(arr))

# Natural Log, or Log at Base e
print(np.log(arr))

# Log at Any Base
nplog = np.frompyfunc(log, 2, 1)
print(nplog(100, 15))

# summations
newarr = np.sum([arr1, arr2]) # return single int value

# Summation Over an Axis
newarr = np.sum([arr1, arr2], axis=1)

# Cummulative Sum
newarr = np.cumsum(arr)

# product
x = np.prod(arr) # Products
x = np.prod([arr1, arr2]) 
newarr = np.prod([arr1, arr2], axis=1) # Product Over an Axis
newarr = np.cumprod(arr) # Cummulative Product

# NumPy Differences
# Differences
newarr = np.diff(arr)

newarr = np.diff(arr, n=2)
# the discrete difference with n = 2 would be [2-1, 3-2, 4-3] = [1, 1, 1] , then, 
# since n=2, we will do it once more, with the new result: [1-1, 1-1] = [0, 0]

# LCM Lowest Common Multiple
num1 = 4
num2 = 6
x = np.lcm(num1, num2)

x = np.lcm.reduce(arr) # Finding LCM in Arrays

# GCD Greatest Common Devisor / hcf
x = np.gcd(num1, num2)

x = np.gcd.reduce(arr) # Finding GCD in Arrays

# Trigonometric Functions
deg = 270
rad = np.pi/2
x = np.sin(np.pi/2) # sine value of PI/2

arr = np.array([np.pi/2, np.pi/3, np.pi/4, np.pi/5])
x = np.sin(arr)

# Convert Degrees Into Radians
x = np.deg2rad(deg)

# Radians to Degrees
x = np.rad2deg(rad)

# Finding Angles
x = np.arcsin(1.0)

# Hypotenues
base = 3
perp = 4
x = np.hypot(base, perp)


# Hyperbolic Functions
# NumPy provides the ufuncs sinh(), cosh() and tanh() that take values in radians and 
# produce the corresponding sinh, cosh and tanh values..

x = np.arctanh(arr)

# we can create sets using numpy 
arr = np.array([1, 1, 1, 2, 3, 4, 5, 5, 6, 7])
x = np.unique(arr)

# Finding Union
newarr = np.union1d(arr1, arr2)

# Finding Intersection
newarr = np.intersect1d(arr1, arr2, assume_unique=True)

# Finding Difference
newarr = np.setdiff1d(arr1, arr2, assume_unique=True)

# Finding Symmetric Difference
newarr = np.setxor1d(arr1, arr2, assume_unique=True)