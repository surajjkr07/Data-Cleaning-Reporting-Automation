import pandas as pd
import random

random.seed(42)

customers = []

for i in range(1, 201):
    customers.append([
        i,
        random.choice(["Alice","Bob","Charlie","David","Emma","John","Sophia"]),
        random.randint(18,65),
        random.choice(["Delhi","Mumbai","Pune","Hyderabad","Chennai"]),
        random.randint(5000,50000)
    ])

df = pd.DataFrame(customers, columns=[
    "CustomerID",
    "Name",
    "Age",
    "City",
    "Purchase"
])

# Add missing values
df.loc[5,"Age"] = None
df.loc[15,"Purchase"] = None
df.loc[25,"City"] = None

# Add duplicate rows
df = pd.concat([df, df.iloc[[10,20]]], ignore_index=True)

df.to_csv("Dataset/raw_data.csv", index=False)

print("Raw dataset created successfully!")