import pandas as pd

#Create dictonary
data={
    'Name':['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age':[25, 30, 35, 40, 28],
    'City':['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix'],
    'salary':[70000, 80000, 90000, 100000, 75000]
    
}

print(data)
df=pd.DataFrame(data)
print(df)
print(df.head(2))
print(df.tail(2))
print(df.columns)
print(df.iloc[1:4])
print(df.iloc[1:4,:2])#Selecting rows 1 to 3 and columns 0 to 1
print(df.loc[1:3])

print(df.loc[1:3,['Name','City']])
print(df[['Age','salary']])
print(df['Age'])

#deleting a column
print(df.drop('Age', axis=1))#Dropping Age column not changed in original df
print(df)

#deleting a row
print(df.drop(2, axis=0))#Dropping row with index 2 not changed in original df

#Adding a new column
df['Experience']=[2,5,7,10,3]
print(df)
print(df.info())
print(df.describe())

#shaping
print(df.shape)

#Brodcasting
df['salary_after_bonus']=df['salary']+5000
print(df['salary_after_bonus'])

#renaming columns
df.rename(columns={'Experience':'Exp'}, inplace=True)
#unique values

print(df['salary'].unique())
print(df['City'].nunique())
print(df['City'].value_counts())

#Data cleaning
print(df.isnull().sum())
print(df.dropna())#na=>null values
print(df.dropna(how='any')) #Dropping rows with any null values
print(df.dropna(how='all')) #Dropping rows with all null values
print(df.fillna(0)) #Filling null values with 0 its not good method
#fill null values with mean of the column
print(df['salary'].fillna(df['salary'].mean())) 

#fill median of the column
print(df['Age'].fillna(df['Age'].median()))

#fillna=>forward fill, backward fill(don't work first and last values null)
print(df.fillna(method='ffill')) #forward fill
print(df.fillna(method='bfill')) #backward fill

#replacing values
print(df.replace({'City':{'New York':'NYC', 'Los Angeles':'LA'}}))

#change in original df store these changes in column valuse
df['City']=df['City'].replace(['Chicago','Houston'],['CHI','HOU'])
print(df)


#adding a row
row={'Name':'Alice ', 'Age':25, 'City':'New York', 'salary':70000 , 'Exp':2, 'salary_after_bonus':75000}
df.loc[len(df)] = row
print(df)

#duplicates
df_dup=df[df.duplicated(keep="first")]
print(df_dup)

#invalid values
#lamda -> python
df.loc[df['Age']>28, 'Age']=df['Age'].mean()    
print("lamda",df)

#apply lambda function
def add_salary(x):
    return x+3000
df['salary']=df['salary'].apply(add_salary)
print(df)

df['salary']=df['salary'].apply(lambda x:x-3000)
print(df)
            
#sorting
print(df.sort_values(by='Age'))#ascending order

#sorting in descending order

print(df.sort_values(by='salary', ascending=False))   

#filtering
print(df[df['Age']>30]) 

print(df[(df['Age']>30) & (df['City']=='HOU')]) 
print(df[(df['Age']>30) | (df['City']=='NYC')])  

#grouping
grouped=df.groupby('City')
print(grouped['salary'].mean()) 
print(grouped['Age'].max()) 
print(grouped['Exp'].sum())       