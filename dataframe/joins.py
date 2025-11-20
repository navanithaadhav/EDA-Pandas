import pandas as pd

#Create dictonary
department_info = {
    'Dept_ID': [101, 102, 103, 104],
    'Dept_Name': ['HR', 'Finance', 'IT', 'Marketing'],
    'Location': ['New York', 'Chicago', 'San Francisco', 'Los Angeles'],
    'Manager': ['Alice', 'Bob', 'Charlie', 'David']
    }

df=pd.DataFrame(department_info)
print(df)

#Create another dictionary
lessons_learned = {
    'Dept_ID': [105, 106],
    'Dept_Name': ['Sales', 'R&D'],
    'Location': ['Boston', 'Seattle'],
    'Manager': ['Eva', 'Frank']
    }
df2=pd.DataFrame(lessons_learned)
print(df2)

#row vise concatenation
print(pd.concat([df, df2]))

#column vise concatenation
print(pd.concat([df, df2],axis=1))

print(pd.merge(df, df2, how='outer', on='Dept_ID' ))

