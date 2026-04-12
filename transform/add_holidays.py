import pandas as pd
import holidays
import os

# Step 1: Read your existing Gold dataset
print("Reading Gold dataset...")
gold = pd.read_csv("data/gold/crypto_sentiment_daily.csv")

# Step 2: Convert date column to proper date format
gold["date"] = pd.to_datetime(gold["date"])

# Step 3: Create US holiday calendar
us_holidays = holidays.US(years=range(2024, 2027))

# Step 4: Add holiday columns
gold["is_holiday"] = gold["date"].dt.date.apply(
    lambda d: d in us_holidays
)

gold["holiday_name"] = gold["date"].dt.date.apply(
    lambda d: us_holidays.get(d, "Not a Holiday")
)

# Step 5: Add day of week column
gold["day_of_week"] = gold["date"].dt.day_name()

# Step 6: Add weekend column
gold["is_weekend"] = gold["date"].dt.dayofweek >= 5

# Step 7: Add season column
def get_season(date):
    month = date.month
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Summer"
    else:
        return "Fall"

gold["season"] = gold["date"].apply(get_season)

# Step 8: Save updated Gold dataset
os.makedirs("data/gold", exist_ok=True)
gold.to_csv("data/gold/crypto_sentiment_daily.csv", index=False)

print("Updated Gold dataset saved!")
print(f"Total rows: {len(gold)}")
print(f"Holiday days: {gold['is_holiday'].sum()}")
print(f"Weekend days: {gold['is_weekend'].sum()}")
print(gold.head())