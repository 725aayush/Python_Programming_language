# through python we can clean and transform data

# cleaning empty cells
import pandas as pd

df = pd.read_csv('data.csv')

new_df = df.dropna()
print(new_df.to_string()) # new data frame with empty cells

df.dropna(inplace = True)
print(df.to_string()) # changes the file 

df.fillna(130, inplace = True) # replace the empty cells

df.fillna({"Calories": 130}, inplace=True) # replacing the conditional cells

# replacing via mean , mode and median
x = df["Calories"].mean()
df.fillna({"Calories": x}, inplace=True)

x = df["Calories"].median()
df.fillna({"Calories": x}, inplace=True)

x = df["Calories"].mode()[0]
df.fillna({"Calories": x}, inplace=True)


# claeaning data with wrong formats
df['Date'] = pd.to_datetime(df['Date'], format='mixed')
print(df.to_string())

# here few dates are written in wrong format , this operation will clean them


df.dropna(subset=['Date'], inplace = True) # Remove rows with a NULL value in the "Date" column

# replacing data with wrong infromation
df.loc[7, 'Duration'] = 45 # Set "Duration" = 45 in row 7

for x in df.index:
  if df.loc[x, "Duration"] > 120:
    df.loc[x, "Duration"] = 120

# Loop through all values in the "Duration" column.
# If the value is higher than 120, set it to 120

# removing rows
for x in df.index:
  if df.loc[x, "Duration"] > 120:
    df.drop(x, inplace = True)


# finding duplicates
print(df.duplicated())
# Returns True for every row that is a duplicate, otherwise False

# removing
df.drop_duplicates(inplace = True)

df.corr # it provides the correlation betweeen the coloumns

# furthur this data can be used for plotting may graph and visualize it 
