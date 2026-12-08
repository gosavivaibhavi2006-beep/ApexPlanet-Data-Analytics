
import pandas as pd

# 1. Load the original dataset
df = pd.read_excel(
    "/ApexPlanet_DataAnalytics_Dataset.xlsx",
    sheet_name="Sales_Dataset"
)

print("Original Dataset Shape:", df.shape)

# 2. Create a separate copy
df_clean = df.copy()

# 3. Remove duplicate rows (if any)
df_clean = df_clean.drop_duplicates()

# 4. Handle missing Age values using median
median_age = df_clean["Age"].median()
df_clean["Age"] = df_clean["Age"].fillna(median_age)

# 5. Handle missing City values
df_clean["City"] = df_clean["City"].fillna("Unknown")

# 6. Convert Order_Date to datetime
df_clean["Order_Date"] = pd.to_datetime(
    df_clean["Order_Date"],
    errors="coerce"
)

# 7. Standardize text columns
text_columns = [
    "Gender",
    "City",
    "Product",
    "Category",
    "Customer_Name"
]

for col in text_columns:
    df_clean[col] = (
        df_clean[col]
        .astype(str)
        .str.strip()
        .str.title()
    )

# 8. Validate sales calculations
calculated_sales = (
    df_clean["Quantity"] * df_clean["Unit_Price"]
)

sales_mismatches = (
    ~pd.Series(
        abs(df_clean["Total_Sales"] - calculated_sales) <= 0.01,
        index=df_clean.index
    )
).sum()

# 9. Identify sales outliers using IQR
Q1 = df_clean["Total_Sales"].quantile(0.25)
Q3 = df_clean["Total_Sales"].quantile(0.75)
IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

sales_outliers = df_clean[
    (df_clean["Total_Sales"] < lower_limit) |
    (df_clean["Total_Sales"] > upper_limit)
]

# 10. Save cleaned dataset
df_clean.to_csv(
    "ApexPlanet_Cleaned_Dataset.csv",
    index=False
)

# 11. Print final results
print("\nDATA CLEANING COMPLETED")
print("-----------------------")
print("Final Dataset Shape:", df_clean.shape)
print("Missing Values:", df_clean.isnull().sum().sum())
print("Duplicate Rows:", df_clean.duplicated().sum())
print("Invalid Sales Calculations:", sales_mismatches)
print("Sales Outliers Retained:", len(sales_outliers))

print("\nCleaned dataset saved successfully!")
