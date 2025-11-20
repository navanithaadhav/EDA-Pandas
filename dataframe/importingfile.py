import pandas as pd
from pathlib import Path

file_path =file_path = "C:/Users/navan/OneDrive/Desktop/python/pandas/dataframe/student_report.xlsx"

df = pd.read_excel(file_path)

# Display the first 5 rows
print(df)
 # cleaning
 
# print(df.isnull().sum())

# print(df['Price'].fillna(df["Price"].mean(), inplace=True))
# print(df.fillna(method='ffill', inplace=True))

# print(df.isnull().sum())

