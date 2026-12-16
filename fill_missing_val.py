import pandas as pd
data={
    "Name":["naman","harshit",None,"gaurav","aditya","nandini","unnati","ankita"],
    "Age":[45,23,45,65,21,78,32,22],
    "Salary":[50000,None,76000,320000,12000,43000,55000,100000],
    "Performance Score":[67,56,23,78,99,76,55,89]
}
df=pd.DataFrame(data)
df["Name"]=df["Name"].fillna("Unknown")
# df.fillna(0,inplace=True)
df["Salary"]=df["Salary"].fillna(df["Salary"].mean())
print(df)