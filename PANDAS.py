import pandas as pd
a=[10,20,30,40]
# print(pd.Series(a))
# convert iterable object to series
# a=[10,20,30,40]
# c=(10,20,30,40)
# d={"a":10,"b":20,"c":30,"d":40}
# b={10,20,30,40} #SET IS UNORDED SO SERIES IS NOT POSSIBLE 
# print(pd.Series(a))
# print(pd.Series(c))
# print(pd.Series(d))
# print(pd.Series(b))
# show the functions od pandas
# print(pd.DataFrame(a))
# print(pd.DataFrame(c,index=[1,2,3,4],columns=["Students marks:"]))
# print(pd.DataFrame(d))
# DataFrameobj.head(top 5 records)
# DataFrameobj.tail(bottom 5 records)
# DataFrameobj.describe()[max,min,percentage ..etc decrete statistics]\
# df.isnull().sum()
# df['age']=df['age'].fillna(df['age'].mean())

print(pd.DataFrame(a))