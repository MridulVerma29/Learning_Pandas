import pandas as pd

df_customer=pd.DataFrame({
    "Name":["Aman","Ajay","Chandan"],
    "Customer_id":[1,2,3]
})
df_orders=pd.DataFrame({
    "Customer_id":[1,2,7],
    "Order_amount":[2000,3000,5000]
})

df_concat=pd.concat([df_customer,df_orders],ignore_index=True)
print(df_concat)
df_concat_1=pd.concat([df_customer,df_orders],axis=1,ignore_index=True)
print(df_concat_1)

