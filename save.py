import pandas as pd
data={
    "Name":['Ram',"Shyam","Naman"],
    "Age":[34,45,12],
    "City":["lucknow","Pune","Hydrabad"]
}
df=pd.DataFrame(data)
print(df)
df.to_csv("output.csv",index=False)
df.to_excel("output.xlsx",index=False)
df.to_json("output.json",index=False)