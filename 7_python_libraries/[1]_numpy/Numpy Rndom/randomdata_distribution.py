"""
What is Data Distribution?
Data Distribution is a list of all possible values, and how often each value occurs.
Such lists are important when working with statistics and data science.

The random module offer methods that returns randomly generated data distributions.

Random Distribution
A random distribution is a set of random numbers that follow a certain probability density function.
Probability Density Function: A function that describes a continuous probability. i.e. probability of all values in an array.
"""

import numpy as np
from numpy import random

x = random.choice([3, 5, 7, 9], p=[0.1, 0.3, 0.6, 0.0], size=(100))
print(x)

# Shuffling Arrays
arr = np.array([1, 2, 3, 4, 5])
random.shuffle(arr)
print(arr)

# Generating Permutation of Arrays
arr = np.array([1, 2, 3, 4, 5])
print(random.permutation(arr))