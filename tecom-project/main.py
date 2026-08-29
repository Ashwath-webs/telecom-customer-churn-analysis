import pandas as pd

df = pd.read_csv("Telco-Customer-Churn.csv")

df.dropna(how="all", inplace=True)

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype(str).str.strip()

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)

df["Churn_Numeric"] = df["Churn"].str.lower().map({"yes": 1, "no": 0}).fillna(0).astype(int)

df["Tenure_Group"] = pd.cut(
    df["tenure"],
    bins=[0, 12, 24, 48, 72],
    labels=["0-1 Year", "1-2 Years", "2-4 Years", "4+ Years"],
    include_lowest=True
)

df.to_csv("Telco-Customer-Churn-neat.csv", index=False)

print("\n--- Summary Insights ---")
print(f"Total Rows Cleaned: {len(df)}")
print(f"Overall Churn Rate: {df['Churn_Numeric'].mean() * 100:.2f}%")
print(f"File exported successfully")
