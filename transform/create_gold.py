import pandas as pd
import os

# Step 1: Read both silver files
print("Reading silver files...")
btc = pd.read_csv("data/silver/btc_daily_clean.csv")
fear_greed = pd.read_csv("data/silver/fear_greed_clean.csv")

# Step 2: Convert date columns to the same format
btc["date"] = pd.to_datetime(btc["date"])
fear_greed["date"] = pd.to_datetime(fear_greed["date"])

# Step 3: Join both tables together by date
gold = pd.merge(btc, fear_greed, on="date", how="inner")

# Step 4: Sort by date oldest to newest
gold = gold.sort_values("date").reset_index(drop=True)

# Step 5: Add helper columns for statistics
# Daily return = how much did BTC price change today compared to yesterday
gold["btc_daily_return"] = gold["btc_close"].pct_change() * 100

# Positive return = did BTC go up today? True or False
gold["positive_return"] = gold["btc_daily_return"] > 0

# Greed day = was it a Greed or Extreme Greed day? True or False
gold["greed_day"] = gold["fear_greed_label"].isin(["Greed", "Extreme Greed"])

# Step 6: Remove the first row (it has no daily return value)
gold = gold.dropna().reset_index(drop=True)

# Step 7: Save as CSV
os.makedirs("data/gold", exist_ok=True)
gold.to_csv("data/gold/crypto_sentiment_daily.csv", index=False)

print("Saved data/gold/crypto_sentiment_daily.csv")
print(f"Total rows: {len(gold)}")
print(gold.head())