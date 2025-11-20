import pandas as pd
import numpy as np

#Create dictonary
fruits_protein={
    'Apple':0.3,
    'Banana':1.1,
    'Mango':0.8,
    'Orange':0.9,
    'Pineapple':0.5,
    'Grapes':0.6,
    'Watermelon':0.7,
    'Papaya':0.5,
    'Strawberry':0.8,
    'Blueberry':0.7
    }

s2=pd.Series(fruits_protein,name='Protien')
print(s2)
print(s2[s2>1])


#Logical operator

print(s2[(s2>0.5) & (s2<0.8)])#and operator
print(s2[(s2<0.5) | (s2>0.8)])#or operator
print(s2[~(s2>0.3)])#not operator

#modify values
s2['Apple']=0.4
print(s2)

ser=pd.Series(['a',np.nan,1,np.nan,2])
print(ser.notnull().sum())
           