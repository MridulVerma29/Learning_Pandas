import pandas as pd

df_customer=pd.DataFrame({
    "Name":["Aman","Ajay","Chandan"],
    "Customer_id":[1,2,3]
})
df_orders=pd.DataFrame({
    "Customer_id":[1,2,7],
    "Order_amount":[2000,3000,5000]
})

df_merged=pd.merge(df_customer,df_orders,on="Customer_id",how="inner")
print("By using inner join")
print(df_merged)

df_merged_cross=pd.merge(df_customer,df_orders,how="cross")
print("By using outer join")
print(df_merged_cross)