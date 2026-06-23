#Pandas :- it is provides functions for data creation, selection, cleaning, analysis, aggregation, and file handling
#--head(), tail(), info(), describe(), loc[], iloc[], drop(), fillna(), groupby(), sort_values(), read_csv()



import pandas as pd
df=pd.read_excel("/content/people_data.xlsx")    #here take any csv or excel files
print(df)

print(df.head())

print(df.tail())

print(df.describe())

print(df.shape)

df["Name"]
print(df[["Name","Age"]])
print(df.isnull().sum())
print(df.isnull())

df[df.isnull().any(axis=1)]

df.fillna(0)

df.dropna()

df["Age"].fillna(df["Age"].mean(),inplace=True)
print(df)


#my suggestion is use google colab for easy to upload files
