import pandas as pd

pd.DataFrame({
    'name':['Sato','Saito','Suzuki'],
    'age':[21,30,18],
    'address':['Tokyo','Gifu','Saitama'],
    'Brood':['A','AB','O']
},index=['i-1','i-2','i-3'])

pd.Series(
    ['Sato','Saito','Suzuki']
)

df=pd.read_excel('user_data.xlsx')
print(df)

df1=df.loc['0':'2', :]
print(df1)