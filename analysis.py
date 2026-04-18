import pandas as pd
import matplotlib.pyplot as plt
print("done")
df=pd.read_csv("C:/Users/sheeb/OneDrive/Desktop/ecommerce-analysis/data/data.csv",encoding='cp1252')
print(df.head())
print(df.isnull().sum())
print("done2")
print(df.duplicated().sum())
neg=df[(df['Quantity']<0)]
print(neg.head())
print("done3")
print(df.columns)
print(df.groupby('InvoiceNo')['CustomerID'].nunique())
df['InvoiceDate']=pd.to_datetime(df['InvoiceDate'],errors='coerce')
df=df[(df['CustomerID'].notnull())&(df['Quantity']>0)&(~df['InvoiceNo'].str.startswith('C'))&(df['InvoiceDate'].notnull()) & (df['Description'].notnull())]
print(df.head())
print("done4")
print(df.isnull().sum())
print('done5')
df['Revenue']=df['Quantity']*df['UnitPrice']
print(df.head())
print(df.columns)
top_products=df.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(10)
df['Month']=df['InvoiceDate'].dt.to_period('M')
df['Month']=df['Month'].astype(str)
print(df.columns)
print("---------------------------------------------------------")
print(df.groupby('Month')['Revenue'].sum().sort_values(ascending=False).head(10))
print("---------------------------------------------------------")
print(df.groupby('CustomerID')['Revenue'].sum().sort_values(ascending=False).head(10))
df['CustomerID']=df['CustomerID'].astype(int)
df['Year']=df['InvoiceDate'].dt.year
df['Month_num']=df['InvoiceDate'].dt.month
print(df.columns)
df.to_csv('Cleaned_data.csv',index=False)