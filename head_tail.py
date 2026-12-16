import pandas as pd
df=pd.read_json("sample_Data.json")

# to print firdt 10 lines
print(df.head(10))

# by default 5 rows
print(df.tail())