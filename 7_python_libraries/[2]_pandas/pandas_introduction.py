# pandas means pannel data 
# used for data analysis which create , load , analyze , clean the data present in tabular form

# it works on 3=2 data structure
# one is series i.e. 1 d column based data
# other one is data frame which is tabular data , collectively rows and columns

# importing pandas library 
import pandas as pd

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)
print(myvar)

# checking version of pandas
print(pd.__version__)