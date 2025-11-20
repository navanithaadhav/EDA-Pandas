import pandas as pd

s=pd.Series([1, 3, 5, 7, 9, 11], index=['a', 'b', 'c', 'd', 'e', 'f'])

print(s)
print(s.dtype)
print(s.values)
print(s.index)
print(s[0:4])  #position based indexing
print(s['a':'c']) #label based indexing
print(s.iloc[2]) #location based indexing only used for original index
print(s.iloc[[1,3,4]]) #location based indexing

s.name='calories'
index=['Apple', 'Banana', 'Mango', 'Orange', 'Pineapple', 'Grapes']
s.index=index

print(s)
print(s['Mango'])

#loc lablel based indexing => stop is inclusive
print(s['Banana':'Orange'])
print(s.loc[['Banana','Orange',"Grapes"]])






