import pandas as pd
data={
    "Name":["naman","harshit","aman","gaurav","aditya","nandini","unnati","ankita"],
    "Age":[45,23,45,65,21,78,32,22],
    "Salary":[50000,65000,76000,320000,12000,43000,55000,100000],
    "Performance Score":[67,56,23,78,99,76,55,89]
}
df=pd.DataFrame(data)
print(df)
df.insert(0,"Emp_Id",[10,20,30,40,50,60,70,80])
df["Bonus"]=df["Salary"]*0.1
print(df)