import pandas as pd

df = pd.read_csv("data/churn_v2.csv")

# Simulate a change in customer monthly charges
df["monthly_fee"] = df["monthly_fee"] + 40

df.to_csv("data/churn_v2_shifted.csv", index=False)

print("Shifted dataset created successfully!")
print("Original average:", pd.read_csv("data/churn_v2.csv")["monthly_fee"].mean())
print("Shifted average:", df["monthly_fee"].mean())
