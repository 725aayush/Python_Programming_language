# A Pandas Series is like a column in a table.
# It is a one-dimensional array holding data of any type.
import pandas as pd

a= [1,7,2]
myvar=pd.series(a)
print(myvar)

print(myvar[0]) # index argument

# creating labels for series
myvar = pd.Series(a, index = ["x", "y", "z"])
print(myvar)
print(myvar["y"]) # accesing via labels

# key/values objects as series
calories = {"day1": 420, "day2": 380, "day3": 390}
myvar = pd.Series(calories)
print(myvar)

myvar = pd.Series(calories, index = ["day1", "day2"])
# Create a Series using only data from "day1" and "day2"

# Data sets in Pandas are usually multi-dimensional tables, called DataFrames.
# Series is like a column, a DataFrame is the whole table.