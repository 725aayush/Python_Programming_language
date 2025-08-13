import pandas as pd

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

#load data into a DataFrame object:
ddd = pd.DataFrame(data)

print(ddd) 

# using loc we can locate the rows , if we provide index we can also access index via loc
print(ddd.loc[0])

df = pd.DataFrame(data, index = ["day1", "day2"])
print(ddd.loc["day2"])

# we can Load Files Into a DataFrame
df = pd.read_csv('data.csv')

# reading csv file
pd.read_csv('.csv')
print(pd.options.display.max_rows)

# we can also load a .json file as data frame
df = pd.read_json('.json') 

# data frame can also be analyzed using pandas
print(df.info()) # return the details present
print(df.head()) # return the first 10 rows
print(df.tail()) # returns last 10 rows