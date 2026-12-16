import pandas as pd

data={
    "Name":["naman","harshit","aman","gaurav","aditya","nandini","unnati","ankita"],
    "Age":[45,23,45,65,21,78,32,22],
    "Salary":[50000,65000,76000,320000,12000,43000,55000,100000],
    "Performance Score":[67,56,23,78,99,76,55,89]
}

df=pd.DataFrame(data)

# print(df)

# print("names")
# name=df["Name"]
# print(name)

# subset=df[["Name","Age"]]
# print(subset)

# high_sal=df[df["Salary"]>50000]
# print(high_sal)

print("On the basis of salary and age")
filtering=df[(df["Salary"]>50000) & (df["Age"]>40)]
print(filtering)